import unittest

import requests_mock

from django.core.cache import cache
from common.api.datagouv.pat import (
    fetch_pat_name,
    map_pat_list_to_communes_insee_code,
    map_pats_id_name,
    mock_get_pat_csv,
    mock_get_pat_dataset_resource,
)


@requests_mock.Mocker()
class TestDataGouvAPI(unittest.TestCase):
    def setUp(self):
        cache.clear()  # clear cache before each test

    def test_map_pat_list_to_communes_insee_code(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        pat_list_to_communes_insee_code = map_pat_list_to_communes_insee_code()

        self.assertEqual(mock.call_count, 1 + 1)
        self.assertEqual(len(pat_list_to_communes_insee_code), 1017)
        self.assertIn("35145", pat_list_to_communes_insee_code)
        self.assertEqual(pat_list_to_communes_insee_code["35145"][0]["pat"], "891")
        self.assertEqual(
            pat_list_to_communes_insee_code["35145"][0]["pat_lib"],
            "Programme Agricole et Alimentaire de Territoire de REDON Agglomération",
        )

        # Second call to test caching
        pat_list_to_communes_insee_code = map_pat_list_to_communes_insee_code()

        self.assertEqual(mock.call_count, 2)  # no additional API call
        self.assertEqual(len(pat_list_to_communes_insee_code), 1017)

    def test_map_pats_id_name(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        pats_names = map_pats_id_name()

        self.assertEqual(mock.call_count, 1 + 1)
        self.assertEqual(len(pats_names), 6)
        self.assertEqual(pats_names["891"], "Programme Agricole et Alimentaire de Territoire de REDON Agglomération")
        # same names as map_pat_list_to_communes_insee_code (normalized)
        self.assertEqual(pats_names["1294"], map_pat_list_to_communes_insee_code()["38185"][0]["pat_lib"])

        # Second call to test caching
        pats_names = map_pats_id_name()

        self.assertEqual(mock.call_count, 2)  # no additional API call
        self.assertEqual(len(pats_names), 6)

    def test_map_pats_id_name_api_error(self, mock):
        mock_get_pat_dataset_resource(mock, success=False)
        mock_get_pat_csv(mock, success=False)

        self.assertEqual(map_pats_id_name(), {})

    def test_fetch_pat_name(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        pats_names = map_pats_id_name()

        self.assertEqual(fetch_pat_name("1294", pats_names), "PAT du Département de l'Isère")
        self.assertEqual(
            fetch_pat_name("1295", pats_names),
            "Projet Alimentaire inter Territorial de la Grande région grenobloise",
        )
        self.assertIsNone(fetch_pat_name("0000", pats_names))
        self.assertIsNone(fetch_pat_name(None, pats_names))
