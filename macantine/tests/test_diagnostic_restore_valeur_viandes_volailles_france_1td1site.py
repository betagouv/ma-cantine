import csv
import tempfile
from decimal import Decimal
from pathlib import Path

from django.core.management import call_command
from django.db.models.signals import post_save
from django.test import TestCase
from freezegun import freeze_time

from common.tests.utils import date_in_campaign
from data.factories import CanteenFactory, DiagnosticFactory, UserFactory
from data.models import Diagnostic
from data.models.canteen import Canteen, fill_geo_fields_from_siret

COMMAND = "diagnostic_restore_valeur_viandes_volailles_france_1td1site"


class DiagnosticRestoreValeurViandesVolaillesFrance1Td1SiteCommandTest(TestCase):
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

    def call(self, *args, year=2024):
        return call_command(COMMAND, "--year", year, "--backup-path", self.backup_path, *args)

    def read_backup(self):
        with open(self.backup_path, newline="") as backup_file:
            return list(csv.DictReader(backup_file))

    def create_groupe_diagnostic_with_generated(self, generated_value=None):
        """
        A central with 2 satellites, teledeclared in 2024, with its diagnostics generated (1TD1Site).
        Then the "origine France" value of the central is restored (see diagnostic_restore_valeur_viandes_volailles_france)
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
        call_command("teledeclaration_generate_1td1site", year=2024, apply=True)
        diagnostic_generated_qs = Diagnostic.all_objects.filter(
            generated_from_groupe_diagnostic=True, teledeclaration_id=diagnostic_groupe.teledeclaration_id
        )
        self.assertEqual(diagnostic_generated_qs.count(), 2)
        diagnostic_generated_qs.update(valeur_viandes_volailles_france=generated_value)
        # the value of the groupe is restored
        Diagnostic.objects.filter(id=diagnostic_groupe.id).update(
            valeur_viandes_volailles_france=300,
            pourcentage_viandes_volailles_france=50,
            pourcentage_france=3,
        )
        diagnostic_groupe.refresh_from_db()
        return diagnostic_groupe, diagnostic_generated_qs

    def test_dry_run(self):
        _, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated()

        result = self.call()

        self.assertEqual(result, "2 generated diagnostics to restore, 0 to override for year 2024")
        for diagnostic_generated in diagnostic_generated_qs:
            self.assertIsNone(diagnostic_generated.valeur_viandes_volailles_france)
        self.assertEqual(len(self.read_backup()), 2)

    def test_apply(self):
        diagnostic_groupe, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated()
        before = {
            d.id: (d.canteen_id, d.canteen_snapshot, d.valeur_viandes_volailles, d.valeur_totale, d.modification_date)
            for d in diagnostic_generated_qs
        }
        diagnostic_count = Diagnostic.all_objects.count()

        result = self.call("--apply")

        self.assertEqual(result, "2 generated diagnostics restored, 0 overridden for year 2024")
        # nothing created or deleted, same ids
        self.assertEqual(Diagnostic.all_objects.count(), diagnostic_count)
        self.assertEqual({d.id for d in diagnostic_generated_qs.all()}, set(before.keys()))
        for diagnostic_generated in diagnostic_generated_qs.all():
            # the value is divided by the number of satellites, like the other appro values
            self.assertEqual(diagnostic_generated.valeur_viandes_volailles_france, Decimal("150"))
            self.assertEqual(diagnostic_generated.valeur_viandes_volailles, Decimal("300"))
            # the computed fields are the same as the groupe's
            self.assertEqual(diagnostic_generated.pourcentage_viandes_volailles_france, 50)
            self.assertEqual(diagnostic_generated.pourcentage_france, 3)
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
        # the groupe's diagnostic is unchanged
        diagnostic_groupe.refresh_from_db()
        self.assertEqual(diagnostic_groupe.valeur_viandes_volailles_france, 300)

        # idempotent
        result = self.call("--apply")
        self.assertEqual(result, "0 generated diagnostics restored, 0 overridden for year 2024")
        self.assertEqual(self.read_backup(), [])

    def test_different_value_is_overridden(self):
        _, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated(generated_value=0)

        result = self.call("--apply")

        self.assertEqual(result, "0 generated diagnostics restored, 2 overridden for year 2024")
        for diagnostic_generated in diagnostic_generated_qs:
            self.assertEqual(diagnostic_generated.valeur_viandes_volailles_france, Decimal("150"))
        rows = self.read_backup()
        self.assertEqual({row["action"] for row in rows}, {"overridden"})
        self.assertEqual({Decimal(row["previous_valeur_viandes_volailles_france"]) for row in rows}, {Decimal("0")})
        self.assertEqual({Decimal(row["new_valeur_viandes_volailles_france"]) for row in rows}, {Decimal("150")})

    def test_same_value_is_left_alone(self):
        self.create_groupe_diagnostic_with_generated(generated_value=150)

        result = self.call("--apply")

        self.assertEqual(result, "0 generated diagnostics restored, 0 overridden for year 2024")
        self.assertEqual(self.read_backup(), [])

    def test_only_the_year(self):
        _, diagnostic_generated_qs = self.create_groupe_diagnostic_with_generated()

        result = self.call("--apply", year=2023)

        self.assertEqual(result, "0 generated diagnostics restored, 0 overridden for year 2023")
        for diagnostic_generated in diagnostic_generated_qs:
            self.assertIsNone(diagnostic_generated.valeur_viandes_volailles_france)

    def test_year_not_supported(self):
        """
        Since 2025, the values are not the same for every satellite
        """
        result = self.call("--apply", year=2025)

        self.assertEqual(result, "Year 2025 not supported (only until 2024)")
