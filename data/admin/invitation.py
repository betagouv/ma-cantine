from django.contrib import admin

from data.admin.utils import CanteenSearchMixin
from data.models import Invitation


@admin.register(Invitation)
class InvitationAdmin(CanteenSearchMixin, admin.ModelAdmin):
    list_display = (
        "creation_date",
        "category",
        "status",
        "creation_canteen",
        "invited_canteen",
        "answer_date",
    )
    list_filter = (
        "category",
        "status",
        "creation_date",
    )
    canteen_search_prefixes = ("creation_canteen__", "invited_canteen__")
    search_help_text = "La recherche est faite sur les champs : cantine qui a envoyé l'invitation & cantine invitée (ID, nom, siret, siren de l'unité légale)"
    autocomplete_fields = (
        "creation_canteen",
        "invited_canteen",
    )
    raw_id_fields = (
        "creation_user",
        "answer_user",
    )
    readonly_fields = (
        "creation_date",
        "modification_date",
    )
