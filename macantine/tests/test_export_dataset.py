from unittest import mock

from django.core.management import CommandError, call_command
from django.test import TestCase

from data.models import EventLog
from data.models.diagnostic_teledeclaration_dates import CAMPAIGN_DATES


@mock.patch("macantine.management.commands.export_dataset.export_datasets")
class ExportDatasetCommandTest(TestCase):
    def test_raw_analysis(self, export_datasets_mock):
        call_command("export_dataset", model="Raw", destination="analysis")

        datasets = export_datasets_mock.call_args.args[0]
        self.assertIn("canteens_raw_analysis", datasets)
        self.assertIn("event_logs_raw_analysis", datasets)
        self.assertEqual(
            EventLog.objects.get(category=EventLog.Category.COMMAND, name="export_dataset").status,
            EventLog.Status.SUCCESS,
        )

    def test_canteen_opendata(self, export_datasets_mock):
        call_command("export_dataset", model="Canteen", destination="opendata")

        self.assertEqual(list(export_datasets_mock.call_args.args[0]), ["canteens_opendata"])

    def test_teledeclaration_opendata_historique(self, export_datasets_mock):
        call_command("export_dataset", model="Teledeclaration", destination="opendata", year=2024, mode="historique")

        self.assertEqual(list(export_datasets_mock.call_args.args[0]), ["teledeclarations_2024_opendata"])

    def test_teledeclaration_opendata_1td1site(self, export_datasets_mock):
        call_command("export_dataset", model="Teledeclaration", destination="opendata", year=2024, mode="1td1site")

        self.assertEqual(list(export_datasets_mock.call_args.args[0]), ["teledeclarations_2024_1td1site_opendata"])

    def test_teledeclaration_opendata_1td1site_report_published(self, export_datasets_mock):
        # 2025: report not published yet
        with self.assertRaisesMessage(CommandError, "the report is not published yet"):
            call_command("export_dataset", model="Teledeclaration", destination="opendata", year=2025, mode="1td1site")
        export_datasets_mock.assert_not_called()

        # 2025: report published
        with mock.patch.dict(CAMPAIGN_DATES[2025], {"rapport_parlement_url": "https://example.com/rapport.pdf"}):
            call_command("export_dataset", model="Teledeclaration", destination="opendata", year=2025, mode="1td1site")
        self.assertEqual(list(export_datasets_mock.call_args.args[0]), ["teledeclarations_2025_1td1site_opendata"])

    def test_teledeclaration_opendata_year_and_mode_required(self, export_datasets_mock):
        for options in [{}, {"year": 2024}, {"mode": "historique"}]:
            with self.subTest(options=options):
                with self.assertRaisesMessage(CommandError, "--year & --mode are required"):
                    call_command("export_dataset", model="Teledeclaration", destination="opendata", **options)

        export_datasets_mock.assert_not_called()

    def test_teledeclaration_opendata_year_without_export_fails(self, export_datasets_mock):
        for year, mode in [
            (2025, "historique"),  # from 2025: only the 1TD1Site export
            (2020, "historique"),  # no campaign
            (2023, "1td1site"),  # not a 1TD1Site year
        ]:
            with self.subTest(year=year, mode=mode):
                with self.assertRaisesMessage(CommandError, f"No '{mode}' export for {year}"):
                    call_command(
                        "export_dataset", model="Teledeclaration", destination="opendata", year=year, mode=mode
                    )

        export_datasets_mock.assert_not_called()

    def test_year_and_mode_only_for_teledeclaration(self, export_datasets_mock):
        for options in [{"year": 2024}, {"mode": "historique"}]:
            with self.subTest(options=options):
                with self.assertRaisesMessage(CommandError, "only available for the Teledeclaration model"):
                    call_command("export_dataset", model="Canteen", destination="opendata", **options)

        export_datasets_mock.assert_not_called()

    def test_unknown_combination_fails(self, export_datasets_mock):
        with self.assertRaises(CommandError):
            call_command("export_dataset", model="Canteen", destination="analysis")

        export_datasets_mock.assert_not_called()
        self.assertEqual(
            EventLog.objects.get(category=EventLog.Category.COMMAND, name="export_dataset").status,
            EventLog.Status.FAILURE,
        )
