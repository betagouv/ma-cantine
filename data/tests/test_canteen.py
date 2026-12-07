import requests_mock
from django.core.exceptions import NON_FIELD_ERRORS, ValidationError
from django.db import IntegrityError
from django.test import TestCase, TransactionTestCase
from freezegun import freeze_time

from common.api.datagouv.pat import mock_get_pat_csv, mock_get_pat_dataset_resource
from common.api.decoupage_administratif import mock_fetch_communes, mock_fetch_epcis
from common.api.recherche_entreprises import mock_fetch_geo_data_from_siret, mock_fetch_geo_data_from_siren
from common.tests.utils import date_after_campaign, date_before_campaign, date_in_campaign, date_in_campaign_correction
from data.factories import CanteenFactory, DiagnosticFactory, PurchaseFactory, UserFactory
from data.models import Canteen, Diagnostic, Sector, SectorCategory, Teledeclaration
from data.models.creation_source import CreationSource
from data.models.geo import Department, Region
from data.validators import canteen as canteen_validators


class CanteenModelSaveTest(TransactionTestCase):
    @classmethod
    def setUpTestData(cls):
        pass

    def test_canteen_name_validation(self):
        for TUPLE_OK in [
            ("  ", "  "),
            (" canteen ", " canteen "),
            ("Cantéen", "Cantéen"),
            ("Canteen 123", "Canteen 123"),
            ("Canteen - A !@#$%^&*()", "Canteen - A !@#$%^&*()"),
        ]:
            with self.subTest(name=TUPLE_OK[0]):
                canteen = CanteenFactory(name=TUPLE_OK[0])
                self.assertEqual(canteen.name, TUPLE_OK[1])
        for VALUE_NOT_OK in [None, ""]:
            with self.subTest(name=VALUE_NOT_OK):
                self.assertRaises(ValidationError, Canteen.objects.create, name=VALUE_NOT_OK)

    def test_canteen_siret_validation(self):
        for TUPLE_OK in [
            ("756 656 218 99905", "75665621899905"),
            ("75665621899905", "75665621899905"),
            (75665621899905, "75665621899905"),
        ]:
            with self.subTest(
                siret=TUPLE_OK[0],
            ):
                canteen = CanteenFactory(siret=TUPLE_OK[0], siren_unite_legale=None)
                self.assertEqual(canteen.siret, TUPLE_OK[1])
                canteen.delete()  # to avoid unique siret constraint
        for VALUE_NOT_OK in [None, "", "  ", "123", "923412845000115", "1234567890123A"]:
            with self.subTest(siret=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, siret=VALUE_NOT_OK, siren_unite_legale=None)

    def test_canteen_siren_unite_legale_validation(self):
        for TUPLE_OK in [
            ("756 656 218", "756656218"),
            ("756656218", "756656218"),
            (756656218, "756656218"),
        ]:
            with self.subTest(siren_unite_legale=TUPLE_OK):
                canteen = CanteenFactory(siret=None, siren_unite_legale=TUPLE_OK[0])
                self.assertEqual(canteen.siren_unite_legale, TUPLE_OK[1])
        for VALUE_NOT_OK in [None, "", "  ", "123", "9234128450", "92341284A"]:
            with self.subTest(siren_unite_legale=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, siret=None, siren_unite_legale=VALUE_NOT_OK)

    def test_canteen_siret_or_siren_unite_legale_validation(self):
        for TUPLE_OK in [
            ("75665621899905", None),
            ("75665621899905", ""),
            (None, "756656218"),
            ("", "756656218"),
        ]:
            with self.subTest(siret=TUPLE_OK[0], siren_unite_legale=TUPLE_OK[1]):
                canteen = CanteenFactory(siret=TUPLE_OK[0], siren_unite_legale=TUPLE_OK[1])
                canteen.delete()  # to avoid unique siret constraint
                self.assertEqual(canteen.siret, TUPLE_OK[0])
                self.assertEqual(canteen.siren_unite_legale, TUPLE_OK[1])
        for TUPLE_NOT_OK in [
            ("75665621899905", "756656218"),
            ("75665621899905", "756 656 218"),
            ("", ""),
            (None, None),
            ("", None),
            (None, ""),
        ]:
            with self.subTest(siret=TUPLE_NOT_OK[0], siren_unite_legale=TUPLE_NOT_OK[1]):
                self.assertRaises(
                    ValidationError,
                    CanteenFactory,
                    siret=TUPLE_NOT_OK[0],
                    siren_unite_legale=TUPLE_NOT_OK[1],
                )

    def test_canteen_siret_required_if_central_validation(self):
        for production_type in [Canteen.ProductionType.CENTRAL, Canteen.ProductionType.CENTRAL_SERVING]:
            for TUPLE_NOT_OK in [
                ("", "756656218"),
                (None, "756656218"),
            ]:
                with self.subTest(
                    production_type=production_type,
                    siret=TUPLE_NOT_OK[0],
                    siren_unite_legale=TUPLE_NOT_OK[1],
                ):
                    self.assertRaises(
                        ValidationError,
                        CanteenFactory,
                        production_type=production_type,
                        siret=TUPLE_NOT_OK[0],
                        siren_unite_legale=TUPLE_NOT_OK[1],
                    )

    def test_canteen_siret_unique_validation(self):
        central_kitchen = CanteenFactory(
            siret="21590350100017", production_type=Canteen.ProductionType.CENTRAL, skip_validations=True
        )
        canteen_existing = CanteenFactory(siret="75665621899905", siren_unite_legale=None)
        # on create
        for VALUE_NOT_OK in ["75665621899905", "756 656 218 99905", 75665621899905]:
            with self.subTest(siret=VALUE_NOT_OK):
                self.assertRaises(
                    ValidationError,
                    CanteenFactory,
                    siret=VALUE_NOT_OK,
                    siren_unite_legale=None,
                )
        # on update
        central_kitchen.siret = canteen_existing.siret
        self.assertRaises(ValidationError, central_kitchen.save)

    def test_canteen_city_insee_code_validation(self):
        for TUPLE_OK in [(None, None), ("", ""), ("  ", "  "), ("12345", "12345"), ("12A45", "12A45")]:
            with self.subTest(city_insee_code=TUPLE_OK[0]):
                canteen = CanteenFactory(city_insee_code=TUPLE_OK[0])
                self.assertEqual(canteen.city_insee_code, TUPLE_OK[1])
        for VALUE_NOT_OK in ["123456"]:
            with self.subTest(city_insee_code=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, city_insee_code=VALUE_NOT_OK)

    def test_canteen_epci_validation(self):
        for TUPLE_OK in [(None, None), ("", ""), ("  ", ""), ("756 656 218", "756656218"), ("756656218", "756656218")]:
            with self.subTest(epci=TUPLE_OK[0]):
                canteen = CanteenFactory(epci=TUPLE_OK[0])
                self.assertEqual(canteen.epci, TUPLE_OK[1])
        for VALUE_NOT_OK in ["123", "9234128450", "92341284A"]:
            with self.subTest(epci=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, epci=VALUE_NOT_OK)

    def test_canteen_department_validation(self):
        for TUPLE_OK in [(None, None), ("", ""), *((key, key) for key in Department.values)]:
            with self.subTest(department=TUPLE_OK[0]):
                canteen = CanteenFactory(department=TUPLE_OK[0])
                self.assertEqual(canteen.department, TUPLE_OK[1])
        for VALUE_NOT_OK in ["  ", 123, "invalid", "123", "999", "2a", "2C"]:
            with self.subTest(department=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, department=VALUE_NOT_OK)

    def test_canteen_region_validation(self):
        for TUPLE_OK in [(None, None), ("", ""), *((key, key) for key in Region.values)]:
            with self.subTest(region=TUPLE_OK[0]):
                canteen = CanteenFactory(region=TUPLE_OK[0])
                self.assertEqual(canteen.region, TUPLE_OK[1])
        for VALUE_NOT_OK in ["  ", 123, "invalid", "123", "999"]:
            with self.subTest(region=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, region=VALUE_NOT_OK)

    def test_canteen_daily_meal_count_validation(self):
        for TUPLE_OK in [(3, 3), (50, 50), ("123", 123), (10.5, 10)]:
            with self.subTest(daily_meal_count=TUPLE_OK[0]):
                canteen = CanteenFactory(daily_meal_count=TUPLE_OK[0], yearly_meal_count=1000)
                self.assertEqual(canteen.daily_meal_count, TUPLE_OK[1])
        for VALUE_NOT_OK in [None, "", 0, -1, -100, 2, "10.5", "10,5", "invalid"]:
            with self.subTest(daily_meal_count=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, daily_meal_count=VALUE_NOT_OK)

    def test_canteen_yearly_meal_count_validation(self):
        for TUPLE_OK in [(420, 420), ("1234", 1234), (1234.5, 1234)]:
            with self.subTest(yearly_meal_count=TUPLE_OK[0]):
                canteen = CanteenFactory(daily_meal_count=10, yearly_meal_count=TUPLE_OK[0])
                self.assertEqual(canteen.yearly_meal_count, TUPLE_OK[1])
        for VALUE_NOT_OK in [None, "", 0, -1, -100, 419, "1234.5", "1234,5", "invalid"]:
            with self.subTest(yearly_meal_count=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, yearly_meal_count=VALUE_NOT_OK)

    def test_canteen_daily_less_than_yearly_meal_count_validation(self):
        for TUPLE_OK in [(3, 420)]:
            with self.subTest(daily_meal_count=TUPLE_OK[0], yearly_meal_count=TUPLE_OK[1]):
                canteen = CanteenFactory(daily_meal_count=TUPLE_OK[0], yearly_meal_count=TUPLE_OK[1])
                self.assertEqual(canteen.daily_meal_count, TUPLE_OK[0])
                self.assertEqual(canteen.yearly_meal_count, TUPLE_OK[1])
        for TUPLE_NOT_OK in [(1000, 1000), (1001, 1000)]:
            with self.subTest(daily_meal_count=TUPLE_NOT_OK[0], yearly_meal_count=TUPLE_NOT_OK[1]):
                self.assertRaises(
                    ValidationError,
                    CanteenFactory,
                    daily_meal_count=TUPLE_NOT_OK[0],
                    yearly_meal_count=TUPLE_NOT_OK[1],
                )

    def test_canteen_management_type_validation(self):
        for TUPLE_OK in [(key, key) for key in Canteen.ManagementType.values]:
            with self.subTest(management_type=TUPLE_OK[0]):
                canteen = CanteenFactory(management_type=TUPLE_OK[0])
                self.assertEqual(canteen.management_type, TUPLE_OK[1])
        for VALUE_NOT_OK in [None, "", "  ", 123, "invalid"]:
            with self.subTest(management_type=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, management_type=VALUE_NOT_OK)

    def test_canteen_production_type_validation(self):
        """
        - the field is mandatory
        - the field should be one of the choices
        - some types are not available anymore (CENTRAL & CENTRAL_SERVING)
        """
        PRODUCTION_TYPES_NOT_ALLOWED = [Canteen.ProductionType.CENTRAL, Canteen.ProductionType.CENTRAL_SERVING]
        for TUPLE_OK in [
            (key, key) for key in Canteen.ProductionType.values if key not in PRODUCTION_TYPES_NOT_ALLOWED
        ]:
            with self.subTest(production_type=TUPLE_OK[0]):
                canteen = CanteenFactory(production_type=TUPLE_OK[0])
                self.assertEqual(canteen.production_type, TUPLE_OK[1])
        for VALUE_NOT_OK in [None, "", "  ", 123, "invalid", *PRODUCTION_TYPES_NOT_ALLOWED]:
            with self.subTest(production_type=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, production_type=VALUE_NOT_OK)
        # cannot change a Canteen to CENTRAL & CENTRAL_SERVING either
        canteen = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        for production_type in [Canteen.ProductionType.CENTRAL, Canteen.ProductionType.CENTRAL_SERVING]:
            canteen.production_type = production_type
            self.assertRaises(ValidationError, canteen.save)

    def test_canteen_economic_model_validation(self):
        # groupe: must be empty
        for production_type in [Canteen.ProductionType.GROUPE]:
            for TUPLE_OK in [(None, None), ("", "")]:
                with self.subTest(
                    siren_unite_legale="756656218", production_type=production_type, economic_model=TUPLE_OK[0]
                ):
                    canteen = CanteenFactory(production_type=production_type, economic_model=TUPLE_OK[0])
                    self.assertEqual(canteen.economic_model, TUPLE_OK[1])
            for VALUE_NOT_OK in [key for key, _ in Canteen.EconomicModel.choices]:
                with self.subTest(production_type=production_type, economic_model=VALUE_NOT_OK):
                    self.assertRaises(
                        ValidationError,
                        CanteenFactory,
                        production_type=production_type,
                        economic_model=VALUE_NOT_OK,
                    )
        for production_type in [
            Canteen.ProductionType.ON_SITE,
            Canteen.ProductionType.ON_SITE_CENTRAL,
        ]:
            for TUPLE_OK in [(key, key) for key in Canteen.EconomicModel.values]:
                with self.subTest(economic_model=TUPLE_OK[0]):
                    canteen = CanteenFactory(production_type=production_type, economic_model=TUPLE_OK[0])
                    self.assertEqual(canteen.economic_model, TUPLE_OK[1])
            for VALUE_NOT_OK in [None, "", "  ", 123, "invalid"]:
                with self.subTest(economic_model=VALUE_NOT_OK):
                    self.assertRaises(
                        ValidationError, CanteenFactory, production_type=production_type, economic_model=VALUE_NOT_OK
                    )

    def test_canteen_sector_list_validation(self):
        # groupe: must be empty
        for production_type in [Canteen.ProductionType.GROUPE]:
            for TUPLE_OK in [([], [])]:
                with self.subTest(production_type=production_type, sector_list=TUPLE_OK[0]):
                    canteen = CanteenFactory(production_type=production_type, sector_list=TUPLE_OK[0])
                    self.assertEqual(canteen.sector_list, TUPLE_OK[1])
            for VALUE_NOT_OK in [None]:
                with self.subTest(production_type=production_type, sector_list=VALUE_NOT_OK):
                    self.assertRaises(
                        IntegrityError, CanteenFactory, production_type=production_type, sector_list=VALUE_NOT_OK
                    )
            for VALUE_NOT_OK in [[Sector.EDUCATION_PRIMAIRE], [9999], ["invalid"], [Sector.EDUCATION_PRIMAIRE, 9999]]:
                with self.subTest(production_type=production_type, sector_list=VALUE_NOT_OK):
                    self.assertRaises(
                        ValidationError, CanteenFactory, production_type=production_type, sector_list=VALUE_NOT_OK
                    )
        # other types: must be filled, between 1 & 3
        for production_type in [
            Canteen.ProductionType.ON_SITE,
            Canteen.ProductionType.ON_SITE_CENTRAL,
        ]:
            for TUPLE_OK in [
                ([Sector.EDUCATION_PRIMAIRE], [Sector.EDUCATION_PRIMAIRE]),
                (
                    [Sector.EDUCATION_PRIMAIRE, Sector.SANTE_HOPITAL],
                    [Sector.EDUCATION_PRIMAIRE, Sector.SANTE_HOPITAL],
                ),
                (
                    [Sector.EDUCATION_PRIMAIRE, Sector.SANTE_HOPITAL, Sector.ENTERPRISE_ENTREPRISE],
                    [Sector.EDUCATION_PRIMAIRE, Sector.SANTE_HOPITAL, Sector.ENTERPRISE_ENTREPRISE],
                ),
            ]:
                with self.subTest(production_type=production_type, sector_list=TUPLE_OK[0]):
                    canteen = CanteenFactory(production_type=production_type, sector_list=TUPLE_OK[0])
                    self.assertEqual(canteen.sector_list, TUPLE_OK[1])
            for VALUE_NOT_OK in [None]:
                with self.subTest(production_type=production_type, sector_list=VALUE_NOT_OK):
                    self.assertRaises(
                        IntegrityError, CanteenFactory, production_type=production_type, sector_list=VALUE_NOT_OK
                    )
            for VALUE_NOT_OK in [
                [],
                [
                    Sector.EDUCATION_PRIMAIRE,
                    Sector.SANTE_HOPITAL,
                    Sector.ENTERPRISE_ENTREPRISE,
                    Sector.ADMINISTRATION_ADMINISTRATIF,
                ],
                [999],
                ["invalid"],
                [Sector.EDUCATION_PRIMAIRE, 9999],
            ]:
                with self.subTest(production_type=production_type, sector_list=VALUE_NOT_OK):
                    self.assertRaises(
                        ValidationError, CanteenFactory, production_type=production_type, sector_list=VALUE_NOT_OK
                    )

    def test_canteen_line_ministry_validation(self):
        for TUPLE_OK in [*((key, key) for key in Canteen.Ministries.values)]:
            with self.subTest(line_ministry=TUPLE_OK[0]):
                canteen = CanteenFactory(
                    line_ministry=TUPLE_OK[0],
                    economic_model=Canteen.EconomicModel.PUBLIC,
                    sector_list=[Sector.ADMINISTRATION_PRISON],
                )
                self.assertEqual(canteen.line_ministry, TUPLE_OK[1])
        for TUPLE_OK_EMPTY_PRIVATE in [(None, None), ("", "")]:
            with self.subTest(line_ministry=TUPLE_OK_EMPTY_PRIVATE[0]):
                canteen = CanteenFactory(
                    line_ministry=TUPLE_OK_EMPTY_PRIVATE[0],
                    economic_model=Canteen.EconomicModel.PRIVATE,
                    sector_list=[Sector.ADMINISTRATION_PRISON],
                )
                self.assertEqual(canteen.line_ministry, TUPLE_OK_EMPTY_PRIVATE[1])
        for TUPLE_OK_EMPTY_NO_SECTOR_REQUIRED in [(None, None), ("", "")]:
            with self.subTest(line_ministry=TUPLE_OK_EMPTY_NO_SECTOR_REQUIRED[0]):
                canteen = CanteenFactory(
                    line_ministry=TUPLE_OK_EMPTY_NO_SECTOR_REQUIRED[0],
                    economic_model=Canteen.EconomicModel.PUBLIC,
                    sector_list=[Sector.ENTERPRISE_ENTREPRISE],
                )
                self.assertEqual(canteen.line_ministry, TUPLE_OK_EMPTY_NO_SECTOR_REQUIRED[1])
        for VALUE_NOT_OK in ["  ", 123, "invalid"]:
            with self.subTest(
                line_ministry=VALUE_NOT_OK,
                economic_model=Canteen.EconomicModel.PUBLIC,
                sector_list=[Sector.ADMINISTRATION_PRISON],
            ):
                self.assertRaises(ValidationError, CanteenFactory, line_ministry=VALUE_NOT_OK)
        for VALUE_NOT_OK_PRIVATE in [*((key, key) for key in Canteen.Ministries.values)]:
            with self.subTest(
                line_ministry=VALUE_NOT_OK_PRIVATE[0],
                economic_model=Canteen.EconomicModel.PRIVATE,
                sector_list=[Sector.ADMINISTRATION_PRISON],
            ):
                self.assertRaises(ValidationError, CanteenFactory, line_ministry=VALUE_NOT_OK[1])
        for VALUE_NOT_OK_EMPTY_NO_SECTOR_REQUIRED in [*((key, key) for key in Canteen.Ministries.values)]:
            with self.subTest(
                line_ministry=VALUE_NOT_OK_EMPTY_NO_SECTOR_REQUIRED[0],
                economic_model=Canteen.EconomicModel.PUBLIC,
                sector_list=[Sector.ENTERPRISE_ENTREPRISE],
            ):
                self.assertRaises(
                    ValidationError, CanteenFactory, line_ministry=VALUE_NOT_OK_EMPTY_NO_SECTOR_REQUIRED[1]
                )

    def test_canteen_groupe_fk_validation(self):
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_groupe_deleted = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_groupe_deleted.delete()
        canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL)

        # not a satellite or a site: must be empty
        for production_type in [Canteen.ProductionType.GROUPE]:
            for TUPLE_OK in [(None, None)]:
                with self.subTest(groupe=TUPLE_OK[0]):
                    canteen = CanteenFactory(production_type=production_type, groupe=TUPLE_OK[0])
                    self.assertEqual(canteen.groupe, TUPLE_OK[1])
            for VALUE_NOT_OK in [canteen_groupe.id, canteen_groupe_deleted.id, canteen_site.id, 9999, "", "invalid"]:
                with self.subTest(groupe=VALUE_NOT_OK):
                    self.assertRaises(ValueError, CanteenFactory, production_type=production_type, groupe=VALUE_NOT_OK)
        # satellite or site: can be filled
        for production_type in [Canteen.ProductionType.ON_SITE_CENTRAL, Canteen.ProductionType.ON_SITE]:
            for TUPLE_OK in [(None, None), (canteen_groupe, canteen_groupe)]:
                with self.subTest(groupe=TUPLE_OK[0]):
                    canteen = CanteenFactory(production_type=production_type, groupe=TUPLE_OK[0])
                    self.assertEqual(canteen.groupe, TUPLE_OK[1])
            for TUPLE_OK in [(None, None), (canteen_groupe.id, canteen_groupe)]:
                with self.subTest(groupe_id=TUPLE_OK[0]):
                    canteen = CanteenFactory(production_type=production_type, groupe_id=TUPLE_OK[0])
                    self.assertEqual(canteen.groupe, TUPLE_OK[1])
            for VALUE_NOT_OK in [canteen_site.id, canteen_groupe_deleted.id, 9999, "", "invalid"]:
                with self.subTest(groupe=VALUE_NOT_OK):
                    self.assertRaises(ValueError, CanteenFactory, production_type=production_type, groupe=VALUE_NOT_OK)
            for VALUE_NOT_OK in [canteen_site.id, 9999]:
                with self.subTest(groupe_id=VALUE_NOT_OK):
                    self.assertRaises(
                        ValidationError, CanteenFactory, production_type=production_type, groupe_id=VALUE_NOT_OK
                    )

    def test_canteen_central_producer_siret_validation(self):
        central_kitchen = CanteenFactory(
            siret="21590350100017", production_type=Canteen.ProductionType.CENTRAL, skip_validations=True
        )
        canteen_site = CanteenFactory(siret="83014132100034", production_type=Canteen.ProductionType.ON_SITE)

        for production_type in [Canteen.ProductionType.GROUPE, Canteen.ProductionType.ON_SITE_CENTRAL]:
            for TUPLE_OK in [
                ("215 903 501 00017", central_kitchen.siret),
                (central_kitchen.siret, central_kitchen.siret),
                (int(central_kitchen.siret), central_kitchen.siret),
                ("75665621899905", "75665621899905"),
            ]:
                with self.subTest(
                    production_type=production_type,
                    central_producer_siret=TUPLE_OK[0],
                ):
                    canteen = CanteenFactory(production_type=production_type, central_producer_siret=TUPLE_OK[0])
                    self.assertEqual(canteen.central_producer_siret, TUPLE_OK[1])
            # the canteen's central_producer_siret cannot be the canteen's own siret
            self.assertRaises(
                ValidationError,
                CanteenFactory,
                siret="21380185500015",
                production_type=production_type,
                central_producer_siret="21380185500015",
            )
        for production_type in [
            Canteen.ProductionType.GROUPE,
            Canteen.ProductionType.ON_SITE,
            Canteen.ProductionType.ON_SITE_CENTRAL,
        ]:
            for TUPLE_OK in [(None, None), ("", "")]:
                with self.subTest(
                    production_type=production_type,
                    central_producer_siret=TUPLE_OK[0],
                ):
                    canteen = CanteenFactory(production_type=production_type, central_producer_siret=TUPLE_OK[0])
                    self.assertEqual(canteen.central_producer_siret, TUPLE_OK[1])
        for production_type in [
            Canteen.ProductionType.ON_SITE,
        ]:
            for VALUE_NOT_OK in [
                "215 903 501 00017",
                central_kitchen.siret,
                int(central_kitchen.siret),
                canteen_site.siret,
                "75665621899905",
            ]:
                with self.subTest(
                    production_type=production_type,
                    siret=VALUE_NOT_OK,
                ):
                    self.assertRaises(
                        ValidationError,
                        CanteenFactory,
                        production_type=production_type,
                        central_producer_siret=VALUE_NOT_OK,
                    )

    def test_canteen_creation_source_validation(self):
        for TUPLE_OK in [(None, None), ("", ""), *((key, key) for key in CreationSource.values)]:
            with self.subTest(creation_source=TUPLE_OK[0]):
                canteen = CanteenFactory(creation_source=TUPLE_OK[0])
                self.assertEqual(canteen.creation_source, TUPLE_OK[1])
        for VALUE_NOT_OK in ["  ", 123, "invalid"]:
            with self.subTest(creation_source=VALUE_NOT_OK):
                self.assertRaises(ValidationError, CanteenFactory, creation_source=VALUE_NOT_OK)

    @requests_mock.Mocker()
    def test_canteen_siret_change_save_reset_and_refetch_geo_fields(self, mock):
        mock_fetch_geo_data_from_siret(mock, siret="21380185500072", success=True)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(siret="21340172201787", city_insee_code="34172", department="34", region="76")
        self.assertEqual(canteen.city_insee_code, "34172")

        canteen.siret = "21380185500072"
        canteen.save()

        self.assertEqual(canteen.city_insee_code, "38185")
        self.assertEqual(canteen.department, "38")
        self.assertEqual(canteen.region, "84")

    @requests_mock.Mocker()
    def test_canteen_siret_city_insee_code_change_save_reset_and_refetch_geo_fields(self, mock):
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(siret="21340172201787", city_insee_code="34172", department="34", region="76")
        self.assertEqual(canteen.city_insee_code, "34172")

        canteen.city_insee_code = "38185"
        canteen.save()

        self.assertEqual(canteen.city_insee_code, "38185")
        self.assertEqual(canteen.department, "38")
        self.assertEqual(canteen.region, "84")

    @requests_mock.Mocker()
    def test_canteen_siret_reset_geo_fields_keep_city_insee_code_refetch_geo_fields(self, mock):
        # e.g. canteen_update_geolocation_data_using_siret command (postal_code mismatch)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(
            siret="21340172201787", city_insee_code="34172", postal_code="99999", department="34", region="76"
        )

        canteen.reset_geo_fields(with_city_insee_code=False)
        canteen.refresh_from_db()

        self.assertEqual(canteen.city_insee_code, "34172")
        self.assertEqual(canteen.city, "Montpellier")
        self.assertEqual(canteen.postal_code, "34000")
        self.assertEqual(canteen.department, "34")
        self.assertEqual(canteen.region, "76")

    def test_canteen_siren_unite_legale_change_save_do_not_reset_geo_fields(self):
        canteen = CanteenFactory(siret=None, siren_unite_legale="923412845", city_insee_code="59512")
        self.assertEqual(canteen.city_insee_code, "59512")

        canteen.siren_unite_legale = "213401722"
        canteen.save()

        self.assertEqual(canteen.city_insee_code, "59512")
        # reset_geo_fields_if_siret_or_city_insee_code_changed was not triggered

    @requests_mock.Mocker()
    def test_canteen_siren_unite_legale_city_insee_code_change_save_reset_geo_fields(self, mock):
        mock_fetch_geo_data_from_siren(mock, siren="213401722", success=True)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(siret=None, siren_unite_legale="923412845", city_insee_code="59512")
        self.assertEqual(canteen.city_insee_code, "59512")

        canteen.siren_unite_legale = "213401722"
        canteen.city_insee_code = "34172"
        canteen.save()

        self.assertEqual(canteen.city_insee_code, "34172")
        self.assertEqual(canteen.department, "34")
        self.assertEqual(canteen.region, "76")

    @requests_mock.Mocker()
    def test_canteen_siret_change_to_siren_unite_legale_reset_geo_fields(self, mock):
        mock_fetch_geo_data_from_siren(mock, siren="923412845", success=True)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(siret="21340172201787", city_insee_code="34172", department="34", region="76")
        self.assertEqual(canteen.city_insee_code, "34172")

        canteen.siret = None
        canteen.siren_unite_legale = "923412845"
        canteen.city_insee_code = "59512"
        canteen.save()

        self.assertEqual(canteen.siren_unite_legale, "923412845")
        self.assertEqual(canteen.city_insee_code, "59512")
        self.assertEqual(canteen.department, "59")
        self.assertEqual(canteen.region, "32")

    @requests_mock.Mocker()
    def test_canteen_siren_unite_legale_change_to_siret_reset_geo_fields(self, mock):
        mock_fetch_geo_data_from_siret(mock, siret="21340172201787", success=True)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

        canteen = CanteenFactory(siret=None, siren_unite_legale="923412845", city_insee_code="59512")
        self.assertEqual(canteen.city_insee_code, "59512")

        canteen.siret = "21340172201787"
        canteen.siren_unite_legale = None
        canteen.save()

        self.assertEqual(canteen.siret, "21340172201787")
        self.assertEqual(canteen.city_insee_code, "34172")
        self.assertEqual(canteen.department, "34")
        self.assertEqual(canteen.region, "76")

    def test_canteen_skip_validations_on_save(self):
        canteen = CanteenFactory(siret="75665621899905", siren_unite_legale=None)
        canteen.siret = None

        # without skip_validations
        self.assertRaises(ValidationError, canteen.save)

        # with skip_validations
        canteen.save(skip_validations=True)
        self.assertEqual(canteen.siret, None)

    def test_canteen_factory_skip_validations(self):
        # without skip_validations
        self.assertRaises(ValidationError, CanteenFactory, siret=None, siren_unite_legale=None)

        # with skip_validations
        canteen = CanteenFactory(siret=None, siren_unite_legale=None, skip_validations=True)
        canteen.refresh_from_db()
        self.assertIsNone(canteen.siret)
        self.assertFalse(canteen.is_filled)  # still computed

    def test_canteen_dirty_fields_on_save(self):
        canteen = CanteenFactory(siret="21340172201787", city_insee_code="34172", department="34", region="76")
        self.assertFalse(canteen.is_dirty())
        self.assertEqual(canteen.get_dirty_fields(), {})

        canteen.siret = "21340172201787"  # same siret
        self.assertFalse(canteen.is_dirty())
        self.assertEqual(canteen.get_dirty_fields(), {})

        canteen.siret = "21380185500015"  # different siret
        self.assertTrue(canteen.is_dirty())
        self.assertEqual(canteen.get_dirty_fields(), {"siret": "21340172201787"})

        canteen.save()
        self.assertEqual(canteen.siret, "21380185500015")
        self.assertFalse(canteen.is_dirty())
        self.assertEqual(canteen.get_dirty_fields(), {})

    @requests_mock.Mocker()
    def test_canteen_siret_create_fill_geo_fields(self, mock):
        mock_fetch_geo_data_from_siret(mock, siret="21340172201787", success=True)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)
        # CanteenFactory skips the post_save signal
        # so we need to call save() to trigger the signal
        canteen = CanteenFactory.build(
            siret="21340172201787", city_insee_code=None, city=None, department=None, region=None
        )
        canteen.save()
        canteen.refresh_from_db()

        self.assertEqual(canteen.city_insee_code, "34172")
        self.assertEqual(canteen.city, "Montpellier")
        self.assertEqual(canteen.epci, "243400017")
        self.assertEqual(canteen.pat_list, ["1554", "1555"])
        self.assertEqual(canteen.department, "34")
        self.assertEqual(canteen.region, "76")

    @requests_mock.Mocker()
    def test_canteen_siret_with_city_insee_code_create_fill_geo_fields(self, mock):
        # frontend: the siret search already fills city_insee_code, city & postal_code
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)
        # CanteenFactory skips the post_save signal
        # so we need to call save() to trigger the signal
        canteen = CanteenFactory.build(
            siret="21340172201787",
            city_insee_code="34172",
            city="Montpellier",
            postal_code="34000",
            department=None,
            region=None,
        )
        canteen.save()
        canteen.refresh_from_db()

        self.assertEqual(canteen.city_insee_code, "34172")
        self.assertEqual(canteen.city, "Montpellier")
        self.assertEqual(canteen.postal_code, "34000")
        self.assertEqual(canteen.epci, "243400017")
        self.assertEqual(canteen.pat_list, ["1554", "1555"])
        self.assertEqual(canteen.department, "34")
        self.assertEqual(canteen.region, "76")

    @requests_mock.Mocker()
    def test_canteen_siren_create_fill_geo_fields(self, mock):
        # mock_fetch_geo_data_from_siren(mock, siren="923412845", success=True)
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)
        # CanteenFactory skips the post_save signal
        # so we need to call save() to trigger the signal
        canteen = CanteenFactory.build(
            siret=None,
            siren_unite_legale="923412845",
            city_insee_code="59512",
            city=None,
            department=None,
            region=None,
        )
        canteen.save()
        canteen.refresh_from_db()

        self.assertEqual(canteen.city_insee_code, "59512")
        self.assertEqual(canteen.city, "Roubaix")
        self.assertEqual(canteen.epci, "200093201")
        self.assertEqual(canteen.pat_list, ["1415"])
        self.assertEqual(canteen.department, "59")
        self.assertEqual(canteen.region, "32")


class CanteenModelProductionTypeChangeValidationTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        cls.canteen_groupe_without_satellites = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)

    def test_groupe_with_satellites_cannot_change_production_type(self):
        self.canteen_groupe.production_type = Canteen.ProductionType.ON_SITE
        with self.assertRaises(ValidationError) as context:
            self.canteen_groupe.save()
        self.assertIn(
            "Impossible de modifier le type de ce groupe car il a encore 1 cantine(s) rattachée(s).",
            context.exception.message_dict["production_type"],
        )

    def test_groupe_without_satellites_can_change_production_type(self):
        self.canteen_groupe_without_satellites.production_type = Canteen.ProductionType.ON_SITE
        errors = canteen_validators.validate_canteen_production_type_change(self.canteen_groupe_without_satellites)
        self.assertEqual(errors, {})

    def test_groupe_with_satellites_can_change_other_fields(self):
        self.canteen_groupe.name = "Nouveau nom"
        self.assertEqual(canteen_validators.validate_canteen_production_type_change(self.canteen_groupe), {})
        self.canteen_groupe.save()

    def test_not_groupe_can_change_production_type(self):
        self.canteen_site.production_type = Canteen.ProductionType.ON_SITE_CENTRAL
        self.assertEqual(canteen_validators.validate_canteen_production_type_change(self.canteen_site), {})


class CanteenModelGroupeChangeValidationTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe_1 = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_11 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe_1
        )
        cls.canteen_groupe_2 = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_21 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe_2
        )
        cls.canteen_satellite_0 = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL)
        # groupe_1 has a teledeclared diagnostic for the 2024 campaign
        groupe_manager = UserFactory()
        cls.canteen_groupe_1.managers.add(groupe_manager)
        with freeze_time("2025-01-20"):  # during the 2024 campaign
            cls.diagnostic_groupe_1 = DiagnosticFactory(canteen=cls.canteen_groupe_1, year=2024, valeur_totale=100)
            cls.diagnostic_groupe_1.teledeclare(applicant=groupe_manager)

    @freeze_time("2025-01-20")  # during the 2024 campaign
    def test_cannot_link_to_groupe_with_teledeclaration_during_campaign(self):
        self.canteen_satellite_0.groupe = self.canteen_groupe_1
        with self.assertRaises(ValidationError) as context:
            self.canteen_satellite_0.save()
        self.assertEqual(
            context.exception.message_dict["groupe"],
            [
                f"Le groupe « {self.canteen_groupe_1.name} » a déjà télédéclaré 2024 il n'est pas possible d'ajouter une cantine tant que la campagne de télédéclaration est en cours, ou il faut annuler la télédéclaration."
            ],
        )
        # also with skip_validations
        with self.assertRaises(ValidationError):
            self.canteen_satellite_0.save(skip_validations=True)
        # also on creation
        with self.assertRaises(ValidationError):
            CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=self.canteen_groupe_1)

    @freeze_time("2025-01-20")  # during the 2024 campaign
    def test_cannot_unlink_from_groupe_with_teledeclaration_during_campaign(self):
        self.canteen_satellite_11.groupe = None
        with self.assertRaises(ValidationError) as context:
            self.canteen_satellite_11.save()
        self.assertEqual(
            context.exception.message_dict["groupe"],
            [
                f"Le groupe « {self.canteen_groupe_1.name} » a déjà télédéclaré 2024 il n'est pas possible de retirer une cantine tant que la campagne de télédéclaration est en cours, ou il faut annuler la télédéclaration."
            ],
        )
        # also with skip_validations
        with self.assertRaises(ValidationError):
            self.canteen_satellite_11.save(skip_validations=True)
        self.canteen_satellite_11.refresh_from_db()
        self.assertEqual(self.canteen_satellite_11.groupe, self.canteen_groupe_1)

    @freeze_time("2025-01-20")  # during the 2024 campaign
    def test_cannot_move_from_or_to_groupe_with_teledeclaration_during_campaign(self):
        # from groupe_1 (teledeclared) to groupe_2
        self.canteen_satellite_11.groupe = self.canteen_groupe_2
        with self.assertRaises(ValidationError):
            self.canteen_satellite_11.save(skip_validations=True)
        # from groupe_2 to groupe_1 (teledeclared)
        self.canteen_satellite_21.groupe = self.canteen_groupe_1
        with self.assertRaises(ValidationError):
            self.canteen_satellite_21.save(skip_validations=True)

    @freeze_time("2025-01-20")  # during the 2024 campaign
    def test_can_update_canteen_without_groupe_change_during_campaign(self):
        self.canteen_satellite_11.yearly_meal_count = 5000
        self.canteen_satellite_11.save()
        self.canteen_satellite_11.refresh_from_db()
        self.assertEqual(self.canteen_satellite_11.yearly_meal_count, 5000)

    @freeze_time("2025-01-20")  # during the 2024 campaign
    def test_can_link_unlink_groupe_without_teledeclaration_during_campaign(self):
        self.canteen_satellite_0.groupe = self.canteen_groupe_2
        self.canteen_satellite_0.save()
        self.canteen_satellite_0.groupe = None
        self.canteen_satellite_0.save()

    @freeze_time("2025-01-20")  # during the 2024 campaign
    def test_can_link_unlink_groupe_with_teledeclaration_cancelled_during_campaign(self):
        self.diagnostic_groupe_1.cancel()
        self.canteen_satellite_0.groupe = self.canteen_groupe_1
        self.canteen_satellite_0.save()
        self.canteen_satellite_11.groupe = None
        self.canteen_satellite_11.save()

    @freeze_time("2025-07-20")  # after the 2024 campaign
    def test_can_link_unlink_groupe_with_teledeclaration_after_campaign(self):
        self.canteen_satellite_0.groupe = self.canteen_groupe_1
        self.canteen_satellite_0.save()
        self.canteen_satellite_11.groupe = None
        self.canteen_satellite_11.save()


class CanteenGroupeDeleteValidatorTest(TestCase):
    def test_validate(self):
        canteen_groupe_without_satellites = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_groupe_with_satellites = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe_with_satellites)
        canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)

        self.assertEqual(canteen_validators.validate_canteen_groupe_delete(canteen_groupe_without_satellites), {})
        self.assertEqual(canteen_validators.validate_canteen_groupe_delete(canteen_site), {})
        errors = canteen_validators.validate_canteen_groupe_delete(canteen_groupe_with_satellites)
        self.assertEqual(list(errors.keys()), [NON_FIELD_ERRORS])
        self.assertIn("1 satellite(s) rattaché(s)", str(errors[NON_FIELD_ERRORS]))


class CanteenModelDeleteTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe_1_without_satellites = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_groupe_2_with_active_satellites = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_21 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=cls.canteen_groupe_2_with_active_satellites,
        )
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)

    def test_canteen_soft_delete(self):
        self.assertEqual(Canteen.objects.count(), 4)
        self.assertEqual(Canteen.all_objects.count(), 4)

        # ok to delete satellite canteen
        self.canteen_satellite_21.delete()
        # ok to delete site canteen
        self.canteen_site.delete()

        self.assertEqual(Canteen.objects.count(), 4 - 2)
        self.assertEqual(Canteen.all_objects.count(), 4)

    def test_can_soft_delete_if_missing_data_using_skip_validations(self):
        self.canteen_site.daily_meal_count = None
        self.canteen_site.save(skip_validations=True)

        # without skip_validations
        self.assertRaises(ValidationError, self.canteen_site.delete)

        # with skip_validations
        self.canteen_site.delete(skip_validations=True)

    def test_can_soft_delete_groupe_without_satellites(self):
        self.assertEqual(Canteen.objects.count(), 4)
        self.assertEqual(Canteen.all_objects.count(), 4)
        self.assertEqual(self.canteen_groupe_1_without_satellites.satellites.count(), 0)

        # ok to delete groupe without satellites
        self.canteen_groupe_1_without_satellites.delete()

        self.assertEqual(Canteen.objects.count(), 4 - 1)
        self.assertEqual(Canteen.all_objects.count(), 4)

    def test_can_soft_delete_groupe_with_only_deleted_satellites(self):
        self.assertEqual(Canteen.objects.count(), 4)
        self.assertEqual(Canteen.all_objects.count(), 4)
        self.assertEqual(self.canteen_groupe_2_with_active_satellites.satellites.count(), 1)

        # first delete satellites
        self.canteen_satellite_21.delete()
        self.assertEqual(self.canteen_groupe_2_with_active_satellites.satellites.count(), 0)
        # ok to delete groupe with deleted satellites
        self.canteen_groupe_2_with_active_satellites.delete()

        self.assertEqual(Canteen.objects.count(), 4 - 2)
        self.assertEqual(Canteen.all_objects.count(), 4)

    def test_cannot_soft_delete_groupe_with_active_satellites(self):
        self.assertEqual(self.canteen_groupe_2_with_active_satellites.satellites.count(), 1)
        with self.assertRaises(ValidationError) as context:
            self.canteen_groupe_2_with_active_satellites.delete()
        self.assertEqual(
            context.exception.messages,
            ["Impossible de supprimer ce groupe car il a encore 1 satellite(s) rattaché(s)."],
        )
        # even with skip_validations
        self.assertRaises(ValidationError, self.canteen_groupe_2_with_active_satellites.delete, skip_validations=True)

    def test_canteen_hard_delete(self):
        self.assertEqual(Canteen.objects.count(), 4)
        self.assertEqual(Canteen.all_objects.count(), 4)

        self.canteen_site.hard_delete()

        self.assertEqual(Canteen.objects.count(), 3)
        self.assertEqual(Canteen.all_objects.count(), 3)


class CanteenDeleteQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen = CanteenFactory()

    def test_all_objects_queryset(self):
        """
        The delete method should "soft delete" a canteen and have it hidden by default
        from querysets, unless specifically asked for
        """
        self.assertEqual(Canteen.objects.count(), 1)

        self.canteen.delete()

        self.assertEqual(Canteen.objects.all().count(), 0)
        self.assertEqual(Canteen.all_objects.all().count(), 1)

    def test_is_deleted_property(self):
        self.assertFalse(self.canteen.is_deleted)

        self.canteen.delete()

        self.assertTrue(self.canteen.is_deleted)


class CanteenVisibleQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen = CanteenFactory(line_ministry=None)
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_armee = CanteenFactory(
            line_ministry=Canteen.Ministries.ARMEE,
            sector_list=[Sector.ADMINISTRATION_ARMEE],
            economic_model=Canteen.EconomicModel.PUBLIC,
        )

    def test_publicly_visible_queryset(self):
        self.assertEqual(Canteen.objects.count(), 3)
        qs = Canteen.objects.publicly_visible()
        self.assertEqual(qs.count(), 1)
        self.assertTrue(self.canteen in qs)
        self.assertFalse(self.canteen_groupe in qs)
        self.assertFalse(self.canteen_armee in qs)

    def test_publicly_hidden_queryset(self):
        self.assertEqual(Canteen.objects.count(), 3)
        qs = Canteen.objects.publicly_hidden()
        self.assertEqual(qs.count(), 2)
        self.assertFalse(self.canteen in qs)
        self.assertTrue(self.canteen_groupe in qs)
        self.assertTrue(self.canteen_armee in qs)

    def test_publication_status_display_to_public_property(self):
        self.assertEqual(Canteen.objects.count(), 3)
        self.assertEqual(self.canteen.publication_status_display_to_public, "published")
        self.assertEqual(self.canteen_groupe.publication_status_display_to_public, "draft")
        self.assertEqual(self.canteen_armee.publication_status_display_to_public, "draft")


class CanteenCreatedBeforeQuerySetTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        with freeze_time(date_before_campaign(2024)):
            CanteenFactory()
        with freeze_time(date_in_campaign(2024)):
            CanteenFactory()
        with freeze_time(date_in_campaign_correction(2024)):
            CanteenFactory()
        with freeze_time(date_after_campaign(2024)):
            CanteenFactory()

    def test_created_before_year_campaign_end_date(self):
        self.assertEqual(Canteen.objects.count(), 4)
        self.assertEqual(Canteen.objects.created_before_year_campaign_end_date(1990).count(), 0)
        self.assertEqual(Canteen.objects.created_before_year_campaign_end_date(2023).count(), 0)
        self.assertEqual(Canteen.objects.created_before_year_campaign_end_date(2024).count(), 2)
        self.assertEqual(Canteen.objects.created_before_year_campaign_end_date(2025).count(), 4)


class CanteenNotDeletedBeforeQuerySetTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        CanteenFactory()
        canteen_deleted_before_2024_campaign_end = CanteenFactory()
        canteen_deleted_during_2024_campaign = CanteenFactory()
        canteen_deleted_after_2024_campaign = CanteenFactory()
        with freeze_time(date_before_campaign(2024)):
            canteen_deleted_before_2024_campaign_end.delete()
        with freeze_time(date_in_campaign(2024)):
            canteen_deleted_during_2024_campaign.delete()
        with freeze_time(date_after_campaign(2024)):
            canteen_deleted_after_2024_campaign.delete()

    def test_not_deleted_before_year_campaign_end_date(self):
        self.assertEqual(Canteen.all_objects.count(), 4)
        self.assertEqual(Canteen.all_objects.not_deleted_before_year_campaign_end_date(2024).count(), 2)


class CanteenCentralAndSatelliteQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen_groupe_with_satellite = CanteenFactory(
            siren_unite_legale="756656218", production_type=Canteen.ProductionType.GROUPE, economic_model=None
        )
        cls.canteen_groupe_without_satellite = CanteenFactory(
            siren_unite_legale="356656218", production_type=Canteen.ProductionType.GROUPE, economic_model=None
        )
        cls.canteen_central_1 = CanteenFactory(
            siret="21340172201787",
            production_type=Canteen.ProductionType.CENTRAL,
            sector_list=[],
            skip_validations=True,
        )
        cls.canteen_central_2 = CanteenFactory(
            siret="21380185500015", production_type=Canteen.ProductionType.CENTRAL, skip_validations=True
        )
        cls.canteen_satellite_1 = CanteenFactory(
            siret="92341284500011",
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            central_producer_siret=cls.canteen_central_1.siret,
            groupe=cls.canteen_groupe_with_satellite,
        )
        cls.canteen_satellite_2 = CanteenFactory(
            siret="40419443300078",
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            central_producer_siret=cls.canteen_central_2.siret,
        )
        cls.canteen_satellite_3 = CanteenFactory(
            siret="83014132100034",
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            central_producer_siret=cls.canteen_central_2.siret,
        )
        cls.canteen_satellite_4 = CanteenFactory(
            siret="80631004084476",
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
        )
        cls.canteen_central_serving_1 = CanteenFactory(
            siret="11007001800012",
            production_type=Canteen.ProductionType.CENTRAL_SERVING,
            sector_list=[Sector.EDUCATION_PRIMAIRE],
            skip_validations=True,
        )
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)

    def test_is_groupe(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.is_groupe().count(), 2)
        self.assertTrue(self.canteen_groupe_with_satellite.is_groupe)

    def test_is_central(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.is_central().count(), 2)
        self.assertTrue(self.canteen_central_1.is_central)

    def test_is_serving(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.is_serving().count(), 6)
        self.assertTrue(self.canteen_satellite_1.is_serving)
        self.assertTrue(self.canteen_central_serving_1.is_serving)
        self.assertTrue(self.canteen_site.is_serving)

    def test_is_satellite(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.is_satellite().count(), 4)
        self.assertTrue(self.canteen_satellite_1.is_satellite)

    def test_satellites_property(self):
        self.assertEqual(self.canteen_groupe_with_satellite.satellites.count(), 1)
        self.assertEqual(self.canteen_central_1.satellites.count(), 1)
        self.assertEqual(self.canteen_central_2.satellites.count(), 2)
        self.assertEqual(self.canteen_satellite_1.satellites.count(), 0)

    def test_satellites_count_property(self):
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_count, 1)
        self.assertEqual(self.canteen_central_1.satellites_count, 1)
        self.assertEqual(self.canteen_central_2.satellites_count, 2)
        self.assertEqual(self.canteen_satellite_1.satellites_count, 0)

    def test_satellites_missing_data_count_property(self):
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_missing_data_count, 0)
        self.assertEqual(self.canteen_groupe_without_satellite.satellites_missing_data_count, 0)
        # add to groupe a satellite with missing data
        self.canteen_satellite_3.groupe = self.canteen_groupe_with_satellite
        self.canteen_satellite_3.siret = None  # missing data
        self.canteen_satellite_3.save(skip_validations=True)
        self.canteen_groupe_with_satellite.refresh_from_db()
        # check again
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_missing_data_count, 1)

    def test_satellites_missing_data_count_property_not_clean(self):
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_missing_data_count, 0)
        # add to groupe a satellite filled, but not clean (daily_meal_count too low)
        canteen_satellite_not_clean = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=self.canteen_groupe_with_satellite,
            daily_meal_count=1,
            skip_validations=True,
        )
        self.assertTrue(canteen_satellite_not_clean.is_filled)
        self.assertFalse(canteen_satellite_not_clean.is_clean)
        # check again
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_missing_data_count, 1)

    @freeze_time(date_in_campaign(2025))  # the year is hardcoded in the query
    def test_satellites_already_teledeclared_count_property(self):
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_already_teledeclared_count, 0)
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_count, 1)
        # create a diagnostic for the autonomous satellite and teledeclare it
        self.canteen_satellite_4.managers.add(self.user)
        diagnostic_satellite_4 = DiagnosticFactory(canteen=self.canteen_satellite_4, year=2025)
        diagnostic_satellite_4.teledeclare(applicant=self.user)
        self.assertEqual(diagnostic_satellite_4.is_teledeclared, True)
        # link satellite to groupe
        self.canteen_satellite_4.groupe = self.canteen_groupe_with_satellite
        self.canteen_satellite_4.save(skip_validations=True)
        self.canteen_groupe_with_satellite.refresh_from_db()
        # check again
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_count, 2)
        self.assertEqual(self.canteen_groupe_with_satellite.satellites_already_teledeclared_count, 1)

    def test_get_satellites_old(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.get_satellites_old(self.canteen_central_1.siret).count(), 1)
        self.assertEqual(Canteen.objects.get_satellites_old(self.canteen_central_2.siret).count(), 2)

    def test_annotate_with_satellites_in_db_count(self):
        self.assertEqual(
            Canteen.objects.annotate_with_satellites_in_db_count()
            .get(id=self.canteen_groupe_with_satellite.id)
            .satellites_in_db_count,
            1,
        )
        self.assertEqual(
            Canteen.objects.annotate_with_satellites_in_db_count()
            .get(id=self.canteen_groupe_without_satellite.id)
            .satellites_in_db_count,
            0,
        )

    def test_central_kitchen(self):
        self.assertEqual(self.canteen_groupe_with_satellite.central_kitchen, None)
        self.assertEqual(self.canteen_satellite_1.central_kitchen, self.canteen_groupe_with_satellite)
        self.assertEqual(self.canteen_site.central_kitchen, None)


class CanteenUserManagerQuerySetTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.manager = UserFactory()
        cls.canteen_with_manager = CanteenFactory(managers=[cls.manager])
        cls.canteen_without_manager = CanteenFactory(managers=[])

    def test_annotate_with_is_managed_by_user(self):
        self.assertEqual(Canteen.objects.count(), 2)
        qs = Canteen.objects.annotate_with_is_managed_by_user(self.manager)
        self.assertTrue(qs.get(id=self.canteen_with_manager.id).is_managed_by_user)
        self.assertFalse(qs.get(id=self.canteen_without_manager.id).is_managed_by_user)
        qs = Canteen.objects.annotate_with_is_managed_by_user(UserFactory())
        self.assertFalse(qs.get(id=self.canteen_with_manager.id).is_managed_by_user)
        self.assertFalse(qs.get(id=self.canteen_without_manager.id).is_managed_by_user)
        qs = Canteen.objects.annotate_with_is_managed_by_user(None)
        self.assertFalse(qs.get(id=self.canteen_with_manager.id).is_managed_by_user)
        self.assertFalse(qs.get(id=self.canteen_without_manager.id).is_managed_by_user)


class CanteenPurchaseQuerySetTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        canteen_with_purchases = CanteenFactory()
        CanteenFactory()
        PurchaseFactory(canteen=canteen_with_purchases, date="2024-01-01")
        PurchaseFactory(canteen=canteen_with_purchases, date="2023-01-01")

    def test_annotate_with_purchases_for_year(self):
        self.assertEqual(Canteen.objects.count(), 2)
        self.assertEqual(
            Canteen.objects.annotate_with_purchases_for_year(2024).filter(has_purchases_for_year=True).count(), 1
        )
        self.assertEqual(
            Canteen.objects.annotate_with_purchases_for_year(2023).filter(has_purchases_for_year=True).count(), 1
        )
        self.assertEqual(
            Canteen.objects.annotate_with_purchases_for_year(2022).filter(has_purchases_for_year=True).count(), 0
        )


class CanteenDiagnosticTeledeclarationQuerySetTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        user = UserFactory()
        CanteenFactory()
        canteen_with_diagnostic_teledeclared = CanteenFactory(managers=[user])
        canteen_with_diagnostic_cancelled = CanteenFactory(managers=[user])
        cls.diagnostic_filled_teledeclared = DiagnosticFactory(
            canteen=canteen_with_diagnostic_teledeclared,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2024,
            valeur_totale=1000,
        )
        cls.diagnostic_filled_cancelled = DiagnosticFactory(
            canteen=canteen_with_diagnostic_cancelled,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2024,
            valeur_totale=1000,
        )
        cls.diagnostic_not_filled = DiagnosticFactory(
            canteen=canteen_with_diagnostic_teledeclared,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2023,
            valeur_totale=None,
        )  # missing data
        with freeze_time(date_in_campaign(2024)):
            cls.diagnostic_filled_teledeclared.teledeclare(applicant=user)
            cls.diagnostic_filled_cancelled.teledeclare(applicant=user)
            cls.diagnostic_filled_cancelled.cancel()

    def test_annotate_with_diagnostic_for_year(self):
        self.assertEqual(Canteen.objects.count(), 3)
        # diagnostic_for_year
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2024).filter(diagnostic_for_year__isnull=False).count(),
            2,
        )
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2023).filter(diagnostic_for_year__isnull=False).count(),
            1,
        )
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2022).filter(diagnostic_for_year__isnull=False).count(),
            0,
        )
        # has_diagnostic_filled_for_year
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2024)
            .filter(has_diagnostic_filled_for_year=True)
            .count(),
            2,
        )
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2023)
            .filter(has_diagnostic_filled_for_year=True)
            .count(),
            0,  # missing data
        )
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2022)
            .filter(has_diagnostic_filled_for_year=True)
            .count(),
            0,
        )
        # TODO: diagnostic_for_year_cc_mode
        # has_diagnostic_teledeclared_for_year
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2024)
            .filter(has_diagnostic_teledeclared_for_year=True)
            .count(),
            1,
        )
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2023)
            .filter(has_diagnostic_teledeclared_for_year=True)
            .count(),
            0,
        )
        self.assertEqual(
            Canteen.objects.annotate_with_diagnostic_for_year(2022)
            .filter(has_diagnostic_teledeclared_for_year=True)
            .count(),
            0,
        )


class CanteenSiretOrSirenUniteLegaleQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_siret_1 = CanteenFactory(siret="21590350100017", siren_unite_legale="")  # OK
        cls.canteen_siret_2 = CanteenFactory(siret="21010034300016", siren_unite_legale=None)  # OK
        cls.canteen_siren_1 = CanteenFactory(siret="", siren_unite_legale="756656218")  # OK
        cls.canteen_siren_2 = CanteenFactory(siret=None, siren_unite_legale="756656218")  # OK
        cls.canteen_none_1 = CanteenFactory(siret="", skip_validations=True)  # missing data
        cls.canteen_none_2 = CanteenFactory(siret=None, siren_unite_legale="", skip_validations=True)  # missing

    def has_siret_or_siren_unite_legale_queryset(self):
        self.assertEqual(Canteen.objects.count(), 7)
        self.assertEqual(Canteen.objects.has_siret_or_siren_unite_legale().count(), 4)

    def test_siret_or_siren_unite_legale_property(self):
        self.assertEqual(self.canteen_siret_1.siret_or_siren_unite_legale, "21590350100017")
        self.assertEqual(self.canteen_siret_2.siret_or_siren_unite_legale, "21010034300016")
        for canteen in [self.canteen_siren_1, self.canteen_siren_2]:
            self.assertEqual(canteen.siret_or_siren_unite_legale, "756656218")
        for canteen in [self.canteen_none_1, self.canteen_none_2]:
            self.assertEqual(canteen.siret_or_siren_unite_legale, "")


class CanteenLineMinistryAndSectorAndSPEQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(
            siren_unite_legale="213401722",
            production_type=Canteen.ProductionType.GROUPE,
        )
        cls.canteen_satellite_spe = CanteenFactory(
            siret="92341284500011",
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            economic_model=Canteen.EconomicModel.PUBLIC,
            central_producer_siret=cls.canteen_groupe.siret,
            sector_list=[Sector.ADMINISTRATION_ETABLISSEMENT_PUBLIC],
            line_ministry=Canteen.Ministries.CULTURE,
        )
        cls.canteen_private = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE,
            economic_model=Canteen.EconomicModel.PRIVATE,
            sector_list=[Sector.ADMINISTRATION_ETABLISSEMENT_PUBLIC],
            line_ministry=None,
        )

    def test_is_public_queryset(self):
        self.assertEqual(Canteen.objects.count(), 3)
        self.assertEqual(Canteen.objects.is_public().count(), 1)
        self.assertFalse(self.canteen_private in Canteen.objects.is_public())
        self.assertFalse(self.canteen_groupe in Canteen.objects.is_public())

    def test_is_public_property(self):
        self.assertEqual(Canteen.objects.count(), 3)
        self.assertFalse(self.canteen_groupe.is_public)
        self.assertTrue(self.canteen_satellite_spe.is_public)
        self.assertFalse(self.canteen_private.is_public)

    def test_annotate_with_requires_line_ministry_queryset(self):
        self.assertEqual(Canteen.objects.count(), 3)
        self.assertFalse(
            Canteen.objects.annotate_with_requires_line_ministry()
            .get(id=self.canteen_groupe.id)
            .requires_line_ministry
        )
        self.assertTrue(
            Canteen.objects.annotate_with_requires_line_ministry()
            .get(id=self.canteen_satellite_spe.id)
            .requires_line_ministry
        )
        self.assertFalse(
            Canteen.objects.annotate_with_requires_line_ministry()
            .get(id=self.canteen_private.id)
            .requires_line_ministry
        )
        # change economic_model to public
        self.canteen_private.economic_model = Canteen.EconomicModel.PUBLIC
        self.canteen_private.save(skip_validations=True)
        self.assertTrue(
            Canteen.objects.annotate_with_requires_line_ministry()
            .get(id=self.canteen_private.id)
            .requires_line_ministry
        )

    def test_annotate_with_sector_list_count_queryset(self):
        self.assertEqual(Canteen.objects.count(), 3)
        self.assertEqual(
            Canteen.objects.annotate_with_sector_list_count().get(id=self.canteen_groupe.id).sector_list_count,
            0,
        )

    def test_annotate_with_sector_category_list_queryset(self):
        self.assertEqual(Canteen.objects.count(), 3)
        self.assertEqual(
            Canteen.objects.annotate_with_sector_category_list().get(id=self.canteen_groupe.id).sector_category_list,
            [],
        )
        self.assertEqual(
            Canteen.objects.annotate_with_sector_category_list()
            .get(id=self.canteen_satellite_spe.id)
            .sector_category_list,
            [SectorCategory.ADMINISTRATION.value],
        )

    def test_sector_lib_list(self):
        pass  # see data/tests/test_sector.py

    def test_category_lib_list_from_sector_list_property(self):
        pass  # see data/tests/test_sector.py

    def test_is_spe_property(self):
        self.assertEqual(Canteen.objects.count(), 3)
        self.assertFalse(self.canteen_groupe.is_spe)
        self.assertTrue(self.canteen_satellite_spe.is_spe)
        self.assertFalse(self.canteen_private.is_spe)


class CanteenIsFilledQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe_with_satellite = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_in_groupe = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=cls.canteen_groupe_with_satellite,
            central_producer_siret="21340172201787",
        )
        cls.canteen_groupe_without_satellite = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_on_site = CanteenFactory(
            siret=None,
            siren_unite_legale="967669103",  # complete
            production_type=Canteen.ProductionType.ON_SITE,
        )
        cls.canteen_on_site_missing_data_1 = CanteenFactory(
            siret="21380185500015",
            production_type=Canteen.ProductionType.ON_SITE,
            daily_meal_count=0,  # missing data
            skip_validations=True,
        )
        cls.canteen_on_site_missing_data_2 = CanteenFactory(
            siret="21670482500019",
            production_type=Canteen.ProductionType.ON_SITE,
            sector_list=[],  # missing data
            skip_validations=True,
        )
        cls.canteen_on_site_missing_data_3 = CanteenFactory(
            siret="21640122400011",
            production_type=Canteen.ProductionType.ON_SITE,
            economic_model=Canteen.EconomicModel.PUBLIC,
            sector_list=[Sector.ADMINISTRATION_PRISON],
            line_ministry=None,  # missing data
            skip_validations=True,
        )
        cls.canteen_satellite_not_in_groupe_1 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, central_producer_siret="21340172201787"
        )
        cls.canteen_satellite_not_in_groupe_2 = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL)
        cls.canteen_satellite_missing_data = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            economic_model=None,  # missing data
            skip_validations=True,
        )
        cls.canteen_filled_list = [
            cls.canteen_groupe_with_satellite,
            cls.canteen_groupe_without_satellite,
            cls.canteen_satellite_in_groupe,
            cls.canteen_on_site,
            cls.canteen_satellite_not_in_groupe_1,
            cls.canteen_satellite_not_in_groupe_2,
        ]
        cls.canteen_missing_data_list = [
            cls.canteen_on_site_missing_data_1,
            cls.canteen_on_site_missing_data_2,
            cls.canteen_on_site_missing_data_3,
            cls.canteen_satellite_missing_data,
        ]

    def test_is_filled_queryset(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.is_filled().count(), len(self.canteen_filled_list))

    def test_is_filled_field_true(self):
        for index, canteen in enumerate(self.canteen_filled_list):
            with self.subTest(index=index, canteen=canteen):
                self.assertTrue(canteen.is_filled)

    def test_is_filled_property_true(self):
        for index, canteen in enumerate(self.canteen_filled_list):
            with self.subTest(index=index, canteen=canteen):
                self.assertTrue(canteen._is_filled())

    def test_has_missing_data_queryset(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.has_missing_data().count(), len(self.canteen_missing_data_list))

    def test_is_filled_field_false(self):
        self.assertEqual(Canteen.objects.count(), 10)
        self.assertEqual(Canteen.objects.filter(is_filled=False).count(), len(self.canteen_missing_data_list))

    def test_is_filled_property_false(self):
        for index, canteen in enumerate(self.canteen_missing_data_list):
            with self.subTest(index=index, canteen=canteen):
                self.assertFalse(canteen._is_filled())


class CanteenIsPetiteStructureQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_petite_structure_list = [
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=sector_list,
                daily_meal_count=daily_meal_count,
            )
            for sector_list, daily_meal_count in [
                ([Sector.EDUCATION_PRIMAIRE], 30),
                ([Sector.SOCIAL_CRECHE], 3),
                ([Sector.SANTE_HOPITAL], 70),
            ]
        ]
        cls.canteen_not_petite_structure_list = [
            # threshold exceeded
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=[Sector.EDUCATION_PRIMAIRE],
                daily_meal_count=31,
            ),
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=[Sector.SANTE_HOPITAL],
                daily_meal_count=71,
            ),
            # several sectors (even if eligible)
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=[Sector.SOCIAL_EHPAD, Sector.LOISIR_CENTRE_VACANCES],
                daily_meal_count=20,
            ),
            # sector not eligible
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=[Sector.EDUCATION_SECONDAIRE_COLLEGE],
                daily_meal_count=10,
            ),
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=[Sector.EDUCATION_PRIMAIRE, Sector.EDUCATION_SECONDAIRE_COLLEGE],
                daily_meal_count=10,
            ),
            # management_type not eligible
            CanteenFactory(
                management_type=Canteen.ManagementType.CONCEDED,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=[Sector.EDUCATION_PRIMAIRE],
                daily_meal_count=10,
            ),
            # production_type not eligible
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
                sector_list=[Sector.EDUCATION_PRIMAIRE],
                daily_meal_count=10,
            ),
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.GROUPE,
                daily_meal_count=10,
            ),
            # missing data
            CanteenFactory(
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.ON_SITE,
                sector_list=[Sector.EDUCATION_PRIMAIRE],
                daily_meal_count=None,
                skip_validations=True,
            ),
        ]

    def test_is_petite_structure_queryset(self):
        self.assertEqual(
            Canteen.objects.count(),
            len(self.canteen_petite_structure_list) + len(self.canteen_not_petite_structure_list),
        )
        self.assertEqual(Canteen.objects.is_petite_structure().count(), len(self.canteen_petite_structure_list))

    def test_is_petite_structure_field_and_property_true(self):
        for index, canteen in enumerate(self.canteen_petite_structure_list):
            with self.subTest(index=index, canteen=canteen):
                self.assertTrue(canteen.is_petite_structure)
                self.assertTrue(canteen._is_petite_structure())

    def test_is_petite_structure_field_and_property_false(self):
        for index, canteen in enumerate(self.canteen_not_petite_structure_list):
            with self.subTest(index=index, canteen=canteen):
                self.assertFalse(canteen.is_petite_structure)
                self.assertFalse(canteen._is_petite_structure())

    def test_is_petite_structure_updated_on_save(self):
        canteen = self.canteen_petite_structure_list[0]
        canteen.daily_meal_count = 100
        canteen.save()
        canteen.refresh_from_db()
        self.assertFalse(canteen.is_petite_structure)


class CanteenIsCleanMethodAndFieldTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_on_site_not_valid = CanteenFactory(
            siret=None,
            production_type=Canteen.ProductionType.ON_SITE,
            skip_validations=True,
        )
        cls.canteen_on_site_valid = CanteenFactory(
            siret=None,
            siren_unite_legale="967669103",
            production_type=Canteen.ProductionType.ON_SITE,
        )

    def test_is_clean_without_raise_errors(self):
        is_clean, errors = self.canteen_on_site_not_valid._is_clean(raise_errors=False)
        self.assertFalse(is_clean)
        self.assertNotEqual(errors, {})

        is_clean, errors = self.canteen_on_site_valid._is_clean(raise_errors=False)
        self.assertTrue(is_clean)
        self.assertEqual(errors, {})

    def test_is_clean_with_raise_errors(self):
        with self.assertRaises(ValidationError):
            self.canteen_on_site_not_valid._is_clean(raise_errors=True)

        is_clean, errors = self.canteen_on_site_valid._is_clean(raise_errors=True)
        self.assertTrue(is_clean)
        self.assertEqual(errors, {})

    def test_is_clean_field(self):
        self.canteen_on_site_not_valid.refresh_from_db()
        self.assertFalse(self.canteen_on_site_not_valid.is_clean)
        self.canteen_on_site_valid.refresh_from_db()
        self.assertTrue(self.canteen_on_site_valid.is_clean)

    def test_is_clean_field_set_on_save(self):
        canteen = CanteenFactory(siret="21380185500015", production_type=Canteen.ProductionType.ON_SITE)
        canteen.refresh_from_db()
        self.assertTrue(canteen.is_clean)
        # becomes not valid (only possible with skip_validations)
        canteen.daily_meal_count = 0
        canteen.save(skip_validations=True)
        canteen.refresh_from_db()
        self.assertFalse(canteen.is_clean)
        self.assertFalse(canteen._is_clean()[0])
        # becomes valid again
        canteen.daily_meal_count = 12
        canteen.save()
        canteen.refresh_from_db()
        self.assertTrue(canteen.is_clean)


class CanteenAggregateQuerySetTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_central = CanteenFactory(
            siret="21590350100017",
            management_type=Canteen.ManagementType.DIRECT,
            production_type=Canteen.ProductionType.CENTRAL,
            economic_model=Canteen.EconomicModel.PUBLIC,
            sector_list=[],
            skip_validations=True,
        )
        cls.canteen_central_serving = CanteenFactory(
            siret="21010034300016",
            management_type=Canteen.ManagementType.DIRECT,
            production_type=Canteen.ProductionType.CENTRAL_SERVING,
            economic_model=Canteen.EconomicModel.PUBLIC,
            daily_meal_count=12,
            sector_list=[Sector.EDUCATION_SECONDAIRE_LYCEE, Sector.ENTERPRISE_ENTREPRISE],
            skip_validations=True,
        )
        cls.canteen_on_site = CanteenFactory(
            siret=None,
            siren_unite_legale="967669103",
            management_type=Canteen.ManagementType.DIRECT,
            production_type=Canteen.ProductionType.ON_SITE,
            economic_model=Canteen.EconomicModel.PRIVATE,
            daily_meal_count=12,
            sector_list=[Sector.EDUCATION_SECONDAIRE_LYCEE, Sector.AUTRES_AUTRE],
        )
        cls.canteen_satellite = CanteenFactory(
            siret="96766910375238",
            management_type=Canteen.ManagementType.CONCEDED,
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            economic_model=Canteen.EconomicModel.PUBLIC,
            daily_meal_count=12,
            central_producer_siret=cls.canteen_central.siret,
            sector_list=[Sector.ADMINISTRATION_PRISON],
            line_ministry=Canteen.Ministries.ARMEE,
        )

    def test_group_and_count_by_field(self):
        self.assertEqual(Canteen.objects.count(), 4)
        # group by production_type
        result = Canteen.objects.group_and_count_by_field("management_type")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["management_type"], Canteen.ManagementType.DIRECT)
        self.assertEqual(result[0]["count"], 3)
        self.assertEqual(result[1]["management_type"], Canteen.ManagementType.CONCEDED)
        self.assertEqual(result[1]["count"], 1)
        # group by production_type
        result = Canteen.objects.group_and_count_by_field("production_type")
        self.assertEqual(len(result), 4)
        self.assertEqual(result[0]["production_type"], Canteen.ProductionType.CENTRAL)
        self.assertEqual(result[0]["count"], 1)
        # group by economic_model
        result = Canteen.objects.group_and_count_by_field("economic_model")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["economic_model"], Canteen.EconomicModel.PUBLIC)
        self.assertEqual(result[0]["count"], 3)
        self.assertEqual(result[1]["economic_model"], Canteen.EconomicModel.PRIVATE)
        self.assertEqual(result[1]["count"], 1)
        # group by sector_category
        result = Canteen.objects.group_and_count_by_field("sector_category")
        self.assertEqual(len(result), 4)
        self.assertEqual(result[0]["sector_category"], SectorCategory.EDUCATION)
        self.assertEqual(result[0]["count"], 2)


class CanteenModelPropertiesTest(TestCase):
    def test_canteen_has_missing_geo_data_property(self):
        # canteen with missing geo data
        canteen_without_geo = CanteenFactory(siret="21340172201787", city_insee_code=None, postal_code=None, city=None)
        canteen_without_lib = CanteenFactory(
            siret="92341284500011",
            city_insee_code="59512",
            postal_code="59100",
            city="Roubaix",
            department="59",
            region="32",
            epci="200075174",
            pat_list=["1415"],
        )
        canteen_siren_without_lib = CanteenFactory(
            siret=None,
            siren_unite_legale="923412845",
            city_insee_code="59512",
            postal_code="59100",
            city="Roubaix",
            department="59",
            region="32",
            epci="200075174",
            pat_list=["1415"],
        )

        for canteen in [
            canteen_without_geo,
            canteen_without_lib,
            canteen_siren_without_lib,
        ]:
            with self.subTest(canteen=canteen):
                self.assertTrue(canteen.has_missing_geo_data)

        # canteen with complete geo data
        canteen_without_pat = CanteenFactory(
            siret="21380185500015",
            city_insee_code="38185",
            postal_code="38000",
            city="Grenoble",
            department="38",
            department_lib="Isère",
            region="84",
            region_lib="Auvergne-Rhône-Alpes",
            epci="200040715",
            epci_lib="Grenoble-Alpes-Métropole",
        )
        canteen_siren_without_pat = CanteenFactory(
            siret=None,
            siren_unite_legale="213801855",
            city_insee_code="38185",
            postal_code="38000",
            city="Grenoble",
            department="38",
            department_lib="Isère",
            region="84",
            region_lib="Auvergne-Rhône-Alpes",
            epci="200040715",
            epci_lib="Grenoble-Alpes-Métropole",
        )
        canteen_siret_with_geo = CanteenFactory(
            siret="21670482500019",
            city_insee_code="67482",
            postal_code="67000",
            city="Strasbourg",
            department="67",
            department_lib="Bas-Rhin",
            region="44",
            region_lib="Grand Est",
            epci="246700488",
            epci_lib="Eurométropole de Strasbourg",
            pat_list=["1403"],
            pat_lib_list=["PAT de la Ville et Eurométropole de Strasbourg"],
        )
        canteen_siren_with_geo = CanteenFactory(
            siret=None,
            siren_unite_legale="216704825",
            city_insee_code="67482",
            postal_code="67000",
            city="Strasbourg",
            department="67",
            department_lib="Bas-Rhin",
            region="44",
            region_lib="Grand Est",
            epci="246700488",
            epci_lib="Eurométropole de Strasbourg",
            pat_list=["1403"],
            pat_lib_list=["PAT de la Ville et Eurométropole de Strasbourg"],
        )

        for canteen in [
            canteen_without_pat,
            canteen_siren_without_pat,
            canteen_siret_with_geo,
            canteen_siren_with_geo,
        ]:
            with self.subTest(canteen=canteen):
                self.assertFalse(canteen.has_missing_geo_data)

    def test_canteen_get_declaration_donnees_year_display(self):
        canteen_with_diagnostic_cancelled = CanteenFactory(declaration_donnees_2024=False)
        canteen_with_diagnostic_submitted = CanteenFactory(
            siret="21590350100017",
            production_type=Canteen.ProductionType.CENTRAL,
            declaration_donnees_2024=True,
            skip_validations=True,
        )
        canteen_satellite_with_central_diagnostic_submitted = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            central_producer_siret=canteen_with_diagnostic_submitted.siret,
            declaration_donnees_2024=True,
        )
        diagnostic_filled = DiagnosticFactory(
            canteen=canteen_with_diagnostic_cancelled,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2024,
            valeur_totale=1000,
        )  # filled
        with freeze_time(date_in_campaign(2024)):
            td_to_cancel = Teledeclaration.create_from_diagnostic(diagnostic_filled, applicant=UserFactory())
            td_to_cancel.cancel()
        diagnostic_filled_and_submitted = DiagnosticFactory(
            canteen=canteen_with_diagnostic_submitted,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2024,
            valeur_totale=1000,
        )  # filled & submitted
        with freeze_time(date_in_campaign(2024)):
            Teledeclaration.create_from_diagnostic(diagnostic_filled_and_submitted, applicant=UserFactory())

        self.assertEqual(canteen_with_diagnostic_cancelled.get_declaration_donnees_year_display(2023), "")
        self.assertEqual(canteen_with_diagnostic_cancelled.get_declaration_donnees_year_display(2024), "")
        self.assertEqual(canteen_with_diagnostic_submitted.get_declaration_donnees_year_display(2023), "")
        self.assertEqual(
            canteen_with_diagnostic_submitted.get_declaration_donnees_year_display(2024), "📩 Télédéclarée"
        )
        self.assertEqual(
            canteen_satellite_with_central_diagnostic_submitted.get_declaration_donnees_year_display(2023), ""
        )
        self.assertEqual(
            canteen_satellite_with_central_diagnostic_submitted.get_declaration_donnees_year_display(2024),
            "📩 Télédéclarée (par CC)",
        )

    @freeze_time(date_in_campaign(2023))
    def test_appro_in_past_ordered_year_desc(self):
        canteen = CanteenFactory()
        DiagnosticFactory(canteen=canteen, year=2024)
        DiagnosticFactory(canteen=canteen, year=2022)
        DiagnosticFactory(canteen=canteen, year=2023)
        canteen.refresh_from_db()

        self.assertEqual(canteen.appro_diagnostics.count(), 2)
        self.assertEqual(canteen.appro_diagnostics.first().year, 2023)
        self.assertEqual(canteen.latest_published_year, 2023)
