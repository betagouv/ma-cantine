import unittest

import requests_mock

from django.core.cache import cache

from common.api.decoupage_administratif import fetch_commune_detail, map_communes_infos, mock_fetch_communes


@requests_mock.Mocker()
class TestDecoupageAdministratifAPI(unittest.TestCase):
    def setUp(self):
        cache.clear()  # clear cache before each test

    def test_map_communes_infos(self, mock):
        mock_fetch_communes(mock)

        communes_details = map_communes_infos()

        self.assertEqual(mock.call_count, 2)  # communes + arrondissements (see fetch_communes_with_more_fields)
        self.assertEqual(len(communes_details), 4)
        self.assertCountEqual(list(communes_details.keys()), ["01002", "38185", "59512", "34172"])
        self.assertEqual(communes_details["01002"]["city"], "L'Abergement-de-Varey")
        self.assertEqual(communes_details["01002"]["postal_code_list"], ["01640"])
        self.assertEqual(communes_details["01002"]["department"], "01")
        self.assertEqual(communes_details["01002"]["region"], "84")
        self.assertEqual(communes_details["01002"]["epci"], "240100883")
        self.assertEqual(communes_details["38185"]["city"], "Grenoble")

        self.assertEqual(fetch_commune_detail("01002", communes_details, "city"), "L'Abergement-de-Varey")
        self.assertEqual(fetch_commune_detail("01002", communes_details, "epci"), "240100883")
        self.assertEqual(fetch_commune_detail("01002", communes_details, "city"), "L'Abergement-de-Varey")
        self.assertEqual(fetch_commune_detail("01002", communes_details, "epci"), "240100883")
        self.assertEqual(fetch_commune_detail("01003", communes_details, "city"), None)
        self.assertEqual(fetch_commune_detail("01003", communes_details, "epci"), None)

        # Second call to test caching
        communes_details = map_communes_infos()

        self.assertEqual(mock.call_count, 2)  # no additional API call
        self.assertEqual(len(communes_details), 4)
