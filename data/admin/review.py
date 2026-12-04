from django.contrib import admin

from data.models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "page",
        "hasCanteen",
        "hasDiagnostic",
        "rating",
        "creation_date",
        "suggestion",
    )
    list_filter = (
        "rating",
        "page",
    )
    search_fields = (
        "user__email",
        "user__first_name__unaccent__icontains",
        "user__last_name__unaccent__icontains",
    )
    search_help_text = "La recherche est faite sur les champs : utilisateur (email, prénom, nom)"

    fields = (
        "rating",
        "suggestion",
        "page",
        "hasCanteen",
        "hasDiagnostic",
        "creation_date",
        "user",
    )
    readonly_fields = fields
