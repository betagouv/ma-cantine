from decimal import Decimal

from django.core.management import call_command
from django.db.models.signals import post_save
from django.test import TestCase
from freezegun import freeze_time

from api.tests.utils import assert_almost_equal
from common.tests.utils import date_in_campaign
from data.factories import CanteenFactory, DiagnosticFactory, UserFactory
from data.models import Diagnostic
from data.models.canteen import Canteen, fill_geo_fields_from_siret


class Teledeclaration1Td1Site2026Test(TestCase):
    """
    Since 2026, the appro values are divided using the nombre_repas_an of each satellite,
    declared by the groupe in its diagnostic (satellites_nombre_repas_an_list)
    """

    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[cls.user])
        # the yearly_meal_count of the satellites differ from their nombre_repas_an: they must not be used
        cls.satellite_1 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.groupe, yearly_meal_count=450
        )
        cls.satellite_2 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.groupe, yearly_meal_count=550
        )

    def setUp(self):
        post_save.disconnect(fill_geo_fields_from_siret, sender=Canteen)
        return super().setUp()

    def tearDown(self):
        post_save.connect(fill_geo_fields_from_siret, sender=Canteen)
        return super().tearDown()

    def _teledeclare_groupe_diagnostic(self, extra_satellites_nombre_repas_an_list=None, **kwargs):
        with freeze_time(date_in_campaign(2026)):
            groupe_diagnostic = DiagnosticFactory(
                canteen=self.groupe,
                year=2026,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
                satellites_nombre_repas_an_list=[
                    {"id": self.satellite_1.id, "nombre_repas_an": 2000},
                    {"id": self.satellite_2.id, "nombre_repas_an": 3000},
                    *(extra_satellites_nombre_repas_an_list or []),
                ],
                **kwargs,
            )
            groupe_diagnostic.teledeclare(applicant=self.user, skip_validations=True)
        return groupe_diagnostic

    def _get_generated_diagnostic(self, canteen):
        return (
            Diagnostic.all_objects.in_year(2026)
            .teledeclared()
            .get(canteen=canteen, generated_from_groupe_diagnostic=True)
        )

    def test_diagnostics_generated_for_satellites(self):
        self._teledeclare_groupe_diagnostic(valeur_totale=10000)

        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)

        self.assertEqual(Diagnostic.all_objects.in_year(2026).teledeclared().count(), 3)
        self.assertEqual(
            Diagnostic.all_objects.in_year(2026).teledeclared().filter(generated_from_groupe_diagnostic=True).count(),
            2,
        )

    def test_appro_fields_divided_by_satellite_nombre_repas_an(self):
        appro_fields = {field: 10000.50 for field in Diagnostic.SIMPLE_APPRO_FIELDS}
        groupe_diagnostic = self._teledeclare_groupe_diagnostic(**appro_fields)

        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)

        for satellite, satellite_nombre_repas_an in [(self.satellite_1, 2000), (self.satellite_2, 3000)]:
            satellite_diagnostic = self._get_generated_diagnostic(satellite)
            for field in Diagnostic.APPRO_1TD1SITE_FIELDS:
                with self.subTest(satellite=satellite.id, field=field):
                    groupe_value = getattr(groupe_diagnostic, field)
                    if groupe_value is None:
                        self.assertIsNone(getattr(satellite_diagnostic, field))
                    else:
                        assert_almost_equal(
                            self,
                            getattr(satellite_diagnostic, field),
                            groupe_value / (5000 / satellite_nombre_repas_an),
                        )

    def test_satellite_nombre_repas_an_set_and_groupe_fields_emptied(self):
        groupe_diagnostic = self._teledeclare_groupe_diagnostic(valeur_totale=10000)
        self.assertEqual(groupe_diagnostic.satellites_nombre_repas_an_sum, 5000)

        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)

        for satellite, satellite_nombre_repas_an in [(self.satellite_1, 2000), (self.satellite_2, 3000)]:
            with self.subTest(satellite=satellite.id):
                satellite_diagnostic = self._get_generated_diagnostic(satellite)
                self.assertEqual(satellite_diagnostic.nombre_repas_an, satellite_nombre_repas_an)
                self.assertEqual(satellite_diagnostic.satellites_nombre_repas_an_list, [])
                self.assertIsNone(satellite_diagnostic.satellites_nombre_repas_an_sum)

    def test_cout_repas_computed_per_satellite(self):
        """
        The groupe's nombre_repas_an is empty: its cout_repas uses the satellites' sum (5000)
        Each satellite gets a share of the appro values proportional to its nombre_repas_an: same cout_repas
        """
        groupe_diagnostic = self._teledeclare_groupe_diagnostic(valeur_totale=20000)
        self.assertIsNone(groupe_diagnostic.nombre_repas_an)
        self.assertEqual(groupe_diagnostic.cout_repas, Decimal("4"))

        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)

        satellite_1_diagnostic = self._get_generated_diagnostic(self.satellite_1)
        satellite_2_diagnostic = self._get_generated_diagnostic(self.satellite_2)
        self.assertEqual(satellite_1_diagnostic.valeur_totale, Decimal("8000"))
        self.assertEqual(satellite_2_diagnostic.valeur_totale, Decimal("12000"))
        self.assertEqual(satellite_1_diagnostic.cout_repas, Decimal("4"))
        self.assertEqual(satellite_2_diagnostic.cout_repas, Decimal("4"))

    def test_satellite_without_nombre_repas_an(self):
        """
        Edge case (not possible after a teledeclaration with validations): no nombre_repas_an for a satellite
        An appro value of 0 is set on purpose: 0 / 0 raises decimal.InvalidOperation (not a ZeroDivisionError)
        """
        satellite_3 = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=self.groupe)
        self._teledeclare_groupe_diagnostic(
            extra_satellites_nombre_repas_an_list=[{"id": satellite_3.id, "nombre_repas_an": None}],
            valeur_totale=10000,
            valeur_bio=0,
        )

        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)

        satellite_3_diagnostic = self._get_generated_diagnostic(satellite_3)
        self.assertIsNone(satellite_3_diagnostic.nombre_repas_an)
        self.assertIsNone(satellite_3_diagnostic.valeur_totale)

    def test_valid_td_site_by_year_uses_generated_diagnostics(self):
        """
        The stats (Observatoire) use the diagnostics generated for the satellites, instead of the groupe's one
        """
        groupe_diagnostic = self._teledeclare_groupe_diagnostic(valeur_totale=10000, valeur_bio=2000)

        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)

        diagnostics = Diagnostic.all_objects.valid_td_site_by_year(2026)
        self.assertEqual(diagnostics.count(), 2)
        self.assertNotIn(groupe_diagnostic, diagnostics)
        self.assertIn(self._get_generated_diagnostic(self.satellite_1), diagnostics)
        self.assertIn(self._get_generated_diagnostic(self.satellite_2), diagnostics)
