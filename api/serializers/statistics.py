import locale
import logging

from django.db.models import Count, F, Sum
from django.utils import timezone
from rest_framework import serializers

from data.models import Canteen, SectorCategory
from data.models.diagnostic import viandes_poissons_egalim_is_filled_query, viandes_volailles_france_is_filled_query
from data.models.diagnostic_teledeclaration_dates import (
    CAMPAIGN_DATES,
    get_year_campaign_end_date_or_today_date,
    is_report_published,
)
from data.models.diagnostic_teledeclaration_egalim_objectives import get_egalim_objectives_notes

logger = logging.getLogger(__name__)


def calculate_statistics_canteens(canteens, data):
    # count
    data["canteen_count"] = canteens.count()
    # group by
    GROUP_BY_FIELDS = [
        ("sector_category", SectorCategory, "sector_categories"),
        ("management_type", Canteen.ManagementType, "management_types"),
        ("production_type", Canteen.ProductionType, "production_types"),
        ("economic_model", Canteen.EconomicModel, "economic_models"),
    ]
    INCONNU_EMPTY_VALUES = [None, "", []]
    for field_name_input, field_enum, field_name_output in GROUP_BY_FIELDS:
        data[field_name_output] = {}
        canteen_count_per_field = canteens.group_and_count_by_field(field_name_input)
        for field_enum_value in field_enum:
            data[field_name_output][field_enum_value] = next(
                (item["count"] for item in canteen_count_per_field if item[field_name_input] == field_enum_value), 0
            )
        data[field_name_output]["inconnu"] = next(
            (item["count"] for item in canteen_count_per_field if item[field_name_input] in INCONNU_EMPTY_VALUES), 0
        )
    # return
    return data


def calculate_statistics_teledeclarations(teledeclarations, data):
    # aggregate
    agg = teledeclarations.aggregate(
        Count("id"),
        Sum("valeur_bio_agg", default=0),
        Sum("valeur_totale", default=0),
        Sum("valeur_siqo_agg", default=0),
        Sum("valeur_externalites_performance_agg", default=0),
        Sum("valeur_egalim_autres_agg", default=0),
        Sum("valeur_viandes_volailles", default=0),
        Sum("valeur_viandes_volailles_egalim", default=0),
        Sum("valeur_viandes_volailles_france", default=0),
        Sum("valeur_produits_de_la_mer", default=0),
        Sum("valeur_produits_de_la_mer_egalim", default=0),
        # viandes origine France: only the diagnostics with viandes > 0 and the France value filled
        viandes_volailles_france_sample_sum=Sum(
            "valeur_viandes_volailles", filter=viandes_volailles_france_is_filled_query(), default=0
        ),
        viandes_volailles_france_in_sample_sum=Sum(
            "valeur_viandes_volailles_france", filter=viandes_volailles_france_is_filled_query(), default=0
        ),
        # viandes & poissons: only the diagnostics with both families > 0 and both EGalim values filled
        viandes_poissons_sample_sum=Sum(
            F("valeur_viandes_volailles") + F("valeur_produits_de_la_mer"),
            filter=viandes_poissons_egalim_is_filled_query(),
            default=0,
        ),
        viandes_poissons_egalim_sample_sum=Sum(
            F("valeur_viandes_volailles_egalim") + F("valeur_produits_de_la_mer_egalim"),
            filter=viandes_poissons_egalim_is_filled_query(),
            default=0,
        ),
    )
    # count
    data["teledeclarations_count"] = agg["id__count"]
    # percent of bio, sustainable & egalim (bio + sustainable)
    if agg["valeur_totale__sum"] > 0:
        data["bio_percent"] = round(100 * agg["valeur_bio_agg__sum"] / agg["valeur_totale__sum"])
        data["sustainable_percent"] = round(
            100
            * (
                agg["valeur_siqo_agg__sum"]
                + agg["valeur_externalites_performance_agg__sum"]
                + agg["valeur_egalim_autres_agg__sum"]
            )
            / agg["valeur_totale__sum"]
        )
    else:
        data["bio_percent"] = 0
        data["sustainable_percent"] = 0
    data["egalim_percent"] = data["bio_percent"] + data["sustainable_percent"]  # same denominator
    # percent of meat egalim
    if agg["valeur_viandes_volailles__sum"] > 0:
        data["viandes_volailles_egalim_percent"] = round(
            100 * agg["valeur_viandes_volailles_egalim__sum"] / agg["valeur_viandes_volailles__sum"]
        )
    else:
        data["viandes_volailles_egalim_percent"] = 0
    # percent of meat france (same sample as the report, see viandes_volailles_france_is_filled_query)
    if agg["viandes_volailles_france_sample_sum"] > 0:
        data["viandes_volailles_france_percent"] = round(
            100 * agg["viandes_volailles_france_in_sample_sum"] / agg["viandes_volailles_france_sample_sum"]
        )
    else:
        data["viandes_volailles_france_percent"] = 0
    # percent of fish egalim
    if agg["valeur_produits_de_la_mer__sum"] > 0:
        data["produits_de_la_mer_egalim_percent"] = round(
            100 * agg["valeur_produits_de_la_mer_egalim__sum"] / agg["valeur_produits_de_la_mer__sum"]
        )
    else:
        data["produits_de_la_mer_egalim_percent"] = 0
    # percent of meat+fish egalim (same sample as the report & the open data, see viandes_poissons_egalim_is_filled_query)
    if agg["viandes_poissons_sample_sum"] > 0:
        data["viandes_volailles_produits_de_la_mer_egalim_percent"] = round(
            100 * agg["viandes_poissons_egalim_sample_sum"] / agg["viandes_poissons_sample_sum"]
        )
    else:
        data["viandes_volailles_produits_de_la_mer_egalim_percent"] = 0
    # percent of appro
    appro_count = teledeclarations.teledeclaration_objectifs_egalim_atteints().count()
    data["appro_percent"] = (
        int(100 * appro_count / data["teledeclarations_count"]) if data["teledeclarations_count"] else 0
    )
    # return
    return data


class CanteenStatisticsSerializer(serializers.Serializer):
    FIELDS_TO_HIDE_IF_REPORT_NOT_PUBLISHED = [
        "bio_percent",
        "sustainable_percent",
        "egalim_percent",
        "viandes_volailles_egalim_percent",
        "viandes_volailles_france_percent",
        "produits_de_la_mer_egalim_percent",
        "viandes_volailles_produits_de_la_mer_egalim_percent",
        "appro_percent",
    ]
    FIELDS_TO_HIDE_IF_CAMPAIGN_NOT_FOUND = ["teledeclarations_count"] + FIELDS_TO_HIDE_IF_REPORT_NOT_PUBLISHED

    # canteen stats
    canteen_count = serializers.IntegerField()
    sector_categories = serializers.DictField()
    management_types = serializers.DictField()
    production_types = serializers.DictField()
    economic_models = serializers.DictField()
    # teledeclaration stats
    teledeclarations_count = serializers.IntegerField()
    bio_percent = serializers.IntegerField(label="Part des achats bio dans les achats alimentaires de l'année")
    sustainable_percent = serializers.IntegerField(
        label="Part des achats durables (hors bio) dans les achats alimentaires de l'année"
    )
    egalim_percent = serializers.IntegerField(label="Part des achats EGalim dans les achats alimentaires de l'année")
    viandes_volailles_egalim_percent = serializers.IntegerField()
    viandes_volailles_france_percent = serializers.IntegerField()
    produits_de_la_mer_egalim_percent = serializers.IntegerField()
    viandes_volailles_produits_de_la_mer_egalim_percent = serializers.IntegerField()
    appro_percent = serializers.IntegerField()
    # notes
    notes = serializers.DictField()

    @staticmethod
    def calculate_statistics(canteens, teledeclarations):
        data = {}
        data = calculate_statistics_canteens(canteens, data)
        data = calculate_statistics_teledeclarations(teledeclarations, data)
        return data

    @staticmethod
    def generate_notes(year, egalim_group):
        data = {}
        # Display an alert message while waiting for the stats to be corrected
        if int(year) < 2024:
            data["alert"] = {
                "title": "Les chiffres indiqués sont légèrement inexacts en raison de l’évolution récente de la plateforme ma cantine.",
                "message": "En effet, le précédent modèle de données reposait sur une déclaration unique pouvant couvrir plusieurs sites, afin de faciliter la déclaration des cuisines centrales. Ce fonctionnement ayant atteint ses limites notamment en matière de transparence des données au niveau des restaurants satellites, nous avons fait évoluer le modèle vers une déclaration par site. Des travaux sont actuellement en cours afin d’adapter les statistiques de l’Observatoire à ce nouveau modèle.",
            }
        data["warnings"] = [
            "Pour des raisons de confidentialité, les cantines des armées ne sont pas intégrées dans cet observatoire."
        ]
        canteen_created_before_date = get_year_campaign_end_date_or_today_date(year)
        if canteen_created_before_date:
            locale.setlocale(locale.LC_TIME, "fr_FR.UTF-8")
            data["canteen_count_description"] = f"Au {canteen_created_before_date.strftime('%-d %B %Y')}"
        # egalim objectives
        data.update(get_egalim_objectives_notes(year, egalim_group))
        return data

    @staticmethod
    def hide_data_if_report_not_published(data, year):
        """
        Hide data if the report for the given year is not published yet.
        """
        year = int(year)
        if year not in CAMPAIGN_DATES.keys():
            for field in CanteenStatisticsSerializer.FIELDS_TO_HIDE_IF_CAMPAIGN_NOT_FOUND:
                data[field] = None
            # TODO: ajouter le cas où la campagne de TD n'a pas commencé mais dont on connait les dates
            if year >= timezone.now().year:
                data["notes"]["campaign_info"] = (
                    f"La campagne de télédéclaration pour l'année {year} n'a pas encore commencée, les données seront disponibles en {year + 1}."
                )
            else:
                data["notes"]["campaign_info"] = (
                    f"Aucune campagne de télédéclaration trouvée pour l'année {year}. Veuillez vérifier l'année saisie."
                )
        elif not is_report_published(year):
            for field in CanteenStatisticsSerializer.FIELDS_TO_HIDE_IF_REPORT_NOT_PUBLISHED:
                data[field] = None
            data["notes"]["campaign_info"] = (
                f"Le détail des données de {year} télédéclarées durant la campagne {year + 1} sera disponible dès la publication du bilan statistique annuel (rapport du gouvernement au parlement)."
            )
        else:
            pass  # report is published, do not hide data
        return data
