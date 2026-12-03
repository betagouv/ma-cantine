import logging
from collections import Counter

from django.core.management.base import CommandError

from common.api.datagouv.pat import PAT_DATAGOUV_DATE, map_pat_list_to_communes_insee_code
from common.api.datagouv.decoupage_administratif import (
    DECOUPAGE_ADMINISTRATIF_DATAGOUV_YEAR,
    map_epci_to_communes_insee_code,
    map_epcis_code_name,
)
from common.api.decoupage_administratif import map_communes_infos
from common.utils.commands import MaCantineBaseCommand
from data.models import Canteen
from macantine.tasks import (
    fill_missing_canteen_geo_fields_from_insee_code,
    overwrite_canteen_epci_fields_from_insee_code,
    overwrite_canteen_pat_fields_from_insee_code,
)

logger = logging.getLogger(__name__)

COMMAND_NAME = "canteen_update_geo_data_using_city_insee_code"
GEO_FIELDS_FROM_CITY_INSEE_CODE = [field for field in Canteen.GEO_FIELDS if field != "city_insee_code"]
GEO_EPCI_FIELDS = ["epci", "epci_lib"]
# for now, only the PAT & EPCI fields can be overwritten (see the possible v2 below)
GEO_FIELDS_OVERWRITABLE = Canteen.GEO_PAT_FIELDS + GEO_EPCI_FIELDS


class Command(MaCantineBaseCommand):
    """
    Update the geo fields of canteens that have a city_insee_code
    (API Découpage Administratif, DataGouv Découpage Administratif (EPCI) & PAT datasets, cached: no API call per canteen)
    - default: fill the missing (empty) fields, existing values are never overwritten
      (same logic as the post_save signal: fill_missing_canteen_geo_fields_from_insee_code)
    - --overwrite --fields ...: update these fields to match the current dataset (replace or clear the existing
      values). Only for the PAT & EPCI fields for now (e.g. after a dataset update, see docs/geo.md)
    - loops over all the canteens with a city_insee_code (including deleted ones), and only saves the updated ones
    - saves with update_fields (only the updated geo fields): modification_date is not updated

    Possible v2 (e.g. yearly refresh of the communes & EPCI, or when adding new geo fields, such as PNR or SCOT):
    - --overwrite for the other fields that fully come from a dataset (department, region, *_lib...),
      never for city & postal_code (can be filled by the user, and a commune can have multiple postal codes)
    - --fields without --overwrite (fill only some fields): beware of the *_lib fields, derived from their code field
    - --fields: only load the data sources needed by the fields

    Usage:
    - python manage.py canteen_update_geo_data_using_city_insee_code
    - python manage.py canteen_update_geo_data_using_city_insee_code --apply
    - python manage.py canteen_update_geo_data_using_city_insee_code --fields pat_list pat_lib_list --overwrite --apply
    - python manage.py canteen_update_geo_data_using_city_insee_code --fields epci epci_lib --overwrite --apply
    """

    help = "Update the geo fields of canteens using their city_insee_code (fill the missing ones, or overwrite)"

    def add_arguments(self, parser):
        parser.add_argument(
            "--fields",
            nargs="+",
            choices=GEO_FIELDS_FROM_CITY_INSEE_CODE,
            default=None,
            help="Geo fields to overwrite (required with --overwrite, and only supported with it for now).",
        )
        parser.add_argument(
            "--overwrite",
            action="store_true",
            help=f"Overwrite the existing values (only for: {', '.join(GEO_FIELDS_OVERWRITABLE)}).",
            default=False,
        )
        parser.add_argument(
            "--apply",
            action="store_true",
            help="To apply changes, otherwise just show what would be done (dry run).",
            default=False,
        )

    def handle(self, *args, **options):
        logger.info(f"Start task: {COMMAND_NAME}")
        fields = options["fields"]
        overwrite = options["overwrite"]
        apply = options["apply"]

        if overwrite and (not fields or not set(fields).issubset(GEO_FIELDS_OVERWRITABLE)):
            raise CommandError(f"--overwrite requires --fields, among: {', '.join(GEO_FIELDS_OVERWRITABLE)}")
        if not overwrite and fields:
            raise CommandError("--fields is only supported with --overwrite (for now)")
        fields = fields or GEO_FIELDS_FROM_CITY_INSEE_CODE

        logger.info(f"Mode: {'overwrite' if overwrite else 'fill missing'} ({', '.join(fields)})")
        if not apply:
            logger.info("Dry run mode, no changes will be applied.")

        overwrite_pat = overwrite and bool(set(fields) & set(Canteen.GEO_PAT_FIELDS))
        overwrite_epci = overwrite and bool(set(fields) & set(GEO_EPCI_FIELDS))
        if overwrite:
            change_reasons = []
            # avoid clearing the fields of all the canteens if a dataset could not be fetched
            if overwrite_pat:
                pat_mapping = map_pat_list_to_communes_insee_code()
                if not pat_mapping:
                    raise CommandError("PAT dataset unavailable (empty mapping): aborting")
                logger.info(f"PAT dataset: {PAT_DATAGOUV_DATE} ({len(pat_mapping)} communes)")
                change_reasons.append(f"Données PAT MAJ ({PAT_DATAGOUV_DATE})")
            if overwrite_epci:
                epci_mapping = map_epci_to_communes_insee_code()
                epcis_names = map_epcis_code_name()
                if not epci_mapping or not epcis_names:
                    raise CommandError("EPCI dataset unavailable (empty mapping): aborting")
                logger.info(f"EPCI dataset: {DECOUPAGE_ADMINISTRATIF_DATAGOUV_YEAR} ({len(epci_mapping)} communes)")
                change_reasons.append(f"Données EPCI MAJ ({DECOUPAGE_ADMINISTRATIF_DATAGOUV_YEAR})")
            change_reason = f"{' & '.join(change_reasons)} ({COMMAND_NAME})"
        else:
            communes_details = map_communes_infos()
            epcis_names = map_epcis_code_name()
            epci_mapping = map_epci_to_communes_insee_code()
            pat_mapping = map_pat_list_to_communes_insee_code()
            change_reason = f"Données de localisation complétées ({COMMAND_NAME})"

        canteen_qs = Canteen.all_objects.has_city_insee_code().order_by("id")
        logger.info(f"Found {canteen_qs.count()} canteens with a city_insee_code")

        canteen_updated_count = 0
        field_updated_counter = Counter()

        for canteen in canteen_qs.iterator():
            if overwrite:
                updated_fields = []
                if overwrite_pat:
                    updated_fields += overwrite_canteen_pat_fields_from_insee_code(canteen, pat_mapping)
                if overwrite_epci:
                    updated_fields += overwrite_canteen_epci_fields_from_insee_code(canteen, epci_mapping, epcis_names)
            else:
                updated_fields = fill_missing_canteen_geo_fields_from_insee_code(
                    canteen, communes_details, epcis_names, epci_mapping, pat_mapping
                )
            # only keep (and save) the requested fields
            updated_fields = [field for field in updated_fields if field in fields]
            if updated_fields:
                canteen_updated_count += 1
                field_updated_counter.update(updated_fields)
                if apply:
                    canteen._change_reason = change_reason
                    canteen.save(skip_validations=True, update_fields=updated_fields)

        logger.info(f"Canteens {'updated' if apply else 'to update'}: {canteen_updated_count}")
        for field_name, count in sorted(field_updated_counter.items()):
            logger.info(f"- {field_name}: {count}")
