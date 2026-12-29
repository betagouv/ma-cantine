from datetime import datetime
from unittest.mock import patch

from django.test import TestCase, override_settings
from freezegun import freeze_time

from data.models.diagnostic_teledeclaration_dates import (
    CAMPAIGN_DATE_FIELDS,
    CAMPAIGN_DATES,
    YEARS_WITH_1TD1SITE,
    get_campaign_dates_config,
    is_in_correction,
    is_in_teledeclaration,
    is_in_teledeclaration_or_correction,
    is_report_published,
)
from data.models.diagnostic_teledeclaration_fields import TELEDECLARATION_YEARS


class TestCampaignDates(TestCase):
    def test_campaign_in_2O25(self):
        with freeze_time("2025-01-06"):  # before campaign
            self.assertFalse(is_in_teledeclaration())
            self.assertFalse(is_in_correction())
            self.assertFalse(is_in_teledeclaration_or_correction())

        with freeze_time("2025-01-07"):  # first day of campaign
            self.assertTrue(is_in_teledeclaration())
            self.assertFalse(is_in_correction())
            self.assertTrue(is_in_teledeclaration_or_correction())

        with freeze_time("2025-03-30"):  # during the campaign
            self.assertTrue(is_in_teledeclaration())
            self.assertFalse(is_in_correction())
            self.assertTrue(is_in_teledeclaration_or_correction())
            # test a diagnostic with the correct year
            self.assertTrue(is_in_teledeclaration(2024))
            self.assertFalse(is_in_correction(2024))
            self.assertTrue(is_in_teledeclaration_or_correction(2024))
            # diagnostic in the future
            self.assertFalse(is_in_teledeclaration(2025))
            self.assertFalse(is_in_correction(2025))
            self.assertFalse(is_in_teledeclaration_or_correction(2025))
            # diagnostic in the past
            self.assertFalse(is_in_teledeclaration(2023))
            self.assertFalse(is_in_correction(2023))
            self.assertFalse(is_in_teledeclaration_or_correction(2023))

        with freeze_time("2025-04-06"):  # last day of campaign
            self.assertTrue(is_in_teledeclaration())
            self.assertFalse(is_in_correction())
            self.assertTrue(is_in_teledeclaration_or_correction())

        with freeze_time("2025-04-07"):  # after campaign (and not yet in correction)
            self.assertFalse(is_in_teledeclaration())
            self.assertFalse(is_in_correction())
            self.assertFalse(is_in_teledeclaration_or_correction())

        with freeze_time("2025-04-20"):  # during the correction campaign
            self.assertFalse(is_in_teledeclaration())
            self.assertTrue(is_in_correction())
            self.assertTrue(is_in_teledeclaration_or_correction())
            # test a diagnostic with the correct year
            self.assertFalse(is_in_teledeclaration(2024))
            self.assertTrue(is_in_correction(2024))
            self.assertTrue(is_in_teledeclaration_or_correction(2024))
            # diagnostic in the future
            self.assertFalse(is_in_teledeclaration(2025))
            self.assertFalse(is_in_correction(2025))
            self.assertFalse(is_in_teledeclaration_or_correction(2025))
            # diagnostic in the past
            self.assertFalse(is_in_teledeclaration(2023))
            self.assertFalse(is_in_correction(2023))
            self.assertFalse(is_in_teledeclaration_or_correction(2023))


class TestYearsWith1Td1Site(TestCase):
    def test_years_with_1td1site_from_campaign_config(self):
        self.assertEqual(YEARS_WITH_1TD1SITE, [2024, 2025, 2026])


class TestIsInTeledeclarationYearOverride(TestCase):
    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2025)
    def test_uses_override_year_campaign_dates(self):
        # 2025 campaign runs in early 2026; without override, now.year - 1 would be 2025 too,
        # but override must select CAMPAIGN_DATES[2025] even if env would force another year.
        with freeze_time("2026-02-15"):
            self.assertTrue(is_in_teledeclaration())
            self.assertTrue(is_in_teledeclaration(2025))
            self.assertFalse(is_in_teledeclaration(2024))

        with freeze_time("2025-12-01"):  # before 2025 campaign start
            self.assertFalse(is_in_teledeclaration())
            self.assertFalse(is_in_teledeclaration(2025))

    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2024)
    def test_override_year_differs_from_calendar_year(self):
        # Frozen in 2026 (calendar campaign year would be 2025), but override forces 2024.
        with freeze_time("2026-02-15"):
            self.assertFalse(is_in_teledeclaration())
            self.assertFalse(is_in_teledeclaration(2025))
            self.assertFalse(is_in_teledeclaration(2024))

        # Still within the 2024 campaign window via override
        with freeze_time("2025-03-30"):
            self.assertTrue(is_in_teledeclaration())
            self.assertTrue(is_in_teledeclaration(2024))
            self.assertFalse(is_in_teledeclaration(2025))

    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2099)
    def test_unknown_override_year_returns_false(self):
        with freeze_time("2026-02-15"):
            self.assertFalse(is_in_teledeclaration())
            self.assertFalse(is_in_teledeclaration(2099))


class TestIsInCorrectionYearOverride(TestCase):
    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2025)
    def test_uses_override_year_campaign_dates(self):
        with freeze_time("2026-04-20"):  # during 2025 correction
            self.assertTrue(is_in_correction())
            self.assertTrue(is_in_correction(2025))
            self.assertFalse(is_in_correction(2024))

        with freeze_time("2026-04-01"):  # before 2025 correction start
            self.assertFalse(is_in_correction())
            self.assertFalse(is_in_correction(2025))

    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2024)
    def test_override_year_differs_from_calendar_year(self):
        # Frozen in 2026 (calendar campaign year would be 2025), but override forces 2024.
        with freeze_time("2026-04-20"):
            self.assertFalse(is_in_correction())
            self.assertFalse(is_in_correction(2025))
            self.assertFalse(is_in_correction(2024))

        # Still within the 2024 correction window via override
        with freeze_time("2025-04-20"):
            self.assertTrue(is_in_correction())
            self.assertTrue(is_in_correction(2024))
            self.assertFalse(is_in_correction(2025))

    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2099)
    def test_unknown_override_year_returns_false(self):
        with freeze_time("2026-04-20"):
            self.assertFalse(is_in_correction())
            self.assertFalse(is_in_correction(2099))

    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2021)
    def test_no_correction_period_returns_false(self):
        # 2021 has no correction dates
        with freeze_time("2022-08-01"):
            self.assertFalse(is_in_correction())
            self.assertFalse(is_in_correction(2021))


class TestCampaignDatesConfig(TestCase):
    def test_every_year_has_a_complete_config(self):
        expected_keys = {
            *CAMPAIGN_DATE_FIELDS,
            "legifrance_url",
            "rapport_parlement_url",
            "teledeclaration_pdf_version",
            "with_1td1site",
        }
        for year in TELEDECLARATION_YEARS:
            with self.subTest(year=year):
                config = get_campaign_dates_config(year)
                self.assertEqual(set(config), expected_keys)
                self.assertIsInstance(config["teledeclaration_start_date"], datetime)
                self.assertIsInstance(config["teledeclaration_end_date"], datetime)
                self.assertIsInstance(config["with_1td1site"], bool)

    def test_dates_are_converted_to_start_and_end_of_day(self):
        config = get_campaign_dates_config(2024)
        self.assertEqual(config["teledeclaration_start_date"].isoformat(), "2025-01-07T00:00:00+01:00")
        self.assertEqual(config["teledeclaration_end_date"].isoformat(), "2025-04-06T23:59:59.999999+02:00")

    @override_settings(
        TELEDECLARATION_START_DATE_OVERRIDE="2020-01-01",
        CORRECTION_END_DATE_OVERRIDE="2020-02-01",
    )
    def test_overrides_only_apply_to_the_latest_year(self):
        latest_year = max(TELEDECLARATION_YEARS)
        config = get_campaign_dates_config(latest_year)
        self.assertEqual(config["teledeclaration_start_date"].isoformat(), "2020-01-01T00:00:00+01:00")
        self.assertEqual(config["correction_end_date"].isoformat(), "2020-02-01T23:59:59.999999+01:00")

        config = get_campaign_dates_config(latest_year - 1)
        self.assertNotEqual(config["teledeclaration_start_date"].year, 2020)
        self.assertNotEqual(config["correction_end_date"].year, 2020)


class TestIsReportPublished(TestCase):
    def test_report_published(self):
        self.assertTrue(is_report_published(2024))
        self.assertTrue(is_report_published("2024"))

    def test_report_not_published(self):
        with patch.dict(CAMPAIGN_DATES[2024], {"rapport_parlement_url": None}):
            self.assertFalse(is_report_published(2024))
        with patch.dict(CAMPAIGN_DATES[2024], {"rapport_parlement_url": ""}):
            self.assertFalse(is_report_published(2024))

    def test_year_without_campaign(self):
        self.assertFalse(is_report_published(2020))
        self.assertFalse(is_report_published(2099))
