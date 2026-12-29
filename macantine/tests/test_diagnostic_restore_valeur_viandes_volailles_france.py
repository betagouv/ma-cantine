import csv
import tempfile
from decimal import Decimal
from pathlib import Path

from django.core.management import call_command
from django.db.models.signals import post_save
from django.test import TestCase
from freezegun import freeze_time

from common.tests.utils import date_in_campaign
from data.factories import CanteenFactory, DiagnosticFactory, TeledeclarationFactory, UserFactory
from data.models import Diagnostic
from data.models.canteen import Canteen, fill_geo_fields_from_siret

COMMAND = "diagnostic_restore_valeur_viandes_volailles_france"
# 2024 is a year with 1TD1Site: the result also counts the diagnostics generated for the satellites
NO_GENERATED_APPLY = " (generated: 0 restored, 0 overridden)"
NO_GENERATED_DRY_RUN = " (generated: 0 to restore, 0 to override)"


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

        self.assertEqual(result, "1 diagnostics to restore, 0 to override for year 2024" + NO_GENERATED_DRY_RUN)
        diagnostic.refresh_from_db()
        self.assertIsNone(diagnostic.valeur_viandes_volailles_france)
        self.assertEqual(diagnostic.modification_date, modification_date)

    def test_apply(self):
        diagnostic = self.create_diagnostic_teledeclared()
        modification_date = diagnostic.modification_date
        history_count = diagnostic.history.count()

        result = self.call("--apply")

        self.assertEqual(result, "1 diagnostics restored, 0 overridden for year 2024" + NO_GENERATED_APPLY)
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

        self.assertEqual(result, "0 diagnostics restored, 0 overridden for year 2024" + NO_GENERATED_APPLY)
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

        self.assertEqual(result, "0 diagnostics restored, 2 overridden for year 2024" + NO_GENERATED_APPLY)
        for diagnostic in [diagnostic_zero, diagnostic_other]:
            diagnostic.refresh_from_db()
            self.assertEqual(diagnostic.valeur_viandes_volailles_france, Decimal("150.50"))
            self.assertEqual(round(diagnostic.pourcentage_viandes_volailles_france), 50)

    def test_different_value_dry_run(self):
        diagnostic = self.create_diagnostic_teledeclared(valeur_viandes_volailles_france=10)

        result = self.call()

        self.assertEqual(result, "0 diagnostics to restore, 1 to override for year 2024" + NO_GENERATED_DRY_RUN)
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
                self.assertEqual(row["type"], "teledeclared")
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

        self.assertEqual(result, "0 diagnostics restored, 0 overridden for year 2024" + NO_GENERATED_APPLY)
        diagnostic_2023.refresh_from_db()
        self.assertIsNone(diagnostic_2023.valeur_viandes_volailles_france)

    def test_skipped(self):
        without_old_value = self.create_diagnostic_teledeclared(old_value=None)
        invalid_old_value = self.create_diagnostic_teledeclared(old_value="abc")
        negative_old_value = self.create_diagnostic_teledeclared(old_value="-5")
        not_teledeclared = self.create_diagnostic_teledeclared(status=Diagnostic.DiagnosticStatus.DRAFT)

        result = self.call("--apply")

        self.assertEqual(result, "0 diagnostics restored, 0 overridden for year 2024" + NO_GENERATED_APPLY)
        for diagnostic in [without_old_value, invalid_old_value, negative_old_value, not_teledeclared]:
            diagnostic.refresh_from_db()
            self.assertIsNone(diagnostic.valeur_viandes_volailles_france)

    def test_old_value_zero(self):
        diagnostic = self.create_diagnostic_teledeclared(old_value=0)

        result = self.call("--apply")

        self.assertEqual(result, "1 diagnostics restored, 0 overridden for year 2024" + NO_GENERATED_APPLY)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, 0)


class DiagnosticRestoreValeurViandesVolaillesFranceGeneratedCommandTest(TestCase):
    """
    1TD1Site (2024): the restored value of a groupe is copied to the diagnostics already generated for its satellites
    """

    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()

    def setUp(self):
        post_save.disconnect(fill_geo_fields_from_siret, sender=Canteen)
        backup_dir = tempfile.TemporaryDirectory()
        self.addCleanup(backup_dir.cleanup)
        self.backup_path = str(Path(backup_dir.name) / "backup.csv")
        return super().setUp()

    def tearDown(self):
        post_save.connect(fill_geo_fields_from_siret, sender=Canteen)
        return super().tearDown()

    def call(self, *args):
        return call_command(COMMAND, "--year", 2024, "--backup-path", self.backup_path, *args)

    def read_backup(self):
        with open(self.backup_path, newline="") as backup_file:
            return list(csv.DictReader(backup_file))

    def create_groupe_diagnostic_with_generated(self, generated_value=None):
        """
        A central with 2 satellites, teledeclared in 2024 before 12/2025 (the "origine France" value is only in its
        legacy Teledeclaration), with its diagnostics generated (1TD1Site)
        """
        central = CanteenFactory(
            production_type=Canteen.ProductionType.CENTRAL, managers=[self.user], skip_validations=True
        )
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, central_producer_siret=central.siret)
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, central_producer_siret=central.siret)
        with freeze_time(date_in_campaign(2024)):
            diagnostic_groupe = DiagnosticFactory(
                canteen=central,
                year=2024,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                valeur_totale=10000,
                valeur_bio=2000,
                valeur_viandes_volailles=600,
                valeur_viandes_volailles_france=None,
            )
            diagnostic_groupe.teledeclare(applicant=self.user, skip_validations=True)
        TeledeclarationFactory(
            canteen=central,
            diagnostic=diagnostic_groupe,
            year=2024,
            declared_data={"teledeclaration": {"value_meat_poultry_france_ht": "300.00"}},
        )
        call_command("teledeclaration_generate_1td1site", year=2024, apply=True)
        diagnostic_generated_qs = Diagnostic.all_objects.filter(
            generated_from_groupe_diagnostic=True, teledeclaration_id=diagnostic_groupe.teledeclaration_id
        )
        self.assertEqual(diagnostic_generated_qs.count(), 2)
        diagnostic_generated_qs.update(valeur_viandes_volailles_france=generated_value)
        return diagnostic_groupe, diagnostic_generated_qs

    def test_dry_run(self):
        """
        The dry run counts the diagnostics generated as well (with the values to restore on their groupe)
        """
        diagnostic_groupe, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated()

        result = self.call()

        self.assertEqual(
            result, "1 diagnostics to restore, 0 to override for year 2024 (generated: 2 to restore, 0 to override)"
        )
        diagnostic_groupe.refresh_from_db()
        self.assertIsNone(diagnostic_groupe.valeur_viandes_volailles_france)
        for diagnostic_generated in diagnostic_generated_qs.all():
            self.assertIsNone(diagnostic_generated.valeur_viandes_volailles_france)
        self.assertEqual(sorted(row["type"] for row in self.read_backup()), ["generated", "generated", "teledeclared"])

    def test_apply(self):
        diagnostic_groupe, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated()
        before = {
            d.id: (d.canteen_id, d.canteen_snapshot, d.valeur_viandes_volailles, d.valeur_totale, d.modification_date)
            for d in diagnostic_generated_qs.all()
        }
        diagnostic_count = Diagnostic.all_objects.count()

        result = self.call("--apply")

        self.assertEqual(
            result, "1 diagnostics restored, 0 overridden for year 2024 (generated: 2 restored, 0 overridden)"
        )
        diagnostic_groupe.refresh_from_db()
        self.assertEqual(diagnostic_groupe.valeur_viandes_volailles_france, 300)
        self.assertEqual(round(diagnostic_groupe.pourcentage_viandes_volailles_france), 50)
        # nothing created or deleted, same ids
        self.assertEqual(Diagnostic.all_objects.count(), diagnostic_count)
        self.assertEqual({d.id for d in diagnostic_generated_qs.all()}, set(before.keys()))
        for diagnostic_generated in diagnostic_generated_qs.all():
            # the value is divided by the number of satellites, like the other appro values
            self.assertEqual(diagnostic_generated.valeur_viandes_volailles_france, Decimal("150"))
            self.assertEqual(diagnostic_generated.valeur_viandes_volailles, Decimal("300"))
            # the computed fields are the same as the groupe's
            self.assertEqual(
                diagnostic_generated.pourcentage_viandes_volailles_france,
                diagnostic_groupe.pourcentage_viandes_volailles_france,
            )
            self.assertEqual(diagnostic_generated.pourcentage_france, diagnostic_groupe.pourcentage_france)
            # the other fields are unchanged
            self.assertEqual(
                before[diagnostic_generated.id],
                (
                    diagnostic_generated.canteen_id,
                    diagnostic_generated.canteen_snapshot,
                    diagnostic_generated.valeur_viandes_volailles,
                    diagnostic_generated.valeur_totale,
                    diagnostic_generated.modification_date,
                ),
            )

        # can be run again
        result = self.call("--apply")
        self.assertEqual(
            result, "0 diagnostics restored, 0 overridden for year 2024 (generated: 0 restored, 0 overridden)"
        )
        self.assertEqual(self.read_backup(), [])

    def test_groupe_already_restored(self):
        """
        The diagnostics generated are updated even if their groupe was restored by an earlier run
        """
        diagnostic_groupe, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated()
        Diagnostic.objects.filter(id=diagnostic_groupe.id).update(
            valeur_viandes_volailles_france=300, pourcentage_viandes_volailles_france=50
        )

        result = self.call("--apply")

        self.assertEqual(
            result, "0 diagnostics restored, 0 overridden for year 2024 (generated: 2 restored, 0 overridden)"
        )
        for diagnostic_generated in diagnostic_generated_qs.all():
            self.assertEqual(diagnostic_generated.valeur_viandes_volailles_france, Decimal("150"))
            self.assertEqual(diagnostic_generated.pourcentage_viandes_volailles_france, 50)

    def test_different_value_is_overridden(self):
        _, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated(generated_value=0)

        result = self.call("--apply")

        self.assertEqual(
            result, "1 diagnostics restored, 0 overridden for year 2024 (generated: 0 restored, 2 overridden)"
        )
        for diagnostic_generated in diagnostic_generated_qs.all():
            self.assertEqual(diagnostic_generated.valeur_viandes_volailles_france, Decimal("150"))
        rows = [row for row in self.read_backup() if row["type"] == "generated"]
        self.assertEqual({row["action"] for row in rows}, {"overridden"})
        self.assertEqual({Decimal(row["previous_valeur_viandes_volailles_france"]) for row in rows}, {Decimal("0")})
        self.assertEqual({Decimal(row["new_valeur_viandes_volailles_france"]) for row in rows}, {Decimal("150")})

    def test_same_value_is_left_alone(self):
        self.create_groupe_diagnostic_with_generated(generated_value=150)

        result = self.call("--apply")

        self.assertEqual(
            result, "1 diagnostics restored, 0 overridden for year 2024 (generated: 0 restored, 0 overridden)"
        )
        self.assertEqual([row["type"] for row in self.read_backup()], ["teledeclared"])

    def test_generated_of_other_years_are_skipped(self):
        """
        Only 2024: before, the diagnostics generated are not used; since 2025, the values differ between satellites
        """
        for year in [2023, 2025]:
            with self.subTest(year=year):
                diagnostic_generated = DiagnosticFactory(year=year, valeur_viandes_volailles_france=None)
                Diagnostic.objects.filter(id=diagnostic_generated.id).update(generated_from_groupe_diagnostic=True)

                result = call_command(COMMAND, "--year", year, "--backup-path", self.backup_path, "--apply")

                self.assertEqual(result, f"0 diagnostics restored, 0 overridden for year {year}")
