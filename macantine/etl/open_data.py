import csv
import json
import os
import shutil
import tempfile
import time
from itertools import batched

from django.core.files.storage import default_storage
from openpyxl import Workbook

from common.api.datagouv.ma_cantine import (
    MA_CANTINE_DATAGOUV_CANTEEN_DATASET_ID,
    MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_PATH,
    MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_URL,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_DATASET_ID,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_PATH,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_URL,
)
from api.views.canteen import CanteenOpenDataListView
from api.views.diagnostic_teledeclaration import DiagnosticTeledeclaredOpenDataListView
from common.api.datagouv.client import update_dataset_resources
from common.api.datagouv.pat import fetch_commune_pat_list, map_pat_list_to_communes_insee_code
from common.api.datagouv.decoupage_administratif import (
    fetch_commune_epci,
    fetch_epci_name,
    map_epci_to_communes_insee_code,
    map_epcis_code_name,
)
from common.api.decoupage_administratif import fetch_commune_detail, map_communes_infos
from data.models.geo import Department, Region
from macantine.etl import etl
from macantine.etl.etl import logger
from macantine.etl.utils import format_geo_name

CHUNK_SIZE = 1000
ROWS_TO_VALIDATE = 1000  # only the first rows are sent to Validata (to avoid sending too big files)
XLSX_SHEET_NAME = "Sheet1"  # same as the files generated with pandas


class OPEN_DATA(etl.TRANSFORMER_LOADER):
    """
    Abstract class for the open data datasets (data.gouv.fr), without pandas: the rows are streamed,
    so the memory usage doesn't depend on the number of rows.
    * Extract & transform: read the rows by chunks (serialized by the view's serializer), format & transform them,
      and write them to temporary csv & xlsx files
    * Load: validate the first rows (Validata), then copy the files to the storage & update data.gouv
    """

    def __init__(self):
        super().__init__()
        self.datagouv_dataset_id = ""
        self.row_count = 0
        self.rows_to_validate = []
        self.tmp_dir = None

    def get_queryset(self):
        return self.view().get_queryset()

    def transform_row(self, row: dict) -> dict:
        """
        Dataset specific transformations (after format_row)
        """
        return row

    def len_dataset(self):
        return self.row_count

    def format_row(self, item: dict) -> dict:
        """
        Schema columns (missing ones are empty), integers & floats
        """
        row = {}
        for field in self.schema["fields"]:
            value = item.get(field["name"])
            if value == "<NA>":
                value = ""
            elif value is not None and field["type"] == "integer":
                value = int(value)
            elif value is not None and field["type"] == "float":
                value = round(value, 4)
            row[field["name"]] = value
        return row

    def get_rows(self):
        """
        The formatted & transformed rows (dicts), read from the database by chunks
        """
        serializer_class = self.view().get_serializer_class()
        ids = set()
        for chunk in batched(self.get_queryset().iterator(chunk_size=CHUNK_SIZE), CHUNK_SIZE):
            for item in serializer_class(chunk, many=True).data:
                # no duplicates
                if item["id"] in ids:
                    continue
                ids.add(item["id"])
                yield self.transform_row(self.format_row(item))

    def extract_dataset(self):
        start = time.time()
        self.row_count = 0
        self.rows_to_validate = []
        self.tmp_dir = tempfile.TemporaryDirectory()

        workbook = Workbook(write_only=True)
        worksheet = workbook.create_sheet(XLSX_SHEET_NAME)
        worksheet.append(self.columns)
        with open(self._tmp_path("csv"), "w", encoding="utf-8", newline="") as csv_file:
            csv_writer = csv.writer(csv_file, lineterminator="\n")
            csv_writer.writerow(self.columns)
            for row in self.get_rows():
                values = list(row.values())
                csv_writer.writerow(values)
                worksheet.append(values)
                if len(self.rows_to_validate) < ROWS_TO_VALIDATE:
                    self.rows_to_validate.append(values)
                self.row_count += 1
        workbook.save(self._tmp_path("xlsx"))

        end = time.time()
        logger.info(f"Time spent on {self.dataset_name} extraction: {end - start:.2f} seconds ({self.row_count} rows)")

    def transform_dataset(self):
        # the rows are formatted & transformed during the extraction (see get_rows)
        pass

    def is_valid(self, filepath) -> bool:
        """
        Only the first rows are sent to Validata (in a csv file, with ";" as separator)
        """
        to_validate_path = f"{filepath}_to_validate.csv"
        with default_storage.open(to_validate_path, "w") as file:
            csv_writer = csv.writer(file, delimiter=";", lineterminator="\n")
            csv_writer.writerow(self.columns)
            csv_writer.writerows(self.rows_to_validate)
        return self.validate_file(to_validate_path)

    def load_dataset(self, datagouv=True):
        filepath = f"open_data/{self.dataset_name}"
        try:
            if not self.is_valid(filepath):
                logger.error(f"The dataset {self.dataset_name} is invalid and therefore will not be exported to s3")
                raise Exception(f"Le dataset {self.dataset_name} est invalide et ne peut pas être exporté.")
            try:
                for extension in ["csv", "xlsx"]:
                    with (
                        open(self._tmp_path(extension), "rb") as tmp_file,
                        default_storage.open(f"{filepath}.{extension}", "wb") as file,
                    ):
                        shutil.copyfileobj(tmp_file, file)
                if datagouv:
                    update_dataset_resources(self.datagouv_dataset_id)
            except Exception as e:
                raise Exception(f"Erreur lors de l'export du dataset {self.dataset_name}") from e
        finally:
            self.tmp_dir.cleanup()

    def _tmp_path(self, extension):
        return os.path.join(self.tmp_dir.name, f"{self.dataset_name}.{extension}")


class ETL_OPEN_DATA_CANTEEN(OPEN_DATA):
    def __init__(self):
        super().__init__()
        self.dataset_name = "registre_cantines"
        self.datagouv_dataset_id = MA_CANTINE_DATAGOUV_CANTEEN_DATASET_ID
        self.schema = json.load(open(MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_PATH))
        self.schema_url = MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_URL
        self.columns = [field["name"] for field in self.schema["fields"]]
        self.view = CanteenOpenDataListView


class ETL_OPEN_DATA_TELEDECLARATIONS(OPEN_DATA):
    """
    The geo data of the canteens is computed from their city_insee_code (not the one of the canteen snapshot)
    TODO: use the geo data of the canteen snapshot for the new TD datasets (we store geo data now)
    """

    def __init__(self, year: int):
        super().__init__()
        self.year = year
        self.dataset_name = f"campagne_td_{year}"
        self.datagouv_dataset_id = MA_CANTINE_DATAGOUV_TELEDECLARATION_DATASET_ID
        self.schema = json.load(open(MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_PATH))
        self.schema_url = MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_URL
        self.columns = [field["name"] for field in self.schema["fields"]]
        self.view = DiagnosticTeledeclaredOpenDataListView
        self.geo_mappings = None

    def get_queryset(self):
        return self.view().get_queryset(self.year)

    def get_geo_mappings(self):
        """
        Fetched once (external APIs), at the first row
        """
        if self.geo_mappings is None:
            logger.info("Start fetching communes details")
            self.geo_mappings = {
                "communes_infos": map_communes_infos(),
                "epcis_names": map_epcis_code_name(),
                "epci_mapping": map_epci_to_communes_insee_code(),
                "pat_mapping": map_pat_list_to_communes_insee_code(),
                "department_names": {i.value: i.label for i in Department},
                "region_names": {i.value: i.label for i in Region},
            }
        return self.geo_mappings

    def transform_row(self, row: dict) -> dict:
        for column in ["teledeclaration_ratio_bio", "teledeclaration_ratio_egalim_hors_bio"]:
            if row[column] is not None:
                row[column] = round(row[column], 4)

        geo_mappings = self.get_geo_mappings()
        city_insee_code = row["canteen_city_insee_code"]
        for geo_detail_type in ["department", "region"]:
            row[f"canteen_{geo_detail_type}"] = fetch_commune_detail(
                city_insee_code, geo_mappings["communes_infos"], geo_detail_type
            )
        row["canteen_epci"] = fetch_commune_epci(city_insee_code, geo_mappings["epci_mapping"])
        row["canteen_epci_lib"] = fetch_epci_name(row["canteen_epci"], geo_mappings["epcis_names"])
        for column, geo_detail_type in [("canteen_pat_list", "id"), ("canteen_pat_lib_list", "lib")]:
            pat_list = fetch_commune_pat_list(city_insee_code, geo_mappings["pat_mapping"], geo_detail_type)
            row[column] = ",".join(pat_list or [])
        row["canteen_department_lib"] = format_geo_name(row["canteen_department"], geo_mappings["department_names"])
        row["canteen_region_lib"] = format_geo_name(row["canteen_region"], geo_mappings["region_names"])
        return row
