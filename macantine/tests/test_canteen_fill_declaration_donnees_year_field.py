from django.core.management import call_command
from django.test import TestCase
from freezegun import freeze_time

from common.tests.utils import date_in_campaign
from data.factories import CanteenFactory, DiagnosticFactory, UserFactory
from data.models import Canteen, Diagnostic


class CanteenFillDeclarationDonneesYearFieldCommandTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen_site_with_diagnostic_not_teledeclared = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE, managers=[cls.user]
        )
        cls.canteen_site_diagnostic_not_teledeclared = DiagnosticFactory(
            canteen=cls.canteen_site_with_diagnostic_not_teledeclared,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2024,
            valeur_totale=1000,
        )  # filled (2024)
        cls.canteen_satellite_with_diagnostic_teledeclared = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, managers=[cls.user]
        )
        cls.canteen_satellite_diagnostic_teledeclared = DiagnosticFactory(
            canteen=cls.canteen_satellite_with_diagnostic_teledeclared,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2024,
            valeur_totale=1000,
        )  # filled (2024)
        cls.canteen_groupe_with_diagnostic_teledeclared = CanteenFactory(
            production_type=Canteen.ProductionType.GROUPE, managers=[cls.user]
        )
        cls.canteen_satellite_with_groupe_diagnostic_teledeclared = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=cls.canteen_groupe_with_diagnostic_teledeclared,
            managers=[cls.user],
        )
        cls.canteen_groupe_diagnostic_teledeclared = DiagnosticFactory(
            canteen=cls.canteen_groupe_with_diagnostic_teledeclared,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2024,
            valeur_totale=1000,
        )  # filled (2024)
        with freeze_time(date_in_campaign(2024)):
            cls.canteen_satellite_diagnostic_teledeclared.teledeclare(applicant=cls.user)
            cls.canteen_groupe_diagnostic_teledeclared.teledeclare(applicant=cls.user)
        # 2024 is a 1TD1Site year: generate the diagnostics of the satellites
        call_command("teledeclaration_generate_1td1site", year=2024, apply=True)

    def test_command(self):
        # Note: since the addition of Diagnositc post_save signal, the declaration_donnees_YEAR field is automatically filled
        self.assertFalse(self.canteen_site_with_diagnostic_not_teledeclared.declaration_donnees_2024)
        self.assertFalse(self.canteen_satellite_with_diagnostic_teledeclared.declaration_donnees_2024)
        self.assertFalse(self.canteen_groupe_with_diagnostic_teledeclared.declaration_donnees_2024)
        self.assertFalse(self.canteen_satellite_with_groupe_diagnostic_teledeclared.declaration_donnees_2024)

        # run management command & refresh from db
        call_command("canteen_fill_declaration_donnees_year_field", year=2024)
        self.canteen_site_with_diagnostic_not_teledeclared.refresh_from_db()
        self.canteen_satellite_with_diagnostic_teledeclared.refresh_from_db()
        self.canteen_groupe_with_diagnostic_teledeclared.refresh_from_db()
        self.canteen_satellite_with_groupe_diagnostic_teledeclared.refresh_from_db()

        self.assertFalse(self.canteen_site_with_diagnostic_not_teledeclared.declaration_donnees_2024)
        self.assertTrue(self.canteen_satellite_with_diagnostic_teledeclared.declaration_donnees_2024)
        self.assertTrue(self.canteen_groupe_with_diagnostic_teledeclared.declaration_donnees_2024)
        self.assertTrue(self.canteen_satellite_with_groupe_diagnostic_teledeclared.declaration_donnees_2024)

    def test_command_for_canteen_with_deletion_date(self):
        # delete canteen
        self.canteen_satellite_with_groupe_diagnostic_teledeclared.delete()

        # run management command & refresh from db
        call_command("canteen_fill_declaration_donnees_year_field", year=2024)
        self.canteen_satellite_with_groupe_diagnostic_teledeclared.refresh_from_db()

        self.assertTrue(self.canteen_satellite_with_groupe_diagnostic_teledeclared.declaration_donnees_2024)

    def test_command_1td1site_without_generated_diagnostics(self):
        """
        1TD1Site years: the satellites rely on the diagnostics generated from their groupe's diagnostic
        """
        Diagnostic.all_objects.filter(year=2024, generated_from_groupe_diagnostic=True).delete()

        call_command("canteen_fill_declaration_donnees_year_field", year=2024)
        self.canteen_groupe_with_diagnostic_teledeclared.refresh_from_db()
        self.canteen_satellite_with_groupe_diagnostic_teledeclared.refresh_from_db()

        self.assertTrue(self.canteen_groupe_with_diagnostic_teledeclared.declaration_donnees_2024)
        self.assertFalse(self.canteen_satellite_with_groupe_diagnostic_teledeclared.declaration_donnees_2024)

    def test_command_1td1site_invalid_reason(self):
        """
        1TD1Site years: the diagnostics with an invalid reason are ignored
        (the diagnostics generated for the satellites inherit the invalid reasons of their groupe's diagnostic)
        """
        Diagnostic.all_objects.filter(canteen=self.canteen_satellite_with_diagnostic_teledeclared, year=2024).update(
            invalid_reason_list=[Diagnostic.InvalidReason.VALEUR_TOTALE_VIDE]
        )
        Diagnostic.all_objects.filter(
            canteen__in=[
                self.canteen_groupe_with_diagnostic_teledeclared,
                self.canteen_satellite_with_groupe_diagnostic_teledeclared,
            ],
            year=2024,
        ).update(invalid_reason_list=[Diagnostic.InvalidReason.VALEURS_ABERRANTES])

        call_command("canteen_fill_declaration_donnees_year_field", year=2024)
        self.canteen_satellite_with_diagnostic_teledeclared.refresh_from_db()
        self.canteen_groupe_with_diagnostic_teledeclared.refresh_from_db()
        self.canteen_satellite_with_groupe_diagnostic_teledeclared.refresh_from_db()

        self.assertFalse(self.canteen_satellite_with_diagnostic_teledeclared.declaration_donnees_2024)
        self.assertFalse(self.canteen_groupe_with_diagnostic_teledeclared.declaration_donnees_2024)
        self.assertFalse(self.canteen_satellite_with_groupe_diagnostic_teledeclared.declaration_donnees_2024)

    def test_command_before_1td1site(self):
        """
        Before the 1TD1Site years: the satellites rely on the satellites_snapshot of their groupe's diagnostic
        """
        with freeze_time(date_in_campaign(2023)):
            DiagnosticFactory(
                canteen=self.canteen_groupe_with_diagnostic_teledeclared,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                year=2023,
                valeur_totale=1000,
            ).teledeclare(applicant=self.user)

        call_command("canteen_fill_declaration_donnees_year_field", year=2023)
        self.canteen_satellite_with_diagnostic_teledeclared.refresh_from_db()
        self.canteen_groupe_with_diagnostic_teledeclared.refresh_from_db()
        self.canteen_satellite_with_groupe_diagnostic_teledeclared.refresh_from_db()

        self.assertFalse(self.canteen_satellite_with_diagnostic_teledeclared.declaration_donnees_2023)
        self.assertTrue(self.canteen_groupe_with_diagnostic_teledeclared.declaration_donnees_2023)
        self.assertTrue(self.canteen_satellite_with_groupe_diagnostic_teledeclared.declaration_donnees_2023)
