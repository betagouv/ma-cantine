import json
import re

from django.contrib import admin
from django.utils.html import format_html


class ReadOnlyAdminMixin:
    def has_add_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


class CanteenSearchMixin:
    """
    Search on the canteen(s) of the object: ID, name (ignoring accents), SIRET & SIREN (from the beginning of the number)
    - canteen_search_prefixes: path(s) to the canteen ("" for the Canteen admin, "canteen__" by default)
    - the other search_fields of the admin are kept
    A SIRET / SIREN typed with spaces (e.g. "123 456 789 00012") is also found:
    Django splits the search term on spaces, and each part must match a field: the spaces are removed beforehand
    """

    canteen_search_prefixes = ("canteen__",)
    CANTEEN_SEARCH_LOOKUPS = (
        "id__exact",
        "name__unaccent__icontains",
        "siret__istartswith",
        "siren_unite_legale__istartswith",
    )

    def get_search_fields(self, request):
        canteen_search_fields = tuple(
            f"{prefix}{lookup}" for prefix in self.canteen_search_prefixes for lookup in self.CANTEEN_SEARCH_LOOKUPS
        )
        return canteen_search_fields + tuple(super().get_search_fields(request))

    def get_search_results(self, request, queryset, search_term):
        if re.fullmatch(r"[\d\s]+", search_term or ""):
            search_term = re.sub(r"\s", "", search_term)
        return super().get_search_results(request, queryset, search_term)


class ArrayFieldListFilter(admin.SimpleListFilter):
    "Admin-filterable field for an ArrayList"

    def __init__(self, request, params, model, model_admin):
        self._choices = model._meta.get_field(self.parameter_name).base_field.choices
        super().__init__(request, params, model, model_admin)

    def lookups(self, request, model_admin):
        """ "Returns a list of tuples:
        (lookup value, human-readable value)
        for use in admins right sidebar
        """
        return self._choices

    def queryset(self, request, queryset):
        "Filter based on clicked value stored in self.value()"
        value = self.value()

        if value:
            queryset = queryset.filter(**{"{}__contains".format(self.parameter_name): [value]})

        return queryset


def get_arrayfield_list_filter(field_name, verbose_name):
    class ArrayFieldListFilterForField(ArrayFieldListFilter):
        parameter_name = field_name
        title = verbose_name

    return ArrayFieldListFilterForField


def json_pretty(value):
    """
    Display a JSON value indented, in a <pre>
    format_html escapes the content: JSON values can contain user input (canteen names...)
    """
    return format_html("<pre>{}</pre>", json.dumps(value, indent=2, ensure_ascii=False))
