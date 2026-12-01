import logging

from django.core.management import call_command

from api.views.utils import update_change_reason
from common.api.datagouv import (
    fetch_commune_pat_list,
    map_pat_list_to_communes_insee_code,
)
from common.api.decoupage_administratif import (
    fetch_commune_detail,
    fetch_epci_name,
    map_communes_infos,
    map_epcis_code_name,
)
from common.api.recherche_entreprises import fetch_geo_data_from_siret
from data.models.geo import get_lib_department_from_code, get_lib_region_from_code

from .celery import app

logger = logging.getLogger(__name__)


#########################################################
# User data


@app.task()
def update_user_data():
    """
    See the user_update_data command
    """
    call_command("user_update_data")


@app.task()
def update_brevo_contacts():
    """
    See the user_update_brevo_contacts command
    """
    call_command("user_update_brevo_contacts")


@app.task()
def update_canteen_geo_fields_from_siret(canteen):
    """
    Input: Canteen with siret but no city_insee_code
    Processing: API Recherche Entreprises + API Découpage Administratif (cached)
    Output: Fill canteen's city_insee_code field + geo fields
    """
    logger.info("Starting update_canteen_geo_fields_from_siret task")

    # clear dirty fields (and avoid possible recursion errors if coming from post_save)
    canteen.refresh_from_db()

    update = False
    # Step 1: fetch city_insee_code from API Recherche Entreprises
    if not canteen.city_insee_code:
        response = fetch_geo_data_from_siret(canteen.siret)
        if response:
            try:
                if "city_insee_code" in response.keys():
                    canteen.city_insee_code = response["city_insee_code"]
                    canteen.siret_etat_administratif = response["etat_administratif"]
                    update = True
            except Exception as e:
                logger.error(e)
        else:
            if not canteen.siret_inconnu:
                canteen.siret_inconnu = True
                update = True
    # Step 2: fetch geo data from API Découpage Administratif & DataGouv
    if canteen.city_insee_code:
        _update_canteen_geo_data_from_insee_code(canteen)
    # Step 3: save & return
    if update:
        canteen._change_reason = "Données de localisation MAJ"
        canteen.save(skip_validations=True)

    return True


@app.task()
def update_canteen_geo_data_from_insee_code(canteen):
    """
    Similar to update_canteen_geo_fields_from_siret, but this time we already have the city_insee_code.
    Processing: API Découpage Administratif (cached)
    Output: Fill canteen's geo fields
    """
    # clear dirty fields (and avoid possible recursion errors if coming from post_save)
    canteen.refresh_from_db()

    if canteen.city_insee_code:
        _update_canteen_geo_data_from_insee_code(canteen)


def _update_canteen_geo_data_from_insee_code(canteen):
    # fetch geo data from API Découpage Administratif & DataGouv
    communes_details = map_communes_infos()
    epcis_names = map_epcis_code_name()
    pat_mapping = map_pat_list_to_communes_insee_code()

    updated_fields = fill_missing_canteen_geo_fields_from_insee_code(
        canteen, communes_details, epcis_names, pat_mapping
    )
    # save
    if updated_fields:
        canteen.save(skip_validations=True)
        update_change_reason(canteen, "Données de localisation MAJ par bot, via code INSEE")
        return True


def fill_missing_canteen_geo_fields_from_insee_code(canteen, communes_details, epcis_names, pat_mapping):  # noqa C901
    """
    Fill the canteen's missing (empty) geo fields, using its city_insee_code
    - existing values are never overwritten
    - in memory only: the caller is responsible for saving the canteen
    Input: mappings from map_communes_infos(), map_epcis_code_name() & map_pat_list_to_communes_insee_code()
    Output: list of the updated field names (empty if nothing was updated)
    """
    updated_fields = []
    # geo fields
    if canteen.city_insee_code in communes_details:
        if not canteen.postal_code:
            postal_code_list = fetch_commune_detail(canteen.city_insee_code, communes_details, "postal_code_list")
            if postal_code_list:
                canteen.postal_code = postal_code_list[0]
                updated_fields.append("postal_code")
        if not canteen.city:
            city = fetch_commune_detail(canteen.city_insee_code, communes_details, "city")
            if city:
                canteen.city = city
                updated_fields.append("city")
        if not canteen.epci:
            epci = fetch_commune_detail(canteen.city_insee_code, communes_details, "epci")
            if epci:
                canteen.epci = epci
                updated_fields.append("epci")
        if not canteen.pat_list:
            pat_list = fetch_commune_pat_list(canteen.city_insee_code, pat_mapping, "id")
            if pat_list:
                canteen.pat_list = pat_list
                updated_fields.append("pat_list")
        if not canteen.department:
            department = fetch_commune_detail(canteen.city_insee_code, communes_details, "department")
            if department:
                canteen.department = department
                updated_fields.append("department")
        if not canteen.region:
            region = fetch_commune_detail(canteen.city_insee_code, communes_details, "region")
            if region:
                canteen.region = region
                updated_fields.append("region")
    # geo lib fields
    if canteen.epci and not canteen.epci_lib and canteen.epci in epcis_names:
        canteen.epci_lib = fetch_epci_name(canteen.epci, epcis_names)
        updated_fields.append("epci_lib")
    if canteen.pat_list and not canteen.pat_lib_list:
        canteen.pat_lib_list = fetch_commune_pat_list(canteen.city_insee_code, pat_mapping, "lib")
        updated_fields.append("pat_lib_list")
    if canteen.department and not canteen.department_lib:
        canteen.department_lib = get_lib_department_from_code(canteen.department)
        updated_fields.append("department_lib")
    if canteen.region and not canteen.region_lib:
        canteen.region_lib = get_lib_region_from_code(canteen.region)
        updated_fields.append("region_lib")
    return updated_fields


def overwrite_canteen_pat_fields_from_insee_code(canteen, pat_mapping):
    """
    Update the canteen's PAT fields to match the PAT dataset, using its city_insee_code
    - existing values are overwritten (replaced, or cleared if the commune doesn't belong to a PAT anymore)
    - in memory only: the caller is responsible for saving the canteen
    Input: mapping from map_pat_list_to_communes_insee_code()
    Output: list of the updated field names (empty if nothing was updated)
    """
    updated_fields = []
    expected_pat_list = fetch_commune_pat_list(canteen.city_insee_code, pat_mapping, "id") or []
    expected_pat_lib_list = fetch_commune_pat_list(canteen.city_insee_code, pat_mapping, "lib") or []
    if canteen.pat_list != expected_pat_list:
        canteen.pat_list = expected_pat_list
        updated_fields.append("pat_list")
    if canteen.pat_lib_list != expected_pat_lib_list:
        canteen.pat_lib_list = expected_pat_lib_list
        updated_fields.append("pat_lib_list")
    return updated_fields


@app.task()
def delete_old_historical_records():
    """
    See the history_delete_old_records command
    """
    call_command("history_delete_old_records")


@app.task()
def canteen_fill_declaration_donnees_year_field():
    logger.info("Starting canteen_fill_declaration_donnees_year_field task")

    # TODO teledeclaration_campaign: update every year
    result = call_command("canteen_fill_declaration_donnees_year_field", year=2025)

    return result


@app.task()
def export_dataset_raw_analysis():
    """
    See the export_dataset command
    """
    call_command("export_dataset", model="Raw", destination="analysis")


@app.task()
def export_dataset_td_opendata():
    """
    See the export_dataset command
    """
    call_command("export_dataset", model="Teledeclaration", destination="opendata")


@app.task()
def export_dataset_canteen_opendata():
    """
    See the export_dataset command
    """
    call_command("export_dataset", model="Canteen", destination="opendata")


#########################################################
# DBT (Metabase)


@app.task()
def dbt_run():
    """
    See the dbt_run command
    """
    call_command("dbt_run")
