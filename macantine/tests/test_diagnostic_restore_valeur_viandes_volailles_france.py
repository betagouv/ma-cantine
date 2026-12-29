import csv
import tempfile
from decimal import Decimal
from pathlib import Path

from django.core.management import call_command
from django.test import TestCase

from data.factories import CanteenFactory, DiagnosticFactory, TeledeclarationFactory
from data.models import Diagnostic

COMMAND = "diagnostic_restore_valeur_viandes_volailles_france"


class DiagnosticRestoreValeurViandesVolaillesFranceCommandTest(TestCase):
    def setUp(self):
        backup_dir = tempfile.TemporaryDirectory()
        self.addCleanup(backup_dir.cleanup)
        self.backup_path = str(Path(backup_dir.name) / "backup.csv")

    def call(self, *args):
        return call_command(COMMAND, "--year", 2024, "--backup-path", self.backup_path, *args)

    def read_backup(self):
        with open(self.backup_path, newline="") as backup_file:
            return list(csv.DictReader(backup_file))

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

        result = self.call()

        self.assertEqual(result, "1 diagnostics to restore, 0 to override for year 2024")
        diagnostic.refresh_from_db()
        self.assertIsNone(diagnostic.valeur_viandes_volailles_france)
        self.assertEqual(diagnostic.modification_date, modification_date)

    def test_apply(self):
        diagnostic = self.create_diagnostic_teledeclared()
        modification_date = diagnostic.modification_date
        history_count = diagnostic.history.count()

        result = self.call("--apply")

        self.assertEqual(result, "1 diagnostics restored, 0 overridden for year 2024")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, Decimal("150.50"))
        # the computed field is updated
        self.assertEqual(round(diagnostic.pourcentage_viandes_volailles_france), 50)
        # the other fields are unchanged
        self.assertEqual(diagnostic.valeur_viandes_volailles, 300)
        self.assertEqual(diagnostic.status, Diagnostic.DiagnosticStatus.SUBMITTED)
        self.assertEqual(diagnostic.modification_date, modification_date)
        self.assertEqual(diagnostic.history.count(), history_count)

    def test_same_value_is_left_alone(self):
        diagnostic = self.create_diagnostic_teledeclared(valeur_viandes_volailles_france=Decimal("150.50"))

        result = self.call("--apply")

        self.assertEqual(result, "0 diagnostics restored, 0 overridden for year 2024")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, Decimal("150.50"))
        self.assertEqual(self.read_backup(), [])

    def test_different_value_is_overridden(self):
        """
        The teledeclared value wins: 0 or another value (leftovers of the "detailed" field) are replaced
        """
        diagnostic_zero = self.create_diagnostic_teledeclared(valeur_viandes_volailles_france=0)
        diagnostic_other = self.create_diagnostic_teledeclared(valeur_viandes_volailles_france=10)

        result = self.call("--apply")

        self.assertEqual(result, "0 diagnostics restored, 2 overridden for year 2024")
        for diagnostic in [diagnostic_zero, diagnostic_other]:
            diagnostic.refresh_from_db()
            self.assertEqual(diagnostic.valeur_viandes_volailles_france, Decimal("150.50"))
            self.assertEqual(round(diagnostic.pourcentage_viandes_volailles_france), 50)

    def test_different_value_dry_run(self):
        diagnostic = self.create_diagnostic_teledeclared(valeur_viandes_volailles_france=10)

        result = self.call()

        self.assertEqual(result, "0 diagnostics to restore, 1 to override for year 2024")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, 10)

    def test_backup(self):
        """
        The backup CSV lists every change with the previous values (also in dry run)
        """
        diagnostic_empty = self.create_diagnostic_teledeclared()
        diagnostic_other = self.create_diagnostic_teledeclared(valeur_viandes_volailles_france=10)
        self.create_diagnostic_teledeclared(old_value=None)  # skipped: not in the backup

        for args in [[], ["--apply"]]:
            with self.subTest(args=args):
                self.call(*args)
                rows = {int(row["id"]): row for row in self.read_backup()}
                self.assertEqual(set(rows.keys()), {diagnostic_empty.id, diagnostic_other.id})
                row = rows[diagnostic_empty.id]
                self.assertEqual(row["action"], "restored")
                self.assertEqual(row["previous_valeur_viandes_volailles_france"], "")
                self.assertEqual(Decimal(row["new_valeur_viandes_volailles_france"]), Decimal("150.50"))
                row = rows[diagnostic_other.id]
                self.assertEqual(row["action"], "overridden")
                self.assertEqual(Decimal(row["previous_valeur_viandes_volailles_france"]), 10)
                self.assertIn("previous_pourcentage_viandes_volailles_france", row)
                self.assertIn("previous_pourcentage_france", row)

    def test_only_the_year(self):
        diagnostic_2023 = self.create_diagnostic_teledeclared(year=2023)

        result = self.call("--apply")

        self.assertEqual(result, "0 diagnostics restored, 0 overridden for year 2024")
        diagnostic_2023.refresh_from_db()
        self.assertIsNone(diagnostic_2023.valeur_viandes_volailles_france)

    def test_skipped(self):
        without_old_value = self.create_diagnostic_teledeclared(old_value=None)
        invalid_old_value = self.create_diagnostic_teledeclared(old_value="abc")
        negative_old_value = self.create_diagnostic_teledeclared(old_value="-5")
        not_teledeclared = self.create_diagnostic_teledeclared(status=Diagnostic.DiagnosticStatus.DRAFT)

        result = self.call("--apply")

        self.assertEqual(result, "0 diagnostics restored, 0 overridden for year 2024")
        for diagnostic in [without_old_value, invalid_old_value, negative_old_value, not_teledeclared]:
            diagnostic.refresh_from_db()
            self.assertIsNone(diagnostic.valeur_viandes_volailles_france)

    def test_old_value_zero(self):
        diagnostic = self.create_diagnostic_teledeclared(old_value=0)

        result = self.call("--apply")

        self.assertEqual(result, "1 diagnostics restored, 0 overridden for year 2024")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, 0)
