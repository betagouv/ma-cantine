from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from data.models import ResourceAction

from data.admin.utils import ReadOnlyAdminMixin, CanteenSearchMixin


@admin.register(ResourceAction)
class ResourceActionAdmin(CanteenSearchMixin, ReadOnlyAdminMixin, SimpleHistoryAdmin):
    list_display = (
        "resource",
        "canteen",
        "is_done",
        "is_favorite",
        "creation_date",
        "modification_date",
    )
    search_fields = ("resource__title__unaccent__icontains",)
    search_help_text = (
        "La recherche est faite sur les champs : ressource (titre), cantine (ID, nom, siret, siren de l'unité légale)"
    )
