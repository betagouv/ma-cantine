from freezegun import freeze_time

from django.test import TestCase
from common.tests.utils import date_after_campaign, date_in_campaign, date_in_campaign_correction
from data.models import Canteen, Diagnostic, Sector
from data.factories import CanteenFactory, DiagnosticFactory, PurchaseFactory


class CanteenActionTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe_1_with_satellites = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_groupe_2_without_satellites = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_11 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=cls.canteen_groupe_1_with_satellites,
        )
        cls.canteen_satellite_12 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=cls.canteen_groupe_1_with_satellites,
        )
        cls.canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
        )
        cls.canteen_site = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE,
        )

    @freeze_time(date_in_campaign(2024))
    def test_canteen_missing_data_actions(self):
        # has diagnostic, but missing data (daily_meal_count)
        DiagnosticFactory(canteen=self.canteen_site, year=2024, valeur_totale=100)
        self.canteen_site.daily_meal_count = None
        self.canteen_site.save(skip_validations=True)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_site.id).action,
            Canteen.Actions.FILL_CANTEEN_DATA,
        )

        # has diagnostic, but still missing data (line_ministry)
        self.canteen_site.daily_meal_count = 12
        self.canteen_site.economic_model = Canteen.EconomicModel.PUBLIC
        self.canteen_site.sector_list = [Sector.ADMINISTRATION_ARMEE]
        self.canteen_site.line_ministry = None
        self.canteen_site.save(skip_validations=True)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_site.id).action,
            Canteen.Actions.FILL_CANTEEN_DATA,
        )

        # has diagnostic, but still missing data (sector)
        self.canteen_site.economic_model = Canteen.EconomicModel.PRIVATE
        self.canteen_site.sector_list = []
        self.canteen_site.save(skip_validations=True)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_site.id).action,
            Canteen.Actions.FILL_CANTEEN_DATA,
        )

        # has diagnostic, but still missing data (too many sectors)
        self.canteen_site.sector_list = [
            Sector.SANTE_HOPITAL,
            Sector.EDUCATION_PRIMAIRE,
            Sector.ENTERPRISE_ENTREPRISE,
            Sector.ADMINISTRATION_ARMEE,
        ]
        self.canteen_site.save(skip_validations=True)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_site.id).action,
            Canteen.Actions.FILL_CANTEEN_DATA,
        )

        # has diagnostic, but still missing data (line_ministry)
        self.canteen_site.sector_list = [Sector.ADMINISTRATION_PRISON]
        self.canteen_site.economic_model = Canteen.EconomicModel.PUBLIC
        self.canteen_site.save(skip_validations=True)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_site.id).action,
            Canteen.Actions.FILL_CANTEEN_DATA,
        )

    @freeze_time(date_in_campaign(2024))
    def test_canteen_not_clean_actions(self):
        DiagnosticFactory(canteen=self.canteen_site, year=2024, valeur_totale=100)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=self.canteen_site.id).action, Canteen.Actions.TELEDECLARE)

        # filled, but not clean (daily_meal_count too low, only possible with skip_validations)
        self.canteen_site.daily_meal_count = 1
        self.canteen_site.save(skip_validations=True)
        self.assertTrue(self.canteen_site.is_filled)
        self.assertFalse(self.canteen_site.is_clean)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=self.canteen_site.id).action, Canteen.Actions.FILL_CANTEEN_DATA)

        # clean again
        self.canteen_site.daily_meal_count = 10
        self.canteen_site.save()

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=self.canteen_site.id).action, Canteen.Actions.TELEDECLARE)

    @freeze_time(date_after_campaign(2024))
    def test_canteen_site_did_not_teledeclare_actions(self):
        # Without diagnostic
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)
        self.assertEqual(
            canteen_qs.get(id=self.canteen_site.id).action,
            Canteen.Actions.DID_NOT_TELEDECLARE,
        )

        # With diagnostic not teledeclared
        DiagnosticFactory(canteen=self.canteen_site, year=2024)
        self.assertEqual(
            canteen_qs.get(id=self.canteen_site.id).action,
            Canteen.Actions.DID_NOT_TELEDECLARE,
        )

    @freeze_time(date_after_campaign(2024))
    def test_canteen_groupe_did_not_teledeclare_actions(self):
        DiagnosticFactory(
            canteen=self.canteen_groupe_1_with_satellites,
            year=2024,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
        )
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)
        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.DID_NOT_TELEDECLARE,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.DID_NOT_TELEDECLARE,
        )

    @freeze_time(date_in_campaign(2024))
    def test_canteen_diagnostic_not_clean_actions(self):
        diagnostic = DiagnosticFactory(
            canteen=self.canteen_site,
            year=2024,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=100,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=self.canteen_site.id).action, Canteen.Actions.TELEDECLARE)

        # diagnostic filled, but not clean (valeur_bio > valeur_totale)
        diagnostic.valeur_bio = 2000
        diagnostic.save()
        self.assertTrue(diagnostic.is_filled)
        self.assertFalse(diagnostic.is_clean)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=self.canteen_site.id).action, Canteen.Actions.FILL_DIAGNOSTIC)

        # clean again
        diagnostic.valeur_bio = 200
        diagnostic.save()

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=self.canteen_site.id).action, Canteen.Actions.TELEDECLARE)

    @freeze_time(date_in_campaign(2024))
    def test_canteen_teledeclaration_actions(self):
        for canteen in [
            self.canteen_site,
            self.canteen_satellite,  # without groupe
        ]:
            # canteen without purchases nor diagnostic
            self.assertEqual(canteen.diagnostics.count(), 0)

            canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.CREATE_DIAGNOSTIC)

            # canteen with purchases but without diagnostic
            PurchaseFactory(canteen=canteen, date="2024-01-01")

            canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.PREFILL_DIAGNOSTIC)

            # canteen without purchases but with diagnostic (not filled)
            canteen.purchases.all().delete()
            canteen_diagnostic_2024 = DiagnosticFactory(canteen=canteen, year=2024, valeur_totale=None)

            canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.FILL_DIAGNOSTIC)

            # canteen with diagnostic filled (2024)
            canteen_diagnostic_2024.valeur_totale = 100
            canteen_diagnostic_2024.save()

            canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.TELEDECLARE)

            # canteen with diagnostic teledeclared
            canteen_diagnostic_2024.teledeclare(applicant=canteen.managers.first())

            canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.NOTHING)

    @freeze_time(date_in_campaign(2024))
    def test_groupe_missing_data_actions(self):
        # missing satellites, no diagnostic, canteen missing data
        self.assertEqual(self.canteen_groupe_2_without_satellites.satellites.count(), 0)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_2_without_satellites.id).action,
            Canteen.Actions.ADD_SATELLITES,
        )

        # add satellite, no diagnostic, canteen missing data
        self.canteen_satellite.groupe = self.canteen_groupe_2_without_satellites
        self.canteen_satellite.save(skip_validations=True)
        self.canteen_groupe_2_without_satellites.daily_meal_count = None
        self.canteen_groupe_2_without_satellites.save(skip_validations=True)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_2_without_satellites.id).action,
            Canteen.Actions.CREATE_DIAGNOSTIC,
        )

        # has satellite, diagnostic started, canteen missing data
        canteen_groupe_diagnostic_2024 = DiagnosticFactory(
            canteen=self.canteen_groupe_2_without_satellites,
            year=2024,
            valeur_totale=None,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_2_without_satellites.id).action,
            Canteen.Actions.FILL_DIAGNOSTIC,
        )

        # has satellite, diagnostic started, canteen missing data
        canteen_groupe_diagnostic_2024.central_kitchen_diagnostic_mode = Diagnostic.CentralKitchenDiagnosticMode.ALL
        canteen_groupe_diagnostic_2024.save()

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_2_without_satellites.id).action,
            Canteen.Actions.FILL_DIAGNOSTIC,
        )

        # has satellite, diagnostic filled (2024), canteen missing data
        canteen_groupe_diagnostic_2024.valeur_totale = 100
        canteen_groupe_diagnostic_2024.save()

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_2_without_satellites.id).action,
            Canteen.Actions.FILL_CANTEEN_DATA,
        )

        # has satellite, diagnostic filled (2024), canteen data filled, new satellite missing data
        self.canteen_groupe_2_without_satellites.daily_meal_count = 12
        self.canteen_groupe_2_without_satellites.save(skip_validations=True)
        new_canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=self.canteen_groupe_2_without_satellites,
            daily_meal_count=None,
            skip_validations=True,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_2_without_satellites.id).action,
            Canteen.Actions.FILL_SATELLITE_CANTEEN_DATA,
        )

        # has satellites filled, diagnostic filled (2024), canteen data filled
        new_canteen_satellite.daily_meal_count = 12
        new_canteen_satellite.save(skip_validations=True)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_2_without_satellites.id).action,
            Canteen.Actions.TELEDECLARE,
        )

    @freeze_time(date_in_campaign(2024))
    def test_groupe_satellite_not_clean_actions(self):
        DiagnosticFactory(
            canteen=self.canteen_groupe_1_with_satellites,
            year=2024,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
            valeur_totale=100,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action, Canteen.Actions.TELEDECLARE
        )
        self.assertEqual(canteen_qs.get(id=self.canteen_satellite_11.id).action, Canteen.Actions.NOTHING_SATELLITE)

        # satellite filled, but not clean (daily_meal_count too low, only possible with skip_validations)
        self.canteen_satellite_11.daily_meal_count = 1
        self.canteen_satellite_11.save(skip_validations=True)
        self.assertTrue(self.canteen_satellite_11.is_filled)
        self.assertFalse(self.canteen_satellite_11.is_clean)

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.FILL_SATELLITE_CANTEEN_DATA,
        )
        self.assertEqual(canteen_qs.get(id=self.canteen_satellite_11.id).action, Canteen.Actions.FILL_CANTEEN_DATA)

    @freeze_time(date_in_campaign(2024))
    def test_groupe_satellite_relationship_diagnostic_mode_all_teledeclaration_actions(self):
        # groupe with satellites and has diagnostic started
        canteen_groupe_diagnostic_2024 = DiagnosticFactory(
            canteen=self.canteen_groupe_1_with_satellites,
            year=2024,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
            valeur_totale=None,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.FILL_DIAGNOSTIC,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.NOTHING_SATELLITE,
        )

        # group with appro mode ALL and satellite with missing data
        canteen_groupe_with_satellites_incorrect = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_satellite_incorrect = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=canteen_groupe_with_satellites_incorrect,
            daily_meal_count=None,  # missing data
            skip_validations=True,
        )
        DiagnosticFactory(
            canteen=canteen_groupe_with_satellites_incorrect,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
            year=2024,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=canteen_satellite_incorrect.id).action,
            Canteen.Actions.FILL_CANTEEN_DATA,
        )

        # groupe with satellites and has diagnostic filled
        canteen_groupe_diagnostic_2024.valeur_totale = 100
        canteen_groupe_diagnostic_2024.save()

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.TELEDECLARE,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.NOTHING_SATELLITE,
        )

        # groupe with satellites and has diagnostic teledeclared
        canteen_groupe_diagnostic_2024.teledeclare(applicant=self.canteen_groupe_1_with_satellites.managers.first())

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.NOTHING,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.NOTHING_SATELLITE_TELEDECLARED,
        )

    @freeze_time(date_in_campaign(2024))
    def test_groupe_site_relationship_diagnostic_mode_all_teledeclaration_actions(self):
        # a site in a groupe has the same actions as a satellite
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_site_in_groupe = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, groupe=canteen_groupe)
        canteen_groupe_diagnostic_2024 = DiagnosticFactory(
            canteen=canteen_groupe,
            year=2024,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=canteen_groupe.id).action, Canteen.Actions.TELEDECLARE)
        self.assertEqual(canteen_qs.get(id=canteen_site_in_groupe.id).action, Canteen.Actions.NOTHING_SATELLITE)

        # groupe has diagnostic teledeclared
        canteen_groupe_diagnostic_2024.teledeclare(applicant=canteen_groupe.managers.first())

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(canteen_qs.get(id=canteen_groupe.id).action, Canteen.Actions.NOTHING)
        self.assertEqual(
            canteen_qs.get(id=canteen_site_in_groupe.id).action, Canteen.Actions.NOTHING_SATELLITE_TELEDECLARED
        )

    @freeze_time(date_in_campaign(2024))
    def test_groupe_satellite_relationship_diagnostic_mode_appro_teledeclaration_actions(self):
        # groupe with satellites and has diagnostic started
        canteen_groupe_diagnostic_2024 = DiagnosticFactory(
            canteen=self.canteen_groupe_1_with_satellites,
            year=2024,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.APPRO,
            valeur_totale=None,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.FILL_DIAGNOSTIC,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.FILL_DIAGNOSTIC,
        )

        # groupe with satellites and has diagnostic filled
        canteen_groupe_diagnostic_2024.valeur_totale = 100
        canteen_groupe_diagnostic_2024.save()

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.TELEDECLARE,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.TELEDECLARE,  # TODO: should be FILL_DIAGNOSTIC
        )

        # groupe with satellites and has diagnostic teledeclared
        canteen_groupe_diagnostic_2024.teledeclare(applicant=self.canteen_groupe_1_with_satellites.managers.first())

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.NOTHING,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.NOTHING,  # TODO: should be FILL_DIAGNOSTIC
        )

    @freeze_time(date_in_campaign(2024))
    def test_groupe_satellite_relationship_diagnostic_mode_empty_teledeclaration_actions(self):
        # groupe with satellites, but no diagnostic
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.CREATE_DIAGNOSTIC,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.CREATE_DIAGNOSTIC,
        )

        # groupe with satellites and satellite has diagnostic started
        canteen_satellite_11_diagnostic_2024 = DiagnosticFactory(
            canteen=self.canteen_satellite_11, year=2024, valeur_totale=None
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.CREATE_DIAGNOSTIC,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.FILL_DIAGNOSTIC,
        )

        # groupe with satellites and satellite has diagnostic filled
        canteen_satellite_11_diagnostic_2024.valeur_totale = 100
        canteen_satellite_11_diagnostic_2024.save()

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.CREATE_DIAGNOSTIC,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.TELEDECLARE,
        )

        # groupe with satellites and satellite has diagnostic teledeclared
        canteen_satellite_11_diagnostic_2024.teledeclare(applicant=self.canteen_satellite_11.managers.first())

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)

        self.assertEqual(
            canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
            Canteen.Actions.CREATE_DIAGNOSTIC,
        )
        self.assertEqual(canteen_qs.get(id=self.canteen_satellite_11.id).action, Canteen.Actions.NOTHING)

    @freeze_time(date_in_campaign(2024))
    def test_groupe_satellite_when_diag_already_done(self):
        # Create the diags
        DiagnosticFactory(
            canteen=self.canteen_satellite,
            year=2024,
        )
        DiagnosticFactory(
            canteen=self.canteen_groupe_1_with_satellites,
            year=2024,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
        )
        # RSAT can teledeclare
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite.id).action,
            Canteen.Actions.TELEDECLARE,
        )
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite_11.id).action,
            Canteen.Actions.NOTHING_SATELLITE,
        )

        # SAT join the groupe
        self.canteen_satellite.groupe = self.canteen_groupe_1_with_satellites
        self.canteen_satellite.save(skip_validations=True)

        # RSAT must wait
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)
        self.assertEqual(
            canteen_qs.get(id=self.canteen_satellite.id).action,
            Canteen.Actions.NOTHING_SATELLITE,
        )

    @freeze_time(date_in_campaign(2026))
    def test_groupe_satellite_teledeclared_by_groupe_actions_2026(self):
        canteen_site_in_groupe = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE, groupe=self.canteen_groupe_1_with_satellites
        )
        DiagnosticFactory(
            canteen=self.canteen_groupe_1_with_satellites,
            year=2026,
            status=Diagnostic.DiagnosticStatus.SUBMITTED,
        )

        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)

        self.assertEqual(canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action, Canteen.Actions.NOTHING)
        for canteen in [self.canteen_satellite_11, canteen_site_in_groupe]:
            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.NOTHING_SATELLITE_TELEDECLARED)

    @freeze_time(date_in_campaign(2026))
    def test_groupe_satellite_waiting_for_groupe_actions_2026(self):
        canteen_satellite_missing_data = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=self.canteen_groupe_1_with_satellites,
            daily_meal_count=None,  # missing data
            skip_validations=True,
        )
        satellites = [self.canteen_satellite_11, canteen_satellite_missing_data]

        # groupe without diagnostic
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)
        for canteen in satellites:
            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.NOTHING_SATELLITE)

        # groupe with a draft diagnostic
        diagnostic_groupe = DiagnosticFactory(canteen=self.canteen_groupe_1_with_satellites, year=2026)
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)
        for canteen in satellites:
            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.NOTHING_SATELLITE)

        # groupe has teledeclared
        Diagnostic.objects.filter(id=diagnostic_groupe.id).update(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)
        for canteen in satellites:
            self.assertEqual(canteen_qs.get(id=canteen.id).action, Canteen.Actions.NOTHING_SATELLITE_TELEDECLARED)

    @freeze_time(date_in_campaign(2026))
    def test_groupe_satellite_teledeclare_additional_purchases_actions_2026(self):
        canteen_satellite = self.canteen_satellite_11

        # satellite with its own diagnostic not filled
        diagnostic_satellite = DiagnosticFactory(canteen=canteen_satellite, year=2026, valeur_totale=None)
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)
        self.assertEqual(canteen_qs.get(id=canteen_satellite.id).action, Canteen.Actions.NOTHING_SATELLITE)

        # satellite with its own diagnostic filled, groupe not teledeclared
        diagnostic_satellite.valeur_totale = 100
        diagnostic_satellite.save()
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)
        self.assertEqual(canteen_qs.get(id=canteen_satellite.id).action, Canteen.Actions.SATELLITE_TELEDECLARE_WAITING)

        # groupe has teledeclared
        DiagnosticFactory(
            canteen=self.canteen_groupe_1_with_satellites,
            year=2026,
            status=Diagnostic.DiagnosticStatus.SUBMITTED,
        )
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)
        self.assertEqual(
            canteen_qs.get(id=canteen_satellite.id).action,
            Canteen.Actions.SATELLITE_TELEDECLARE_GROUPE_TELEDECLARED,
        )

        # satellite has teledeclared its own diagnostic
        Diagnostic.objects.filter(id=diagnostic_satellite.id).update(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        canteen_qs = Canteen.objects.annotate_with_action_for_year(2026)
        self.assertEqual(
            canteen_qs.get(id=canteen_satellite.id).action, Canteen.Actions.NOTHING_SATELLITE_TELEDECLARED
        )

    def test_canteen_site_cancel_teledeclaration_actions(self):
        with freeze_time(date_in_campaign(2024)):
            diagnostic_site = DiagnosticFactory(canteen=self.canteen_site, year=2024)
            diagnostic_site.teledeclare(applicant=self.canteen_site.managers.first())

        with freeze_time(date_in_campaign_correction(2024)):
            diagnostic_site.cancel()
            canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)
            self.assertEqual(
                canteen_qs.get(id=self.canteen_site.id).action,
                Canteen.Actions.TELEDECLARE,
            )

    def test_canteen_groupe_mode_all_cancel_teledeclaration_actions(self):
        with freeze_time(date_in_campaign(2024)):
            diagnostic_groupe = DiagnosticFactory(
                canteen=self.canteen_groupe_1_with_satellites,
                year=2024,
                central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
            )
            diagnostic_groupe.teledeclare(applicant=self.canteen_groupe_1_with_satellites.managers.first())

        with freeze_time(date_in_campaign_correction(2024)):
            diagnostic_groupe.cancel()
            canteen_qs = Canteen.objects.annotate_with_action_for_year(2024)
            self.assertEqual(
                canteen_qs.get(id=self.canteen_groupe_1_with_satellites.id).action,
                Canteen.Actions.TELEDECLARE,
            )
            self.assertEqual(
                canteen_qs.get(id=self.canteen_satellite_11.id).action,
                Canteen.Actions.NOTHING_SATELLITE,
            )

    # TODO: test before campaign
    # TODO: test during correction campaign
    # TODO: test after campaign
