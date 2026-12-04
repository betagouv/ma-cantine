from django.test import SimpleTestCase

from data.admin.utils import SiretSirenSearchMixin


class BaseAdmin:
    def get_search_results(self, request, queryset, search_term):
        return queryset, search_term


class SearchAdmin(SiretSirenSearchMixin, BaseAdmin):
    pass


class SiretSirenSearchMixinTest(SimpleTestCase):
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
