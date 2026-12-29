import csv
import json
import os
from decimal import Decimal

from unittest.mock import patch

import openpyxl
import requests_mock
from django.core.files.storage import default_storage
from django.core.management import call_command
from django.test import TestCase
from freezegun import freeze_time

from common.api.datagouv.pat import mock_get_pat_csv, mock_get_pat_dataset_resource
from common.api.decoupage_administratif import mock_fetch_communes, mock_fetch_epcis
from common.api.datagouv.client import update_dataset_resources
from common.api.validata import VALIDATA_PROD_API_URL, mock_post_validate_file_against_schema
from common.tests.utils import date_in_campaign
from data.factories import CanteenFactory, DiagnosticFactory
from data.models import Canteen, Diagnostic
from data.models.diagnostic_teledeclaration_dates import CAMPAIGN_DATES
from macantine.etl.open_data import (
    ETL_OPEN_DATA_CANTEEN,
    ETL_OPEN_DATA_TELEDECLARATIONS,
    ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE,
)
from macantine.tests.test_etl_common import setUpTestData as ETLCommonSetUpTestData
from macantine.utils import TELEDECLARATION_CURRENT_VERSION


@requests_mock.Mocker()
class CanteenETLOpenDataTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        ETLCommonSetUpTestData(cls)

    def test_canteen_extract(self, mock):
        self.assertEqual(Canteen.all_objects.count(), 7)
        self.assertEqual(Canteen.objects.count(), 6)  # 1 is deleted

        etl = ETL_OPEN_DATA_CANTEEN()

        self.assertEqual(etl.len_dataset(), 0)  # before extraction

        rows = list(etl.get_rows())
        etl.extract_dataset()

        self.assertEqual(len(rows), 4)  # 1 is deleted, 2 are private (armee & groupe)
        self.assertEqual(etl.len_dataset(), 4)
        self.assertEqual(rows[0]["id"], self.canteen_site_earlier.id)  # Order by created date ascending

    def test_canteen_transform(self, mock):
        schema = json.load(open("data/schemas/export_opendata/schema_cantines.json"))
        schema_cols = [i["name"] for i in schema["fields"]]

        etl = ETL_OPEN_DATA_CANTEEN()
        rows = {row["id"]: row for row in etl.get_rows()}

        # Check the schema matching
        for row in rows.values():
            self.assertEqual(list(row.keys()), schema_cols)

        canteen_site = rows[self.canteen_site.id]
        self.assertEqual(canteen_site["epci"], "200040715")
        self.assertEqual(canteen_site["epci_lib"], "Grenoble-Alpes-Métropole")
        self.assertEqual(canteen_site["pat_list"], "1294,1295")
        self.assertEqual(
            canteen_site["pat_lib_list"],
            "PAT du Département de l'Isère,Projet Alimentaire inter Territorial de la Grande région grenobloise",
        )
        self.assertEqual(canteen_site["department"], "38")
        self.assertEqual(canteen_site["department_lib"], "Isère")
        self.assertEqual(canteen_site["region"], "84")
        self.assertEqual(canteen_site["region_lib"], "Auvergne-Rhône-Alpes")
        self.assertEqual(canteen_site["management_type"], "direct")
        self.assertEqual(canteen_site["production_type"], "site")
        self.assertEqual(canteen_site["economic_model"], "public")
        self.assertEqual(canteen_site["sector_list"], "Hôpitaux,Crèche")
        self.assertIsNone(canteen_site["line_ministry"])
        self.assertTrue(canteen_site["declaration_donnees_2022"])
        # report not published yet: empty
        self.assertIsNone(canteen_site["declaration_donnees_2025"])
        self.assertIsNone(canteen_site["declaration_donnees_2026"])
        self.assertTrue(canteen_site["active_on_ma_cantine"])

        canteen_site_without_manager = rows[self.canteen_site_without_manager.id]
        self.assertFalse(canteen_site_without_manager["active_on_ma_cantine"])

        canteen_site_earlier = rows[self.canteen_site_earlier.id]
        self.assertEqual(canteen_site_earlier["sector_list"], "Supérieur et Universitaire")
        self.assertEqual(canteen_site_earlier["line_ministry"], "Enseignement supérieur et Recherche")
        self.assertTrue(canteen_site_earlier["active_on_ma_cantine"])

        canteen_satellite = rows[self.canteen_satellite.id]
        self.assertEqual(canteen_satellite["groupe_id"], self.canteen_groupe.id)

    def test_canteen_transform_declaration_donnees_report_published(self, mock):
        """
        declaration_donnees_YEAR: empty until the year's report is published (rapport_parlement_url)
        """
        Canteen.objects.filter(id=self.canteen_site.id).update(
            declaration_donnees_2024=True, declaration_donnees_2025=True
        )

        # 2024: report published / 2025: not yet
        rows = {row["id"]: row for row in ETL_OPEN_DATA_CANTEEN().get_rows()}
        self.assertTrue(rows[self.canteen_site.id]["declaration_donnees_2024"])
        self.assertIsNone(rows[self.canteen_site.id]["declaration_donnees_2025"])

        # 2025: report published
        with patch.dict(CAMPAIGN_DATES[2025], {"rapport_parlement_url": "https://example.com/rapport.pdf"}):
            rows = {row["id"]: row for row in ETL_OPEN_DATA_CANTEEN().get_rows()}
        self.assertTrue(rows[self.canteen_site.id]["declaration_donnees_2025"])
        self.assertIsNone(rows[self.canteen_site.id]["declaration_donnees_2026"])

    def test_canteen_load_dataset(self, mock):
        mock_post_validate_file_against_schema(mock)
        schema = json.load(open("data/schemas/export_opendata/schema_cantines.json"))
        schema_cols = [i["name"] for i in schema["fields"]]
        # special characters: csv separators, quotes & line break
        Canteen.objects.filter(id=self.canteen_site.id).update(name='a name, with "quotes" ; and a\nline break')

        etl = ETL_OPEN_DATA_CANTEEN()
        etl.dataset_name += "_test"  # Avoid interferring with other files
        etl.extract_dataset()
        etl.load_dataset()

        with default_storage.open(f"open_data/{etl.dataset_name}.csv", "r") as csv_file:
            csv_rows = list(csv.reader(csv_file))
        self.assertEqual(csv_rows[0], schema_cols)
        self.assertEqual(len(csv_rows), 1 + 4)
        csv_canteen_site = next(row for row in csv_rows if row[0] == str(self.canteen_site.id))
        self.assertEqual(csv_canteen_site[1], 'a name, with "quotes" ; and a\nline break')
        self.assertEqual(csv_canteen_site[schema_cols.index("line_ministry")], "")  # None
        self.assertEqual(csv_canteen_site[schema_cols.index("active_on_ma_cantine")], "True")

        with default_storage.open(f"open_data/{etl.dataset_name}.xlsx", "rb") as xlsx_file:
            xlsx_rows = list(openpyxl.load_workbook(xlsx_file).active.iter_rows(values_only=True))
        self.assertEqual(list(xlsx_rows[0]), schema_cols)
        self.assertEqual(len(xlsx_rows), 1 + 4)
        xlsx_canteen_site = next(row for row in xlsx_rows if row[0] == self.canteen_site.id)
        self.assertEqual(xlsx_canteen_site[1], 'a name, with "quotes" ; and a\nline break')
        self.assertIsNone(xlsx_canteen_site[schema_cols.index("line_ministry")])
        self.assertIs(xlsx_canteen_site[schema_cols.index("active_on_ma_cantine")], True)

        # only the first rows are validated
        self.assertTrue(default_storage.exists(f"open_data/{etl.dataset_name}_to_validate.csv"))

        # Cleaning files
        for file_suffix in [".csv", ".xlsx", "_to_validate.csv"]:
            default_storage.delete(f"open_data/{etl.dataset_name}{file_suffix}")

    def test_canteen_load_dataset_invalid(self, mock):
        mock.post(VALIDATA_PROD_API_URL, json={"error": "invalid"}, status_code=200)

        etl = ETL_OPEN_DATA_CANTEEN()
        etl.dataset_name += "_test_invalid"  # Avoid interferring with other files
        etl.extract_dataset()

        with self.assertRaises(Exception):
            etl.load_dataset()
        # the files are not exported
        self.assertFalse(default_storage.exists(f"open_data/{etl.dataset_name}.csv"))
        self.assertFalse(default_storage.exists(f"open_data/{etl.dataset_name}.xlsx"))
        default_storage.delete(f"open_data/{etl.dataset_name}_to_validate.csv")


@requests_mock.Mocker()
class TeledeclarationETLOpenDataTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        ETLCommonSetUpTestData(cls, with_diagnostics=True)

    def mock_geo_apis(self, mock):
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

    def test_teledeclaration_extract(self, mock):
        self.mock_geo_apis(mock)

        # 2022: 3 teledeclarations (1 groupe) (TODO after 1TD1Site: remove groupe and split data by satellite)
        etl_td_2022 = ETL_OPEN_DATA_TELEDECLARATIONS(2022)
        rows_2022 = list(etl_td_2022.get_rows())
        etl_td_2022.extract_dataset()

        self.assertEqual(Diagnostic.objects.filter(year=2022).count(), 3)
        self.assertEqual(Diagnostic.objects.filter(year=2022).teledeclared().count(), 3)
        self.assertEqual(etl_td_2022.len_dataset(), 3)
        self.assertEqual(
            rows_2022[0]["id"], self.canteen_site_earlier_diagnostic_2022.teledeclaration_id
        )  # Order by teledeclaration created date ascending

        # 2023: 2 teledeclarations (1 groupe, 1 is cancelled, 1 is hidden (armee))
        etl_td_2023 = ETL_OPEN_DATA_TELEDECLARATIONS(2023)
        etl_td_2023.extract_dataset()

        self.assertEqual(Diagnostic.objects.filter(year=2023).count(), 3)
        self.assertEqual(Diagnostic.objects.filter(year=2023).teledeclared().count(), 2)
        self.assertEqual(etl_td_2023.len_dataset(), 1)

        # 2024: 3 teledeclarations
        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS(2024)
        etl_td_2024.extract_dataset()

        self.assertEqual(Diagnostic.objects.filter(year=2024).count(), 3)
        self.assertEqual(Diagnostic.objects.filter(year=2024).teledeclared().count(), 3)
        self.assertEqual(etl_td_2024.len_dataset(), 3)

        # 2025: 1 teledeclaration (1 groupe) (TODO after 1TD1Site: remove groupe and split data by satellite)
        etl_td_2025 = ETL_OPEN_DATA_TELEDECLARATIONS(2025)
        etl_td_2025.extract_dataset()

        self.assertEqual(Diagnostic.objects.filter(year=2025).count(), 1)
        self.assertEqual(Diagnostic.objects.filter(year=2025).teledeclared().count(), 1)
        self.assertEqual(etl_td_2025.len_dataset(), 1)

    def test_teledeclaration_transform(self, mock):
        self.mock_geo_apis(mock)

        schema = json.load(open("data/schemas/export_opendata/schema_teledeclarations.json"))
        schema_cols = [i["name"] for i in schema["fields"]]

        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS(2024)
        rows = {row["canteen_id"]: row for row in etl_td_2024.get_rows()}

        # Check the schema matching
        for row in rows.values():
            self.assertEqual(list(row.keys()), schema_cols)
        self.assertEqual(len(rows), 3)

        canteen_site_earlier_diagnostic_2024 = rows[self.canteen_site_earlier.id]
        self.assertEqual(canteen_site_earlier_diagnostic_2024["canteen_sector_list"], "Supérieur et Universitaire")
        self.assertEqual(
            canteen_site_earlier_diagnostic_2024["canteen_line_ministry"], "Enseignement supérieur et Recherche"
        )

        canteen_site_diagnostic_2024 = rows[self.canteen_site.id]
        self.assertEqual(canteen_site_diagnostic_2024["id"], self.canteen_site_diagnostic_2024.teledeclaration_id)
        self.assertEqual(canteen_site_diagnostic_2024["year"], 2024)
        self.assertEqual(canteen_site_diagnostic_2024["version"], str(TELEDECLARATION_CURRENT_VERSION))
        self.assertEqual(canteen_site_diagnostic_2024["applicant_id"], self.canteen_site_manager_1.id)
        self.assertEqual(canteen_site_diagnostic_2024["canteen_id"], self.canteen_site.id)
        self.assertEqual(canteen_site_diagnostic_2024["canteen_siret"], self.canteen_site.siret)
        self.assertEqual(canteen_site_diagnostic_2024["canteen_name"], self.canteen_site.name)
        self.assertEqual(canteen_site_diagnostic_2024["canteen_production_type"], "site")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_management_type"], "direct")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_economic_model"], "public")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_central_kitchen_siret"], None)
        self.assertEqual(canteen_site_diagnostic_2024["canteen_epci"], "200040715")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_epci_lib"], "Grenoble-Alpes-Métropole")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_pat_list"], "1294,1295")
        self.assertEqual(
            canteen_site_diagnostic_2024["canteen_pat_lib_list"],
            "PAT du Département de l'Isère,Projet Alimentaire inter Territorial de la Grande région grenobloise",
        )
        self.assertEqual(canteen_site_diagnostic_2024["canteen_department"], "38")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_department_lib"], "Isère")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_region"], "84")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_region_lib"], "Auvergne-Rhône-Alpes")
        self.assertEqual(canteen_site_diagnostic_2024["canteen_sector_list"], "Hôpitaux,Crèche")
        self.assertIsNone(canteen_site_diagnostic_2024["canteen_line_ministry"])
        self.assertEqual(canteen_site_diagnostic_2024["teledeclaration_ratio_bio"], Decimal("0.4"))
        self.assertEqual(canteen_site_diagnostic_2024["teledeclaration_ratio_egalim_hors_bio"], Decimal("0.3"))

    def test_teledeclaration_transform_geo_from_canteen_snapshot(self, mock):
        """
        The geo columns follow the canteen snapshot (codes, and names looked up from these codes),
        not the canteen's current geo data
        """
        self.mock_geo_apis(mock)
        # the canteen moved since its teledeclaration
        Canteen.objects.filter(id=self.canteen_site.id).update(
            city_insee_code="34172",
            epci="243400017",
            epci_lib="Montpellier Méditerranée Métropole",
            pat_list=["1554"],
            pat_lib_list=["PAT de Montpellier Méditerranée Métropole"],
            department="34",
            department_lib="Hérault",
            region="76",
            region_lib="Occitanie",
        )

        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS(2024)
        rows = {row["canteen_id"]: row for row in etl_td_2024.get_rows()}

        row = rows[self.canteen_site.id]
        self.assertEqual(row["canteen_city_insee_code"], "38185")
        self.assertEqual(row["canteen_epci"], "200040715")
        self.assertEqual(row["canteen_epci_lib"], "Grenoble-Alpes-Métropole")
        self.assertEqual(row["canteen_pat_list"], "1294,1295")
        self.assertEqual(
            row["canteen_pat_lib_list"],
            "PAT du Département de l'Isère,Projet Alimentaire inter Territorial de la Grande région grenobloise",
        )
        self.assertEqual(row["canteen_department"], "38")
        self.assertEqual(row["canteen_department_lib"], "Isère")
        self.assertEqual(row["canteen_region"], "84")
        self.assertEqual(row["canteen_region_lib"], "Auvergne-Rhône-Alpes")

    def test_teledeclaration_transform_geo_unknown_codes(self, mock):
        """
        Codes missing or unknown in the canteen snapshot: the names are empty (no error)
        """
        self.mock_geo_apis(mock)
        diagnostic = self.canteen_site_diagnostic_2024
        diagnostic.canteen_snapshot = {
            **diagnostic.canteen_snapshot,
            "epci": "000000000",
            "pat_list": ["1294", "0000"],
            "department": None,
            "region": "00",
        }
        Diagnostic.objects.filter(id=diagnostic.id).update(canteen_snapshot=diagnostic.canteen_snapshot)

        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS(2024)
        rows = {row["canteen_id"]: row for row in etl_td_2024.get_rows()}

        row = rows[self.canteen_site.id]
        self.assertIsNone(row["canteen_epci_lib"])
        self.assertEqual(row["canteen_pat_list"], "1294,0000")
        self.assertEqual(row["canteen_pat_lib_list"], "PAT du Département de l'Isère")
        self.assertIsNone(row["canteen_department_lib"])
        self.assertIsNone(row["canteen_region_lib"])

    def test_teledeclaration_load_dataset(self, mock):
        self.mock_geo_apis(mock)
        mock_post_validate_file_against_schema(mock)
        schema = json.load(open("data/schemas/export_opendata/schema_teledeclarations.json"))
        schema_cols = [i["name"] for i in schema["fields"]]

        for year, expected_row_count in [(2024, 3), (2021, 0)]:  # 2021: empty dataset
            with self.subTest(year=year):
                etl = ETL_OPEN_DATA_TELEDECLARATIONS(year)
                etl.dataset_name += "_test"  # Avoid interferring with other files
                etl.extract_dataset()
                etl.load_dataset()

                with default_storage.open(f"open_data/{etl.dataset_name}.csv", "r") as csv_file:
                    csv_rows = list(csv.reader(csv_file))
                self.assertEqual(csv_rows[0], schema_cols)
                self.assertEqual(len(csv_rows), 1 + expected_row_count)

                with default_storage.open(f"open_data/{etl.dataset_name}.xlsx", "rb") as xlsx_file:
                    xlsx_rows = list(openpyxl.load_workbook(xlsx_file).active.iter_rows(values_only=True))
                self.assertEqual(list(xlsx_rows[0]), schema_cols)
                self.assertEqual(len(xlsx_rows), 1 + expected_row_count)

                if expected_row_count:
                    csv_td = next(
                        row for row in csv_rows if row[0] == str(self.canteen_site_diagnostic_2024.teledeclaration_id)
                    )
                    self.assertEqual(csv_td[schema_cols.index("teledeclaration_ratio_bio")], "0.4000")
                    self.assertEqual(csv_td[schema_cols.index("canteen_department_lib")], "Isère")

                # Cleaning files
                for file_suffix in [".csv", ".xlsx", "_to_validate.csv"]:
                    default_storage.delete(f"open_data/{etl.dataset_name}{file_suffix}")

    @freeze_time(date_in_campaign(2022))
    def test_update_ressource(self, mock):
        dataset_id = "expected_dataset_id"
        api_key = "expected_api_key"
        os.environ["DATAGOUV_API_KEY"] = api_key
        expected_header = {"X-API-KEY": api_key}
        resource_id = "expected_resource_id"

        mock.get(
            f"https://www.data.gouv.fr/api/1/datasets/{dataset_id}",
            headers=expected_header,
            json={
                "message": "The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again. You have requested this URI [/api/1/datasets/6482def590d4cf8cea/] but did you mean /api/1/datasets/schemas/ or /api/1/datasets/<dataset:dataset>/featured/ or /api/1/datasets/<dataset:dataset>/resources/<uuid:rid>/ ?"
            },
            status_code=404,
        )

        os.environ["ENVIRONMENT"] = "prod"

        # 404 error
        number_of_updated_resources = update_dataset_resources(dataset_id)
        self.assertIsNone(number_of_updated_resources)

        mock.get(
            f"https://www.data.gouv.fr/api/1/datasets/{dataset_id}",
            headers=expected_header,
            text=json.dumps(
                {
                    "resources": [
                        {
                            "id": "a_resource_id",
                            "format": "wrong_format",
                            "url": "https://my-url.org/fichier.txt?v=old_date",
                        },
                        {
                            "id": "expected_resource_id",
                            "format": "csv",
                            "url": "https://my-url.org/fichier.csv?v=old_date",
                        },
                    ]
                }
            ),
            status_code=200,
        )
        mock.put(
            f"https://www.data.gouv.fr/api/1/datasets/{dataset_id}/resources/{resource_id}",
            headers=expected_header,
            json={
                "url": "https://cellar-c2.services.clever-cloud.com/ma-cantine-egalim-prod/media/open_data/registre_cantines.xlsx?v=2305140000"
            },
            status_code=200,
        )

        # empty dataset_id
        number_of_updated_resources = update_dataset_resources(dataset_id="")
        self.assertIsNone(
            number_of_updated_resources, "No resource should be updated as the parameter dataset_id is not set"
        )

        # with dataset_id
        number_of_updated_resources = update_dataset_resources(dataset_id)
        self.assertEqual(number_of_updated_resources, 1, "Only the csv resource should be updated")


@requests_mock.Mocker()
class Teledeclaration1Td1SiteETLOpenDataTest(TestCase):
    """
    1TD1Site: 1 row per site (same queryset as the stats of the Observatoire)
    Exported alongside ETL_OPEN_DATA_TELEDECLARATIONS, for the 1TD1Site years only, with its own schema
    """

    @classmethod
    def setUpTestData(cls):
        ETLCommonSetUpTestData(cls, with_diagnostics=True)
        # generate the diagnostics of the satellites
        call_command("teledeclaration_generate_1td1site", year=2025, apply=True)
        call_command("teledeclaration_generate_1td1site", year=2024, apply=True)

    def mock_geo_apis(self, mock):
        mock_fetch_communes(mock)
        mock_fetch_epcis(mock)
        mock_get_pat_dataset_resource(mock)
        mock_get_pat_csv(mock)

    def test_only_for_1td1site_years(self, mock):
        with self.assertRaises(ValueError):
            ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2023)

        self.assertEqual(ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2025).dataset_name, "campagne_td_2025_1td1site")

    def test_teledeclaration_1td1site_extract(self, mock):
        self.mock_geo_apis(mock)
        schema = json.load(open("data/schemas/export_opendata/schema_teledeclarations_1td1site.json"))
        schema_cols = [i["name"] for i in schema["fields"]]
        self.assertIn("teledeclaration_id", schema_cols)
        self.assertIn("canteen_city", schema_cols)

        # 2024: 2 sites + 1 groupe (replaced by the diagnostic generated for its satellite)
        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2024)
        rows_2024 = {row["canteen_id"]: row for row in etl_td_2024.get_rows()}

        for row in rows_2024.values():
            self.assertEqual(list(row.keys()), schema_cols)
        self.assertEqual(
            set(rows_2024.keys()), {self.canteen_site.id, self.canteen_site_earlier.id, self.canteen_satellite.id}
        )
        self.assertEqual(rows_2024[self.canteen_satellite.id]["teledeclaration_mode"], "SITE")
        self.assertEqual(rows_2024[self.canteen_satellite.id]["canteen_production_type"], "site_cooked_elsewhere")
        # id: the diagnostic's id
        self.assertEqual(rows_2024[self.canteen_site.id]["id"], self.canteen_site_diagnostic_2024.id)
        self.assertEqual(
            rows_2024[self.canteen_site.id]["teledeclaration_id"], self.canteen_site_diagnostic_2024.teledeclaration_id
        )

        # 2025: 1 groupe (replaced by the diagnostic generated for its satellite)
        etl_td_2025 = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2025)
        etl_td_2025.extract_dataset()

        self.assertEqual(etl_td_2025.len_dataset(), 1)

        # the existing export is not impacted: 1 row per teledeclaration (the groupe's one), same schema as before
        rows_2025_existing = {row["canteen_id"]: row for row in ETL_OPEN_DATA_TELEDECLARATIONS(2025).get_rows()}
        self.assertEqual(set(rows_2025_existing.keys()), {self.canteen_groupe.id})
        self.assertNotIn("teledeclaration_id", rows_2025_existing[self.canteen_groupe.id])
        self.assertNotIn("canteen_city", rows_2025_existing[self.canteen_groupe.id])

    def test_teledeclaration_1td1site_extract_groupe_with_multiple_satellites(self, mock):
        """
        The diagnostic of a groupe is replaced by the diagnostics generated for its satellites: 1 row per satellite
        These rows have their own id, and share the teledeclaration_id of their groupe's diagnostic
        """
        self.mock_geo_apis(mock)
        groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[self.canteen_groupe_manager])
        satellite_1 = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=groupe)
        satellite_2 = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=groupe)
        with freeze_time(date_in_campaign(2025)):
            groupe_diagnostic = DiagnosticFactory(
                canteen=groupe, year=2025, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE
            )
            groupe_diagnostic.teledeclare(self.canteen_groupe_manager)
        call_command("teledeclaration_generate_1td1site", year=2025, apply=True)

        etl_td_2025 = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2025)
        rows = {row["canteen_id"]: row for row in etl_td_2025.get_rows()}

        # the groupes are not in the dataset, all their satellites are
        self.assertEqual(set(rows.keys()), {self.canteen_satellite.id, satellite_1.id, satellite_2.id})
        # every row has its own id
        self.assertEqual(len({row["id"] for row in rows.values()}), 3)
        for satellite in [satellite_1, satellite_2]:
            generated_diagnostic = Diagnostic.all_objects.get(
                canteen=satellite, year=2025, generated_from_groupe_diagnostic=True
            )
            self.assertEqual(rows[satellite.id]["id"], generated_diagnostic.id)
            self.assertNotEqual(rows[satellite.id]["id"], groupe_diagnostic.id)
            # the rows of the satellites share the teledeclaration id of their groupe's diagnostic
            self.assertEqual(rows[satellite.id]["teledeclaration_id"], groupe_diagnostic.teledeclaration_id)

    def test_teledeclaration_1td1site_extract_invalid_reason(self, mock):
        """
        The diagnostics with an invalid reason are not in the dataset
        """
        self.mock_geo_apis(mock)
        Diagnostic.objects.filter(id=self.canteen_site_diagnostic_2024.id).update(
            invalid_reason_list=[Diagnostic.InvalidReason.VALEUR_TOTALE_VIDE]
        )

        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2024)
        rows = {row["canteen_id"]: row for row in etl_td_2024.get_rows()}

        self.assertEqual(set(rows.keys()), {self.canteen_site_earlier.id, self.canteen_satellite.id})

    def test_teledeclaration_1td1site_transform_ratio_viandes_poissons_egalim(self, mock):
        """
        Same formula as the stats of the Observatoire: an empty value counts as 0, empty if the total is 0
        """
        self.mock_geo_apis(mock)
        # both families filled
        Diagnostic.objects.filter(id=self.canteen_site_diagnostic_2024.id).update(
            valeur_viandes_volailles=600,
            valeur_viandes_volailles_egalim=200,
            valeur_produits_de_la_mer=400,
            valeur_produits_de_la_mer_egalim=100,
        )
        # only 1 family filled
        Diagnostic.objects.filter(id=self.canteen_site_earlier_diagnostic_2024.id).update(
            valeur_viandes_volailles=300,
            valeur_viandes_volailles_egalim=100,
            valeur_produits_de_la_mer=None,
            valeur_produits_de_la_mer_egalim=None,
        )

        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2024)
        rows = {row["canteen_id"]: row for row in etl_td_2024.get_rows()}

        self.assertEqual(rows[self.canteen_site.id]["teledeclaration_ratio_viandes_poissons_egalim"], 0.3)
        self.assertEqual(rows[self.canteen_site_earlier.id]["teledeclaration_ratio_viandes_poissons_egalim"], 0.3333)

        # total = 0: empty
        Diagnostic.objects.filter(id=self.canteen_site_diagnostic_2024.id).update(
            valeur_viandes_volailles=0,
            valeur_viandes_volailles_egalim=0,
            valeur_produits_de_la_mer=0,
            valeur_produits_de_la_mer_egalim=0,
        )
        rows = {row["canteen_id"]: row for row in ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2024).get_rows()}
        self.assertIsNone(rows[self.canteen_site.id]["teledeclaration_ratio_viandes_poissons_egalim"])

    def test_teledeclaration_1td1site_transform_canteen_city(self, mock):
        """
        canteen_city: the name of the commune, looked up from the city_insee_code of the canteen snapshot
        (not the canteen's current one)
        """
        self.mock_geo_apis(mock)
        # the canteen moved since its teledeclaration
        Canteen.objects.filter(id=self.canteen_site.id).update(city_insee_code="34172", city="Montpellier")
        # unknown city_insee_code in a canteen snapshot
        diagnostic = self.canteen_site_earlier_diagnostic_2024
        Diagnostic.objects.filter(id=diagnostic.id).update(
            canteen_snapshot={**diagnostic.canteen_snapshot, "city_insee_code": "00000"}
        )

        etl_td_2024 = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2024)
        rows = {row["canteen_id"]: row for row in etl_td_2024.get_rows()}

        self.assertEqual(rows[self.canteen_site.id]["canteen_city_insee_code"], "38185")
        self.assertEqual(rows[self.canteen_site.id]["canteen_city"], "Grenoble")
        self.assertEqual(rows[self.canteen_site_earlier.id]["canteen_city_insee_code"], "00000")
        self.assertIsNone(rows[self.canteen_site_earlier.id]["canteen_city"])

        # since 2025, the diagnostics generated for the satellites keep the geo data of the satellite
        etl_td_2025 = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2025)
        rows = {row["canteen_id"]: row for row in etl_td_2025.get_rows()}

        self.assertEqual(rows[self.canteen_satellite.id]["canteen_city_insee_code"], "38185")
        self.assertEqual(rows[self.canteen_satellite.id]["canteen_city"], "Grenoble")

    def test_teledeclaration_1td1site_load_dataset(self, mock):
        self.mock_geo_apis(mock)
        mock_post_validate_file_against_schema(mock)
        schema = json.load(open("data/schemas/export_opendata/schema_teledeclarations_1td1site.json"))
        schema_cols = [i["name"] for i in schema["fields"]]

        etl = ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(2024)
        etl.dataset_name += "_test"  # Avoid interferring with other files
        etl.extract_dataset()
        etl.load_dataset()

        with default_storage.open(f"open_data/{etl.dataset_name}.csv", "r") as csv_file:
            csv_rows = list(csv.reader(csv_file))
        self.assertEqual(csv_rows[0], schema_cols)
        self.assertEqual(len(csv_rows), 1 + 3)
        self.assertIn("Grenoble", {csv_row[schema_cols.index("canteen_city")] for csv_row in csv_rows[1:]})

        default_storage.delete(f"open_data/{etl.dataset_name}.csv")
        default_storage.delete(f"open_data/{etl.dataset_name}.xlsx")
        default_storage.delete(f"open_data/{etl.dataset_name}_to_validate.csv")
