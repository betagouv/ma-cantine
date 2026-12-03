import requests_mock
from django.core.cache import cache
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase
from django.utils import timezone

from common.api.datagouv.pat import mock_get_pat_csv, mock_get_pat_dataset_resource
from common.api.datagouv.decoupage_administratif import mock_fetch_epcis
from common.api.decoupage_administratif import mock_fetch_communes
from data.factories import CanteenFactory

COMMAND_NAME = "canteen_update_geo_data_using_city_insee_code"
GEO_FIELDS_EMPTY = {
    "city": None,
    "postal_code": None,
    "epci": None,
    "epci_lib": None,
    "pat_list": [],
    "pat_lib_list": [],
    "department": None,
    "department_lib": None,
    "region": None,
    "region_lib": None,
}


@requests_mock.Mocker()
class CanteenUpdateGeoDataUsingCityInseeCodeCommandTest(TestCase):
    def setUp(self):
        cache.clear()  # clear cache before each test

    def mock_apis(self, mock):
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

    def test_canteen_geo_labels_normalized(self, mock):
        # the mocked commune & EPCI names contain a typographic quote & a trailing space (see normalize_geo_label)
        self.mock_apis(mock)
        canteen = CanteenFactory(siret="21340172201787", city_insee_code="01002", **GEO_FIELDS_EMPTY)
        canteen_montpellier = CanteenFactory(siret="21380185500072", city_insee_code="34172", **GEO_FIELDS_EMPTY)

        call_command(COMMAND_NAME, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.city, "L'Abergement-de-Varey")
        canteen_montpellier.refresh_from_db()
        self.assertEqual(canteen_montpellier.epci_lib, "Montpellier Méditerranée Métropole")

    def test_canteen_with_missing_geo_data(self, mock):
        self.mock_apis(mock)
        # e.g. SIRET canteen created via the frontend: city_insee_code, city & postal_code already filled
        canteen = CanteenFactory(
            siret="21340172201787",
            city_insee_code="34172",
            **{**GEO_FIELDS_EMPTY, "city": "Montpellier", "postal_code": "34000"},
        )
        modification_date = canteen.modification_date

        call_command(COMMAND_NAME, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.city, "Montpellier")
        self.assertEqual(canteen.postal_code, "34000")
        self.assertEqual(canteen.epci, "243400017")
        self.assertEqual(canteen.epci_lib, "Montpellier Méditerranée Métropole")
        self.assertEqual(canteen.pat_list, ["1554", "1555"])
        self.assertEqual(len(canteen.pat_lib_list), 2)
        self.assertEqual(canteen.department, "34")
        self.assertEqual(canteen.department_lib, "Hérault")
        self.assertEqual(canteen.region, "76")
        self.assertEqual(canteen.region_lib, "Occitanie")
        # saved with update_fields
        self.assertEqual(canteen.modification_date, modification_date)
        self.assertEqual(canteen.history.count(), 1)
        self.assertIn(COMMAND_NAME, canteen.history.first().history_change_reason)

    def test_canteen_existing_geo_data_not_overwritten(self, mock):
        self.mock_apis(mock)
        canteen = CanteenFactory(
            siret="21340172201787",
            city_insee_code="34172",
            **{**GEO_FIELDS_EMPTY, "city": "Montpellier", "postal_code": "34070", "department": "34"},
        )

        call_command(COMMAND_NAME, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.postal_code, "34070")  # not overwritten (the commune's 1st postal code is 34000)
        self.assertEqual(canteen.department, "34")
        self.assertEqual(canteen.department_lib, "Hérault")  # filled
        self.assertEqual(canteen.region, "76")  # filled

    def test_canteen_with_complete_geo_data_not_saved(self, mock):
        self.mock_apis(mock)
        canteen = CanteenFactory(siret="21340172201787", city_insee_code="34172", **GEO_FIELDS_EMPTY)
        call_command(COMMAND_NAME, apply=True)
        canteen.refresh_from_db()
        self.assertEqual(canteen.history.count(), 1)

        # 2nd run: nothing left to fill
        call_command(COMMAND_NAME, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.history.count(), 1)

    def test_canteen_with_unknown_city_insee_code(self, mock):
        self.mock_apis(mock)
        canteen = CanteenFactory(siret="21340172201787", city_insee_code="12345", **GEO_FIELDS_EMPTY)

        call_command(COMMAND_NAME, apply=True)

        canteen.refresh_from_db()
        self.assertIsNone(canteen.department)
        self.assertEqual(canteen.history.count(), 0)

    def test_canteen_deleted(self, mock):
        self.mock_apis(mock)
        canteen = CanteenFactory(
            siret="21340172201787", city_insee_code="34172", deletion_date=timezone.now(), **GEO_FIELDS_EMPTY
        )

        call_command(COMMAND_NAME, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.department, "34")

    def test_dry_run(self, mock):
        self.mock_apis(mock)
        canteen = CanteenFactory(siret="21340172201787", city_insee_code="34172", **GEO_FIELDS_EMPTY)

        call_command(COMMAND_NAME)

        canteen.refresh_from_db()
        self.assertIsNone(canteen.department)
        self.assertEqual(canteen.history.count(), 0)


@requests_mock.Mocker()
class CanteenUpdateGeoDataUsingCityInseeCodeCommandOptionsTest(TestCase):
    def test_overwrite_requires_fields(self, mock):
        with self.assertRaises(CommandError):
            call_command(COMMAND_NAME, overwrite=True)

    def test_overwrite_only_pat_and_epci_fields(self, mock):
        with self.assertRaises(CommandError):
            call_command(COMMAND_NAME, fields=["pat_list", "department"], overwrite=True)

    def test_fields_requires_overwrite(self, mock):
        with self.assertRaises(CommandError):
            call_command(COMMAND_NAME, fields=["pat_list"])

    def test_overwrite_pat_dataset_unavailable(self, mock):
        cache.clear()
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock, success=False)
        canteen = CanteenFactory(city_insee_code="38039", pat_list=["9999"], pat_lib_list=["PAT Inconnu"])

        with self.assertRaises(CommandError):
            call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.pat_list, ["9999"])  # not cleared


@requests_mock.Mocker()
class CanteenUpdateGeoDataUsingCityInseeCodeCommandOverwritePATTest(TestCase):
    def setUp(self):
        cache.clear()  # clear cache before each test

    def test_canteen_other_geo_fields_not_updated(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)
        canteen = CanteenFactory(
            city_insee_code="38039", pat_list=[], pat_lib_list=[], epci=None, department=None, region=None
        )
        modification_date = canteen.modification_date

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.pat_list, ["1294", "1295"])  # updated
        self.assertIsNone(canteen.epci)
        self.assertIsNone(canteen.department)
        self.assertEqual(canteen.modification_date, modification_date)
        self.assertIn("Données PAT MAJ", canteen.history.first().history_change_reason)

    def test_canteen_pat_lib_list_decoded(self, mock):
        # the PAT csv is Windows-1252, served with a "charset=utf-8" header (see mock_get_pat_csv)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)
        canteen = CanteenFactory(city_insee_code="38039", pat_list=[], pat_lib_list=[])
        canteen_lille = CanteenFactory(city_insee_code="59512", pat_list=[], pat_lib_list=[])

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(
            canteen.pat_lib_list,
            [
                "PAT du Département de l'Isère",  # normalized (see normalize_geo_label): ’ → ', trailing space
                "Projet Alimentaire inter Territorial de la Grande région grenobloise",
            ],
        )
        canteen_lille.refresh_from_db()
        self.assertEqual(
            canteen_lille.pat_lib_list, ["PAT de la Métropole Européenne de Lille (MEL) - Cœur de métropole"]
        )

    def test_canteen_ok(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(
            city_insee_code="38039",
            pat_list=["1294", "1295"],
            pat_lib_list=[
                "PAT du Département de l'Isère",
                "Projet Alimentaire inter Territorial de la Grande région grenobloise",
            ],
        )

        self.assertEqual(len(canteen.pat_list), 2)
        self.assertEqual(len(canteen.pat_lib_list), 2)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 2)
        self.assertEqual(len(canteen.pat_lib_list), 2)

    def test_canteen_with_pat_lib_missing(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(city_insee_code="38039", pat_list=["1294", "1295"], pat_lib_list=[])

        self.assertEqual(len(canteen.pat_list), 2)
        self.assertEqual(len(canteen.pat_lib_list), 0)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 2)
        self.assertEqual(len(canteen.pat_lib_list), 2)  # updated

    def test_canteen_with_pat_half_missing(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(
            city_insee_code="38039", pat_list=["1294"], pat_lib_list=["PAT du Département de l'Isère"]
        )

        self.assertEqual(len(canteen.pat_list), 1)
        self.assertEqual(len(canteen.pat_lib_list), 1)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 2)  # updated
        self.assertEqual(len(canteen.pat_lib_list), 2)  # updated

    def test_canteen_with_pat_missing(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(city_insee_code="38039", pat_list=[], pat_lib_list=[])

        self.assertEqual(len(canteen.pat_list), 0)
        self.assertEqual(len(canteen.pat_lib_list), 0)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 2)  # updated
        self.assertEqual(len(canteen.pat_lib_list), 2)  # updated

    def test_canteen_with_pat_wrong(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(city_insee_code="38039", pat_list=["9999"], pat_lib_list=["PAT Inconnu"])

        self.assertEqual(len(canteen.pat_list), 1)
        self.assertEqual(len(canteen.pat_lib_list), 1)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 2)  # updated
        self.assertEqual(len(canteen.pat_lib_list), 2)  # updated

    def test_canteen_without_pat(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(city_insee_code="13209", pat_list=[], pat_lib_list=[])

        self.assertEqual(len(canteen.pat_list), 0)
        self.assertEqual(len(canteen.pat_lib_list), 0)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 0)
        self.assertEqual(len(canteen.pat_lib_list), 0)

    def test_canteen_with_pat_to_remove(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(
            city_insee_code="13209", pat_list=["1294"], pat_lib_list=["PAT du Département de l'Isère"]
        )

        self.assertEqual(len(canteen.pat_list), 1)
        self.assertEqual(len(canteen.pat_lib_list), 1)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 0)  # updated
        self.assertEqual(len(canteen.pat_lib_list), 0)  # updated

    def test_canteen_with_no_city_insee_code(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(city_insee_code=None, pat_list=[], pat_lib_list=[])

        self.assertEqual(len(canteen.pat_list), 0)
        self.assertEqual(len(canteen.pat_lib_list), 0)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 0)
        self.assertEqual(len(canteen.pat_lib_list), 0)

    def test_canteen_with_pat_missing_deleted(self, mock):
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(city_insee_code="38039", pat_list=[], pat_lib_list=[], deletion_date=timezone.now())

        self.assertEqual(len(canteen.pat_list), 0)
        self.assertEqual(len(canteen.pat_lib_list), 0)

        call_command(COMMAND_NAME, fields=["pat_list", "pat_lib_list"], overwrite=True, apply=True)

        canteen.refresh_from_db()

        self.assertEqual(len(canteen.pat_list), 2)  # updated
        self.assertEqual(len(canteen.pat_lib_list), 2)  # updated


@requests_mock.Mocker()
class CanteenUpdateGeoDataUsingCityInseeCodeCommandOverwriteEPCITest(TestCase):
    def setUp(self):
        cache.clear()  # clear cache before each test

    def test_canteen_epci_overwritten(self, mock):
        mock_fetch_epcis(mock)
        canteen_ok = CanteenFactory(city_insee_code="38185", epci="200040715", epci_lib="Grenoble-Alpes-Métropole")
        canteen_outdated = CanteenFactory(city_insee_code="38185", epci="245701222", epci_lib="CA du Val de Fensch")
        canteen_missing = CanteenFactory(city_insee_code="34172", epci=None, epci_lib=None)
        canteen_not_in_epci = CanteenFactory(
            city_insee_code="99999", epci="200040715", epci_lib="Grenoble-Alpes-Métropole"
        )
        canteen_arrondissement = CanteenFactory(city_insee_code="75115", epci=None, epci_lib=None)
        modification_date = canteen_outdated.modification_date

        call_command(COMMAND_NAME, fields=["epci", "epci_lib"], overwrite=True, apply=True)

        for canteen in [canteen_ok, canteen_outdated, canteen_missing, canteen_not_in_epci, canteen_arrondissement]:
            canteen.refresh_from_db()
        self.assertEqual(canteen_ok.history.count(), 0)  # unchanged: not saved
        self.assertEqual((canteen_outdated.epci, canteen_outdated.epci_lib), ("200040715", "Grenoble-Alpes-Métropole"))
        self.assertEqual(canteen_outdated.modification_date, modification_date)
        self.assertIn("Données EPCI MAJ (2025)", canteen_outdated.history.first().history_change_reason)
        self.assertEqual(
            (canteen_missing.epci, canteen_missing.epci_lib), ("243400017", "Montpellier Méditerranée Métropole")
        )
        self.assertEqual((canteen_not_in_epci.epci, canteen_not_in_epci.epci_lib), (None, None))  # cleared
        self.assertEqual(
            (canteen_arrondissement.epci, canteen_arrondissement.epci_lib), ("200054781", "Métropole du Grand Paris")
        )

    def test_canteen_other_geo_fields_not_updated(self, mock):
        mock_fetch_epcis(mock)
        canteen = CanteenFactory(city_insee_code="38185", epci=None, epci_lib=None, pat_list=[], department=None)

        call_command(COMMAND_NAME, fields=["epci", "epci_lib"], overwrite=True, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.epci, "200040715")
        self.assertEqual(canteen.pat_list, [])
        self.assertIsNone(canteen.department)

    def test_overwrite_epci_dataset_unavailable(self, mock):
        mock_fetch_epcis(mock, success=False)
        canteen = CanteenFactory(city_insee_code="38185", epci="245701222", epci_lib="CA du Val de Fensch")

        with self.assertRaises(CommandError):
            call_command(COMMAND_NAME, fields=["epci", "epci_lib"], overwrite=True, apply=True)

        canteen.refresh_from_db()
        self.assertEqual(canteen.epci, "245701222")  # not cleared
