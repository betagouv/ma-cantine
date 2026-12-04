from django import forms
from django.contrib import admin
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html, format_html_join

from data.admin.softdeletionadmin import SoftDeletionHistoryAdmin, SoftDeletionStatusFilter
from data.admin.utils import SiretSirenSearchMixin, get_arrayfield_list_filter, json_pretty
from data.models import Canteen
from data.models.creation_source import CreationSource

last_year = timezone.now().date().year - 1


class CanteenForm(forms.ModelForm):
    production_type = forms.ChoiceField(
        choices=[
            choice
            for choice in Canteen.ProductionType.choices
            if choice[0] not in [Canteen.ProductionType.CENTRAL, Canteen.ProductionType.CENTRAL_SERVING]
        ]
    )

    class Meta:
        widgets = {
            "publication_comments": forms.Textarea(attrs={"cols": 70, "rows": 3}),
            "quality_comments": forms.Textarea(attrs={"cols": 70, "rows": 3}),
            "waste_comments": forms.Textarea(attrs={"cols": 70, "rows": 3}),
            "diversification_comments": forms.Textarea(attrs={"cols": 70, "rows": 3}),
            "plastics_comments": forms.Textarea(attrs={"cols": 70, "rows": 3}),
            "information_comments": forms.Textarea(attrs={"cols": 70, "rows": 3}),
            "creation_mtm_source": forms.Textarea(attrs={"cols": 55, "rows": 1}),
            "creation_mtm_campaign": forms.Textarea(attrs={"cols": 55, "rows": 1}),
            "creation_mtm_medium": forms.Textarea(attrs={"cols": 55, "rows": 1}),
        }


class PublicationStatusFilter(admin.SimpleListFilter):
    title = "visible au public ?"

    parameter_name = "visible"

    def lookups(self, request, model_admin):
        return Canteen.PublicationStatus.choices

    def queryset(self, request, queryset):
        if self.value() == Canteen.PublicationStatus.DRAFT:
            return queryset.publicly_hidden()
        elif self.value() == Canteen.PublicationStatus.PUBLISHED:
            return queryset.publicly_visible()
        else:
            return queryset


@admin.register(Canteen)
class CanteenAdmin(SiretSirenSearchMixin, SoftDeletionHistoryAdmin):
    list_display = (
        "name",
        "siret_or_siren_unite_legale_display",
        "city",
        "télédéclarée",
        "groupe_with_link",
        "central_producer_siret",
        "management_type",
        "production_type",
        "source_des_données",
        "creation_date",
        "modification_date",
        "deleted",
    )
    list_filter = (
        PublicationStatusFilter,
        "management_type",
        "production_type",
        "economic_model",
        "is_petite_structure",
        SoftDeletionStatusFilter,
        get_arrayfield_list_filter("sector_list", "Secteur"),
        "region",
        "department",
        "import_source",
        "is_filled",
        "is_clean",
    )
    search_fields = (
        "id__exact",
        "name__unaccent__icontains",
        "siret__istartswith",
        "siren_unite_legale__istartswith",
        "central_producer_siret__istartswith",
    )
    search_help_text = "La recherche est faite sur les champs : ID, nom, siret, siren de l'unité légale, siret de la cuisine centrale."

    form = CanteenForm
    # inlines = (UserInline, CanteenDiagnosticInline,)  # see get_inlines
    autocomplete_fields = ("groupe",)
    filter_vertical = ("managers",)
    fieldsets = (
        (None, {"fields": ("name", "siret", "siren_unite_legale")}),
        (
            "Informations géographiques",
            {
                "description": "ℹ️ Les informations ci-dessous viennent de l'annuaire des entreprises et de France PAT. Celles-ci ne sont pas modifiables.<br />ℹ️ Le code INSEE est récupéré automatiquement grâce au SIRET ou code postal pour les cantines sans SIRET. Si ce dernier est incorrect : ne pas le corriger directement mais passer le champ à vide, il sera automatiquement renseigné avec les informations d'annuaires entreprises pour les cantines avec SIRET dans les 24 heures.<br /><br /><hr />",
                "fields": Canteen.GEO_FIELDS,
            },
        ),
        (
            "Annuaire des entreprises",
            {
                "description": "ℹ️ Données récupérées via l'API Recherche Entreprises (à partir du SIRET, ou du SIREN de l'unité légale). Celles-ci ne sont pas modifiables.<br /><br /><hr />",
                "fields": ("recherche_entreprises_data_pretty",),
            },
        ),
        (
            "Informations générales",
            {
                "fields": (
                    "daily_meal_count",
                    "yearly_meal_count",
                    "management_type",
                    "production_type",
                    "economic_model",
                    "sector_list",
                    "line_ministry",
                    "central_producer_siret",
                )
            },
        ),
        ("Informations groupe", {"fields": ("groupe", "satellites_display")}),
        ("Images", {"fields": ("logo", "logo_display", "image_count")}),
        (
            "Informations supplémentaires",
            {"fields": ("is_filled", "is_clean", "publication_status_display", "has_been_claimed")},
        ),
        (
            "Expérimentation « Petites structures »",
            {"fields": ("is_petite_structure",)},
        ),
        (
            "Télédéclaration",
            {
                "description": "ℹ️ Champ calculé toutes les nuits (pendant la campagne) <br /><br /><hr />",
                "fields": Canteen.TD_FIELDS,
            },
        ),
        (
            "Lien tracké lors de la création",
            {"fields": Canteen.MATOMO_FIELDS},
        ),
        ("Metadonnées", {"fields": Canteen.CREATION_META_FIELDS}),
        (
            "Supprimer (archiver)",
            {
                "description": "Une cantine supprimée est une cantine 'archivée' : elle ne sera plus visible sur la plateforme mais elle pourra être restaurée à tout moment.",
                "fields": ("deletion_date",),
            },
        ),
    )
    readonly_fields = (
        "satellites_display",
        "logo_display",
        "image_count",
        "is_filled",
        "is_clean",
        "is_petite_structure",
        "publication_status_display",
        "has_been_claimed",
        *[field_name for field_name in Canteen.GEO_FIELDS if field_name not in ("city_insee_code",)],
        "recherche_entreprises_data_pretty",
        *Canteen.TD_FIELDS,
        *Canteen.MATOMO_FIELDS,
        *Canteen.CREATION_META_FIELDS,
        "deletion_date",
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        qs = qs.select_related("groupe").annotate_with_image_count()
        return qs

    def get_inlines(self, request, obj):
        # to avoid circular import error
        from data.admin.diagnostic import CanteenDiagnosticInline
        from data.admin.user import UserInline

        return (UserInline, CanteenDiagnosticInline)

    def save_model(self, request, obj, form, change):
        """
        - run validation (will be run on save())
        - set creation_source (on create)
        """
        if not change:
            obj.creation_user = request.user
            obj.creation_source = CreationSource.ADMIN
        super().save_model(request, obj, form, change)

    @admin.display(description="Siret (ou Siren)")
    def siret_or_siren_unite_legale_display(self, obj):
        return obj.siret_or_siren_unite_legale

    def recherche_entreprises_data_pretty(self, obj):
        return json_pretty(obj.recherche_entreprises_data)

    recherche_entreprises_data_pretty.short_description = Canteen._meta.get_field(
        "recherche_entreprises_data"
    ).verbose_name

    def groupe_with_link(self, obj):
        if not obj.groupe:
            return "-"
        url = reverse("admin:data_canteen_change", args=[obj.groupe_id])
        return format_html('<a href="{}">{}</a>', url, obj.groupe)

    groupe_with_link.short_description = Canteen._meta.get_field("groupe").verbose_name

    # TODO teledeclaration_campaign: update every year
    @admin.display(description="Télédéclarée (2025)")
    def télédéclarée(self, obj):
        return obj.declaration_donnees_2025

    télédéclarée.boolean = True

    @admin.display(description="Logo")
    def logo_display(self, obj):
        if obj.logo:
            return format_html('<img src="{}" width="100" height="100" />', obj.logo_full_url)
        return "-"

    @admin.display(description="Nombre d'images")
    def image_count(self, obj):
        return obj.image_count

    @admin.display(description="Visible au public")
    def publication_status_display(self, obj):
        return dict(Canteen.PublicationStatus.choices).get(obj.publication_status_display_to_public)

    @admin.display(description="Restaurants satellites")
    def satellites_display(self, obj):
        return format_html_join(
            "",
            "<a href='/admin/data/canteen/{}/change'>{} - {}</a><br/>",
            ((satellite.id, satellite.name, satellite.siret_or_siren_unite_legale) for satellite in obj.satellites),
        )

    def source_des_données(self, obj):
        return obj.import_source


class CanteenInline(admin.TabularInline):
    model = Canteen.managers.through
    fields = ("canteen", "help")  # and "delete" checkbox
    autocomplete_fields = ("canteen",)
    readonly_fields = ("help",)
    extra = 0
    verbose_name_plural = "Cantines gérées"

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related("canteen", "user")

    def has_add_permission(self, request, obj):
        return True

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return True

    @admin.display(description="Gestionnaire")
    def help(self, obj):
        return "Pour retirer le gestionnaire de la cantine cochez la case, puis sauvegardez la modification."
