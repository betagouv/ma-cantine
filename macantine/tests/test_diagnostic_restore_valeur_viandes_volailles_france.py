from decimal import Decimal

from django.core.management import call_command
from django.test import TestCase

from data.factories import CanteenFactory, DiagnosticFactory, TeledeclarationFactory
from data.models import Diagnostic

COMMAND = "diagnostic_restore_valeur_viandes_volailles_france"


class DiagnosticRestoreValeurViandesVolaillesFranceCommandTest(TestCase):
    def create_diagnostic_teledeclared(self, year=2024, old_value="150.50", status=None, **diagnostic_kwargs):
        """
        A diagnostic teledeclared before 12/2025: the "origine France" value is only in its legacy Teledeclaration
        """
        canteen = CanteenFactory()
        diagnostic = DiagnosticFactory(
            canteen=canteen,
            year=year,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_viandes_volailles=300,
            valeur_viandes_volailles_france=None,
        )
        Diagnostic.objects.filter(id=diagnostic.id).update(
            status=status or Diagnostic.DiagnosticStatus.SUBMITTED,
            pourcentage_viandes_volailles_france=None,
            **diagnostic_kwargs,
        )
        declared_data = {"teledeclaration": {"value_meat_poultry_ht": "300.00"}}
        if old_value is not None:
            declared_data["teledeclaration"]["value_meat_poultry_france_ht"] = old_value
        TeledeclarationFactory(canteen=canteen, diagnostic=diagnostic, year=year, declared_data=declared_data)
        diagnostic.refresh_from_db()
        return diagnostic

    def test_dry_run(self):
        diagnostic = self.create_diagnostic_teledeclared()
        modification_date = diagnostic.modification_date

        result = call_command(COMMAND, "--year", 2024)

        self.assertEqual(result, "1 diagnostics to restore for year 2024")
        diagnostic.refresh_from_db()
        self.assertIsNone(diagnostic.valeur_viandes_volailles_france)
        self.assertEqual(diagnostic.modification_date, modification_date)

    def test_apply(self):
        diagnostic = self.create_diagnostic_teledeclared()
        modification_date = diagnostic.modification_date
        history_count = diagnostic.history.count()

        result = call_command(COMMAND, "--year", 2024, "--apply")

        self.assertEqual(result, "1 diagnostics restored for year 2024")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, Decimal("150.50"))
        # the computed field is updated
        self.assertEqual(round(diagnostic.pourcentage_viandes_volailles_france), 50)
        # the other fields are unchanged
        self.assertEqual(diagnostic.valeur_viandes_volailles, 300)
        self.assertEqual(diagnostic.status, Diagnostic.DiagnosticStatus.SUBMITTED)
        self.assertEqual(diagnostic.modification_date, modification_date)
        self.assertEqual(diagnostic.history.count(), history_count)

    def test_existing_value_is_not_overridden(self):
        diagnostic = self.create_diagnostic_teledeclared(valeur_viandes_volailles_france=10)

        result = call_command(COMMAND, "--year", 2024, "--apply")

        self.assertEqual(result, "0 diagnostics restored for year 2024")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, 10)

    def test_only_the_year(self):
        diagnostic_2023 = self.create_diagnostic_teledeclared(year=2023)

        result = call_command(COMMAND, "--year", 2024, "--apply")

        self.assertEqual(result, "0 diagnostics restored for year 2024")
        diagnostic_2023.refresh_from_db()
        self.assertIsNone(diagnostic_2023.valeur_viandes_volailles_france)

    def test_skipped(self):
        without_old_value = self.create_diagnostic_teledeclared(old_value=None)
        invalid_old_value = self.create_diagnostic_teledeclared(old_value="abc")
        negative_old_value = self.create_diagnostic_teledeclared(old_value="-5")
        not_teledeclared = self.create_diagnostic_teledeclared(status=Diagnostic.DiagnosticStatus.DRAFT)

        result = call_command(COMMAND, "--year", 2024, "--apply")

        self.assertEqual(result, "0 diagnostics restored for year 2024")
        for diagnostic in [without_old_value, invalid_old_value, negative_old_value, not_teledeclared]:
            diagnostic.refresh_from_db()
            self.assertIsNone(diagnostic.valeur_viandes_volailles_france)

    def test_old_value_zero(self):
        diagnostic = self.create_diagnostic_teledeclared(old_value=0)

        result = call_command(COMMAND, "--year", 2024, "--apply")

        self.assertEqual(result, "1 diagnostics restored for year 2024")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, 0)
