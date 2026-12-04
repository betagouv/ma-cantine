from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from data.admin.utils import SiretSirenSearchMixin
from data.models import WasteMeasurement


@admin.register(WasteMeasurement)
class WasteMeasurementAdmin(SiretSirenSearchMixin, SimpleHistoryAdmin):
    list_display = (
        "canteen",
        "period_start_date",
        "period_end_date",
        "meal_count",
        "total_mass",
        "is_sorted_by_source",
    )
    search_fields = (
        "canteen__name__unaccent__icontains",
        "canteen__siret__istartswith",
        "canteen__siren_unite_legale__istartswith",
    )
    search_help_text = "La recherche est faite sur les champs : cantine (nom, siret, siren de l'unité légale)"

    fieldsets = (
        (
            "",
            {
                "fields": (
                    "canteen",
                    "period_start_date",
                    "period_end_date",
                    "meal_count",
                    "total_mass",
                    "is_sorted_by_source",
                )
            },
        ),
        (
            "Déchets alimentaires issus de la préparation",
            {
                "fields": (
                    "preparation_total_mass",
                    "preparation_is_sorted",
                    "preparation_edible_mass",
                    "preparation_inedible_mass",
                )
            },
        ),
        (
            "Denrées présentées aux convives mais non servies",
            {
                "fields": (
                    "unserved_total_mass",
                    "unserved_is_sorted",
                    "unserved_edible_mass",
                    "unserved_inedible_mass",
                )
            },
        ),
        (
            "Excédents reste assiette",
            {
                "fields": (
                    "leftovers_total_mass",
                    "leftovers_is_sorted",
                    "leftovers_edible_mass",
                    "leftovers_inedible_mass",
                )
            },
        ),
        ("Metadonnées", {"fields": WasteMeasurement.CREATION_META_FIELDS}),
    )
    readonly_fields = (*WasteMeasurement.CREATION_META_FIELDS,)
