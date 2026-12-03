import unittest

import requests_mock

from django.core.cache import cache

from common.api.datagouv.decoupage_administratif import (
    DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS,
    fetch_commune_detail,
    fetch_commune_epci,
    fetch_departements,
    fetch_epci_name,
    fetch_regions,
    map_communes_infos,
    map_epci_to_communes_insee_code,
    map_epcis_code_name,
    mock_fetch_communes,
    mock_fetch_departements,
    mock_fetch_epcis,
    mock_fetch_regions,
)


@requests_mock.Mocker()
class TestDataGouvDecoupageAdministratif(unittest.TestCase):
    def setUp(self):
        cache.clear()  # clear cache before each test

    def test_map_communes_infos(self, mock):
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)

        communes_details = map_communes_infos()

        self.assertEqual(mock.call_count, 4)  # data.gouv resource + file, for the communes & the EPCI
        self.assertEqual(len(communes_details), 5)  # current communes & arrondissements (not the delegated ones)
        self.assertCountEqual(list(communes_details.keys()), ["01002", "38185", "59512", "34172", "75115"])
        self.assertEqual(communes_details["01002"]["city"], "L'Abergement-de-Varey")
        self.assertEqual(communes_details["01002"]["postal_code_list"], ["01640"])
        self.assertEqual(communes_details["01002"]["department"], "01")
        self.assertEqual(communes_details["01002"]["region"], "84")
        self.assertEqual(communes_details["01002"]["epci"], "240100883")
        self.assertEqual(communes_details["38185"]["city"], "Grenoble")
        # arrondissement: its own department & region, and the EPCI of its city
        self.assertEqual(communes_details["75115"]["department"], "75")
        self.assertEqual(communes_details["75115"]["region"], "11")
        self.assertEqual(communes_details["75115"]["epci"], "200054781")

        self.assertEqual(fetch_commune_detail("01002", communes_details, "city"), "L'Abergement-de-Varey")
        self.assertEqual(fetch_commune_detail("01002", communes_details, "epci"), "240100883")
        self.assertEqual(fetch_commune_detail("01002", communes_details, "city"), "L'Abergement-de-Varey")
        self.assertEqual(fetch_commune_detail("01002", communes_details, "epci"), "240100883")
        self.assertEqual(fetch_commune_detail("01003", communes_details, "city"), None)
        self.assertEqual(fetch_commune_detail("01003", communes_details, "epci"), None)

        # Second call to test caching
        communes_details = map_communes_infos()

        self.assertEqual(mock.call_count, 4)  # no additional API call
        self.assertEqual(len(communes_details), 5)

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

    def test_fetch_departements(self, mock):
        mock_fetch_departements(mock)

        departements = fetch_departements()

        self.assertEqual(mock.call_count, 2)  # data.gouv resource + file
        self.assertEqual([d["code"] for d in departements], ["01", "2A", "974", "975"])  # ordered by code
        self.assertEqual(departements[0], {"code": "01", "nom": "Ain", "codeRegion": "84"})

    def test_fetch_regions(self, mock):
        mock_fetch_regions(mock)

        regions = fetch_regions()

        self.assertEqual(mock.call_count, 2)  # data.gouv resource + file
        self.assertEqual([r["code"] for r in regions], ["01", "11", "975"])  # ordered by code
        self.assertEqual(regions[1], {"code": "11", "nom": "Île-de-France"})

    def test_cache_keys_contain_the_resource_id(self, mock):
        # the resources are pinned: changing the year (new resources) uses new cache keys, no need to clear the cache
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_fetch_departements(mock)
        mock_fetch_regions(mock)

        map_communes_infos()  # communes & EPCI
        fetch_departements()
        fetch_regions()

        for level, cache_level in [
            ("communes", "communes"),
            ("epci", "epcis"),
            ("departements", "departements"),
            ("regions", "regions"),
        ]:
            with self.subTest(level=level):
                resource_id = DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS[level]
                self.assertIsNotNone(cache.get(f"api_datagouv_decoupage_administratif_{cache_level}_{resource_id}"))
