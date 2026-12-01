from django.test import TestCase

from data.models.diagnostic_teledeclaration_field_groups import (
    TELEDECLARATION_FIELD_GROUPS,
    get_teledeclaration_field_groups,
)


class TeledeclarationFieldGroupsTest(TestCase):
    def test_get_teledeclaration_field_groups(self):
        self.assertEqual(
            get_teledeclaration_field_groups(2025, "APPRO_FAMILIES"),
            TELEDECLARATION_FIELD_GROUPS[2025]["APPRO_FAMILIES"],
        )
        self.assertEqual(
            get_teledeclaration_field_groups("2025", "APPRO_FAMILIES"),
            TELEDECLARATION_FIELD_GROUPS[2025]["APPRO_FAMILIES"],
        )

    def test_get_teledeclaration_field_groups_year_before_first_year(self):
        first_year = min(TELEDECLARATION_FIELD_GROUPS)
        for year in [2019, 2020, "2020"]:
            with self.subTest(year=year):
                self.assertEqual(
                    get_teledeclaration_field_groups(year, "APPRO_LABELS_GROUPS_GROUPS_MAPPING"),
                    TELEDECLARATION_FIELD_GROUPS[first_year]["APPRO_LABELS_GROUPS_GROUPS_MAPPING"],
                )

    def test_get_teledeclaration_field_groups_unknown_year(self):
        for year in [None, max(TELEDECLARATION_FIELD_GROUPS) + 1]:
            with self.subTest(year=year):
                with self.assertRaises(ValueError):
                    get_teledeclaration_field_groups(year, "APPRO_FAMILIES")

    def test_get_teledeclaration_field_groups_unknown_label(self):
        with self.assertRaises(ValueError):
            get_teledeclaration_field_groups(2025, "UNKNOWN")
