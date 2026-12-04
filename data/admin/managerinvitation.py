from django.contrib import admin

from data.admin.utils import SiretSirenSearchMixin
from data.models import ManagerInvitation


@admin.register(ManagerInvitation)
class ManagerInvitationAdmin(SiretSirenSearchMixin, admin.ModelAdmin):
    list_display = (
        "creation_date",
        "email",
        "canteen",
        "siret",
    )
    list_filter = ("creation_date",)
    search_fields = (
        "email",
        "canteen__name__unaccent__icontains",
        "canteen__siret__istartswith",
        "canteen__siren_unite_legale__istartswith",
    )
    search_help_text = "La recherche est faite sur les champs : email, cantine (nom, siret, siren de l'unité légale)"

    def siret(self, obj):
        return obj.canteen.siret
