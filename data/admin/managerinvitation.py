from django.contrib import admin

from data.admin.utils import CanteenSearchMixin
from data.models import ManagerInvitation


@admin.register(ManagerInvitation)
class ManagerInvitationAdmin(CanteenSearchMixin, admin.ModelAdmin):
    list_display = (
        "creation_date",
        "email",
        "canteen",
        "siret",
    )
    list_filter = ("creation_date",)
    search_fields = ("email",)
    search_help_text = (
        "La recherche est faite sur les champs : email, cantine (ID, nom, siret, siren de l'unité légale)"
    )

    def siret(self, obj):
        return obj.canteen.siret
