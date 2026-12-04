from django.test import SimpleTestCase

from data.admin.utils import CanteenSearchMixin


class BaseAdmin:
    search_fields = ("email",)

    def get_search_fields(self, request):
        return self.search_fields

    def get_search_results(self, request, queryset, search_term):
        return queryset, search_term


class SearchAdmin(CanteenSearchMixin, BaseAdmin):
    pass


class CanteenSearchMixinTest(SimpleTestCase):
    def test_search_fields(self):
        self.assertEqual(
            SearchAdmin().get_search_fields(None),
            (
                "canteen__id__exact",
                "canteen__name__unaccent__icontains",
                "canteen__siret__istartswith",
                "canteen__siren_unite_legale__istartswith",
                "email",
            ),
        )

    def test_search_fields_with_canteen_search_prefixes(self):
        class CanteenAdmin(CanteenSearchMixin, BaseAdmin):
            canteen_search_prefixes = ("",)
            search_fields = ()

        class InvitationAdmin(CanteenSearchMixin, BaseAdmin):
            canteen_search_prefixes = ("creation_canteen__", "invited_canteen__")

        self.assertEqual(
            CanteenAdmin().get_search_fields(None),
            ("id__exact", "name__unaccent__icontains", "siret__istartswith", "siren_unite_legale__istartswith"),
        )
        search_fields = InvitationAdmin().get_search_fields(None)
        self.assertEqual(len(search_fields), 9)
        self.assertIn("creation_canteen__siret__istartswith", search_fields)
        self.assertIn("invited_canteen__siret__istartswith", search_fields)

    def test_spaces_removed_from_siret_or_siren(self):
        for search_term, expected in [
            ("123 456 789 00012", "12345678900012"),
            ("123 456 789", "123456789"),
            (" 123 456 789 ", "123456789"),  # non-breaking spaces
            ("12345678900012", "12345678900012"),
        ]:
            with self.subTest(search_term=search_term):
                _, search_term_used = SearchAdmin().get_search_results(None, None, search_term)
                self.assertEqual(search_term_used, expected)

    def test_other_search_terms_unchanged(self):
        for search_term in ["", "Cantine 12", "École du centre"]:
            with self.subTest(search_term=search_term):
                _, search_term_used = SearchAdmin().get_search_results(None, None, search_term)
                self.assertEqual(search_term_used, search_term)
