from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html

from common.utils.commands import TRIGGER_CRON, TRIGGER_MANUAL
from data.models import EventLog
from imports.models import ImportType
from data.admin.utils import ReadOnlyAdminMixin, SiretSirenSearchMixin, json_pretty


class EventLogNameListFilter(admin.SimpleListFilter):
    """
    Only shown once a category is selected, and only lists that category's names
    (avoids a SELECT DISTINCT on the whole table)
    """

    title = "nom"
    parameter_name = "name"

    def lookups(self, request, model_admin):
        category = request.GET.get("category__exact")
        if not category:
            return []
        if category == EventLog.Category.IMPORT:
            return ImportType.choices
        names = EventLog.objects.filter(category=category).order_by("name").values_list("name", flat=True).distinct()
        return [(name, name) for name in names]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(name=self.value())
        return queryset


class EventLogCommandTriggerListFilter(admin.SimpleListFilter):
    """
    How the command was started (data.trigger, see MaCantineBaseCommand): cron or manual
    Only shown once the COMMAND category is selected
    """

    title = "déclenchement"
    parameter_name = "trigger"

    def lookups(self, request, model_admin):
        if request.GET.get("category__exact") != EventLog.Category.COMMAND:
            return []
        return [(TRIGGER_CRON, "Cron"), (TRIGGER_MANUAL, "Manuel")]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(data__trigger=self.value())
        return queryset


@admin.register(EventLog)
class EventLogAdmin(SiretSirenSearchMixin, ReadOnlyAdminMixin, admin.ModelAdmin):
    list_display = (
        "creation_date",  # clickable link to change page
        "category",
        "name",
        "status",
        "user_with_link",  # clickable link to user change page
        "api_oauth2_application",
        "canteen",
        "message_short",
    )
    list_filter = [
        "creation_date",
        "category",
        EventLogNameListFilter,
        EventLogCommandTriggerListFilter,
        "status",
        "api_oauth2_application",
    ]
    list_select_related = ["user", "api_oauth2_application", "canteen"]
    search_fields = (
        "name",
        "user__id__exact",
        "user__first_name__unaccent__icontains",
        "user__last_name__unaccent__icontains",
        "user__email",
        "canteen__id__exact",
        "canteen__siret__istartswith",
        "canteen__name__unaccent__icontains",
    )
    search_help_text = (
        "La recherche est faite sur les champs : nom, utilisateur (ID, nom, prénom, email), cantine (ID, SIRET, nom)"
    )
    readonly_fields = ("data_pretty",)

    fieldsets = (
        (
            "",
            {
                "fields": (
                    "category",
                    "name",
                    "status",
                    "user",
                    "api_oauth2_application",
                    "canteen",
                ),
            },
        ),
        (
            "Données",
            {"fields": ("data_pretty",)},
        ),
        (
            "Metadonnées",
            {"fields": ("creation_date", "modification_date")},
        ),
    )

    def user_with_link(self, obj):
        if not obj.user_id:
            return None
        url = reverse("admin:data_user_change", args=[obj.user_id])
        return format_html('<a href="{}">{}</a>', url, obj.user)

    user_with_link.short_description = EventLog._meta.get_field("user").verbose_name

    def message_short(self, obj):
        return obj.message_short

    message_short.short_description = "message"

    def data_pretty(self, obj):
        return json_pretty(obj.data)

    data_pretty.short_description = EventLog._meta.get_field("data").verbose_name
