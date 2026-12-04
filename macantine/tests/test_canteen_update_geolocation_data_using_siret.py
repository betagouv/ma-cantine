import requests_mock
from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone

from common.api.datagouv.pat import mock_get_pat_csv, mock_get_pat_dataset_resource
from common.api.decoupage_administratif import mock_fetch_communes, mock_fetch_epcis
from common.api.recherche_entreprises import mock_fetch_geo_data_from_siret
from data.factories import CanteenFactory
from data.models import Canteen


@requests_mock.Mocker()
class CanteenUpdateGeolocationDataUsingSiretCommandTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_siren = CanteenFactory(siret=None, siren_unite_legale="123456789", city_insee_code="59512")
        cls.canteen_siret_unknown = CanteenFactory(siret="00000000000000", city_insee_code="12345")
        cls.canteen_siret_closed_deleted = CanteenFactory(
            siret="21380185500072", city_insee_code="38185", deletion_date=timezone.now()
        )
        cls.canteen_siret_city_insee_code_ok = CanteenFactory(siret="92341284500011", city_insee_code="59512")
        cls.canteen_siret_city_insee_code_mismatch = CanteenFactory(city_insee_code="12345")
        cls.canteen_siret_postal_code_ok = CanteenFactory(
            siret="21340172201787", city_insee_code="34172", postal_code="34070"
        )
        cls.canteen_siret_postal_code_mismatch = CanteenFactory(city_insee_code="34172", postal_code="99999")
        Canteen.objects.filter(
            id__in=[cls.canteen_siret_city_insee_code_mismatch.id, cls.canteen_siret_postal_code_mismatch.id]
        ).update(siret="92341284500011")
        # postal code mismatch (same city_insee_code), with siret_etat_administratif already set
        cls.canteen_siret_postal_code_mismatch_etat_set = CanteenFactory(
            city_insee_code="59512", postal_code="99999", siret_etat_administratif="A"
        )
        # siret_inconnu set by a previous run, but the SIRET is now found
        cls.canteen_siret_inconnu_found = CanteenFactory(
            city_insee_code="34172", postal_code="34070", siret_inconnu=True
        )
        # API error (HTTP error, rate limit, timeout...)
        cls.canteen_siret_api_error = CanteenFactory(
            city_insee_code="38185", postal_code="38000", siret_etat_administratif="A"
        )
        # city_insee_code missing (e.g. API error when the canteen was created)
        cls.canteen_siret_city_insee_code_missing = CanteenFactory(city_insee_code="59512")
        Canteen.objects.filter(id=cls.canteen_siret_postal_code_mismatch_etat_set.id).update(siret="92341284500011")
        Canteen.objects.filter(id=cls.canteen_siret_city_insee_code_missing.id).update(
            siret="92341284500011",
            **{field: None for field in Canteen.GEO_FIELDS if field not in Canteen.GEO_PAT_FIELDS},
        )
        Canteen.objects.filter(id=cls.canteen_siret_inconnu_found.id).update(siret="21340172201787")
        Canteen.objects.filter(id=cls.canteen_siret_api_error.id).update(siret="11111111111111")

    def test_command(self, mock):
        mock_fetch_geo_data_from_siret(mock, siret="00000000000000", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="21380185500072", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="92341284500011", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="21340172201787", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="11111111111111", success=False)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        self.assertEqual(Canteen.all_objects.count(), 11)
        self.assertEqual(Canteen.objects.count(), 10)

        self.assertEqual(self.canteen_siret_unknown.city_insee_code, "12345")
        self.assertEqual(self.canteen_siret_unknown.siret_inconnu, False)
        self.assertEqual(self.canteen_siret_unknown.siret_etat_administratif, None)
        self.assertEqual(self.canteen_siret_closed_deleted.siret_etat_administratif, None)
        self.assertEqual(self.canteen_siret_city_insee_code_ok.city_insee_code, "59512")
        self.assertEqual(self.canteen_siret_city_insee_code_mismatch.city_insee_code, "12345")
        self.assertEqual(self.canteen_siret_city_insee_code_mismatch.siret_etat_administratif, None)
        self.assertEqual(self.canteen_siret_postal_code_ok.postal_code, "34070")
        self.assertEqual(self.canteen_siret_postal_code_mismatch.postal_code, "99999")
        self.assertEqual(self.canteen_siret_postal_code_mismatch.siret_etat_administratif, None)
        self.assertEqual(self.canteen_siret_postal_code_mismatch_etat_set.siret_etat_administratif, "A")
        self.assertEqual(self.canteen_siret_inconnu_found.siret_inconnu, True)
        self.canteen_siret_city_insee_code_missing.refresh_from_db()
        self.assertIsNone(self.canteen_siret_city_insee_code_missing.city_insee_code)
        self.assertIsNone(self.canteen_siret_city_insee_code_missing.postal_code)

        call_command("canteen_update_geolocation_data_using_siret", apply=True)

        self.canteen_siret_unknown.refresh_from_db()
        self.canteen_siret_closed_deleted.refresh_from_db()
        self.canteen_siret_city_insee_code_ok.refresh_from_db()
        self.canteen_siret_city_insee_code_mismatch.refresh_from_db()
        self.canteen_siret_postal_code_ok.refresh_from_db()
        self.canteen_siret_postal_code_mismatch.refresh_from_db()
        self.canteen_siret_postal_code_mismatch_etat_set.refresh_from_db()
        self.canteen_siret_inconnu_found.refresh_from_db()
        self.canteen_siret_api_error.refresh_from_db()
        self.canteen_siret_city_insee_code_missing.refresh_from_db()

        self.assertEqual(self.canteen_siret_unknown.city_insee_code, "12345")  # not reset (yet ?)
        self.assertEqual(self.canteen_siret_unknown.siret_inconnu, True)  # updated
        self.assertEqual(self.canteen_siret_unknown.siret_etat_administratif, None)  # unchanged
        self.assertEqual(self.canteen_siret_closed_deleted.siret_etat_administratif, "F")  # updated
        self.assertEqual(self.canteen_siret_city_insee_code_ok.city_insee_code, "59512")  # unchanged
        self.assertEqual(self.canteen_siret_city_insee_code_ok.siret_etat_administratif, "A")  # updated
        self.assertEqual(self.canteen_siret_city_insee_code_mismatch.city_insee_code, "59512")  # reset & updated
        self.assertEqual(self.canteen_siret_city_insee_code_mismatch.siret_etat_administratif, "A")  # updated
        self.assertEqual(self.canteen_siret_postal_code_ok.postal_code, "34070")  # unchanged
        self.assertEqual(self.canteen_siret_postal_code_mismatch.postal_code, "59100")  # reset & updated
        self.assertEqual(self.canteen_siret_postal_code_mismatch.siret_etat_administratif, "A")  # updated
        self.assertEqual(self.canteen_siret_postal_code_mismatch_etat_set.postal_code, "59100")  # reset & updated
        self.assertEqual(self.canteen_siret_postal_code_mismatch_etat_set.siret_etat_administratif, "A")  # kept
        self.assertEqual(self.canteen_siret_inconnu_found.siret_inconnu, False)  # updated
        self.assertEqual(self.canteen_siret_inconnu_found.siret_etat_administratif, "A")  # updated
        self.assertEqual(self.canteen_siret_api_error.city_insee_code, "38185")  # unchanged
        self.assertEqual(self.canteen_siret_api_error.postal_code, "38000")  # unchanged
        self.assertEqual(self.canteen_siret_api_error.siret_inconnu, False)  # unchanged
        self.assertEqual(self.canteen_siret_api_error.siret_etat_administratif, "A")  # unchanged
        self.assertEqual(self.canteen_siret_city_insee_code_missing.city_insee_code, "59512")  # filled
        self.assertEqual(self.canteen_siret_city_insee_code_missing.postal_code, "59100")  # filled (signal)
        self.assertEqual(self.canteen_siret_city_insee_code_missing.department, "59")  # filled (signal)
        self.assertEqual(self.canteen_siret_city_insee_code_missing.siret_etat_administratif, "A")  # updated

    def test_command_only_missing_city_insee_code(self, mock):
        mock_fetch_geo_data_from_siret(mock, siret="92341284500011", success=True)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        call_command("canteen_update_geolocation_data_using_siret", only_missing_city_insee_code=True, apply=True)

        # only 1 API call (the canteen without city_insee_code)
        siret_calls = [request for request in mock.request_history if "q=" in request.url]
        self.assertEqual(len(siret_calls), 1)
        self.canteen_siret_city_insee_code_missing.refresh_from_db()
        self.assertEqual(self.canteen_siret_city_insee_code_missing.city_insee_code, "59512")  # filled
        self.assertEqual(self.canteen_siret_city_insee_code_missing.postal_code, "59100")  # filled (signal)
        # the other canteens are not processed
        self.canteen_siret_city_insee_code_mismatch.refresh_from_db()
        self.assertEqual(self.canteen_siret_city_insee_code_mismatch.city_insee_code, "12345")  # unchanged

    def test_command_dry_run(self, mock):
        mock_fetch_geo_data_from_siret(mock, siret="00000000000000", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="21380185500072", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="92341284500011", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="21340172201787", success=True)
        mock_fetch_geo_data_from_siret(mock, siret="11111111111111", success=False)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        call_command("canteen_update_geolocation_data_using_siret")

        self.canteen_siret_unknown.refresh_from_db()
        self.canteen_siret_closed_deleted.refresh_from_db()
        self.canteen_siret_city_insee_code_ok.refresh_from_db()
        self.canteen_siret_city_insee_code_mismatch.refresh_from_db()
        self.canteen_siret_postal_code_ok.refresh_from_db()
        self.canteen_siret_postal_code_mismatch.refresh_from_db()
        self.canteen_siret_city_insee_code_missing.refresh_from_db()

        self.assertEqual(self.canteen_siret_unknown.siret_inconnu, False)
        self.assertEqual(self.canteen_siret_closed_deleted.siret_etat_administratif, None)
        self.assertEqual(self.canteen_siret_city_insee_code_ok.city_insee_code, "59512")
        self.assertEqual(self.canteen_siret_city_insee_code_mismatch.city_insee_code, "12345")
        self.assertEqual(self.canteen_siret_city_insee_code_mismatch.siret_etat_administratif, None)
        self.assertEqual(self.canteen_siret_postal_code_ok.postal_code, "34070")
        self.assertEqual(self.canteen_siret_postal_code_mismatch.postal_code, "99999")
        self.assertEqual(self.canteen_siret_postal_code_mismatch.siret_etat_administratif, None)
        self.assertIsNone(self.canteen_siret_city_insee_code_missing.city_insee_code)
