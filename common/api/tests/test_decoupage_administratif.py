import unittest

import requests_mock

from django.core.cache import cache

from common.api.decoupage_administratif import (
    fetch_commune_detail,
    fetch_commune_epci,
    fetch_epci_name,
    map_communes_infos,
    map_epci_to_communes_insee_code,
    map_epcis_code_name,
    mock_fetch_communes,
    mock_fetch_epcis,
)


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

    def test_map_epcis_code_name(self, mock):
        mock_fetch_epcis(mock)

        epci_names = map_epcis_code_name()

        self.assertEqual(mock.call_count, 2)  # data.gouv resource + file
        self.assertEqual(len(epci_names), 6)
        self.assertEqual(epci_names["200000172"], "CC Faucigny - Glières")
        self.assertEqual(epci_names["200040715"], "Grenoble-Alpes-Métropole")

        self.assertEqual(fetch_epci_name("200000172", epci_names), "CC Faucigny - Glières")
        self.assertEqual(fetch_epci_name("200040715", epci_names), "Grenoble-Alpes-Métropole")
        self.assertEqual(fetch_epci_name("200000439", epci_names), None)

    def test_map_epci_to_communes_insee_code(self, mock):
        mock_fetch_epcis(mock)

        epci_mapping = map_epci_to_communes_insee_code()

        self.assertEqual(mock.call_count, 2)  # data.gouv resource + file
        self.assertEqual(epci_mapping["38185"], "200040715")
        self.assertEqual(fetch_commune_epci("38185", epci_mapping), "200040715")
        self.assertEqual(fetch_commune_epci("75056", epci_mapping), "200054781")
        self.assertEqual(fetch_commune_epci("75115", epci_mapping), "200054781")  # arrondissement: EPCI of Paris
        self.assertEqual(fetch_commune_epci("99999", epci_mapping), None)  # not in an EPCI
        self.assertEqual(fetch_commune_epci(None, epci_mapping), None)

    def test_map_epci_to_communes_insee_code_unavailable(self, mock):
        mock_fetch_epcis(mock, success=False)

        self.assertEqual(map_epci_to_communes_insee_code(), {})
