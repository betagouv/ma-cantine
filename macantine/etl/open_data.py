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
    MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_FILE_PATH,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_URL,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_DATASET_ID,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_PATH,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_URL,
)
from api.views.canteen import CanteenOpenDataListView
from api.views.diagnostic_teledeclaration import (
    DiagnosticTeledeclaredOpenDataListView,
    DiagnosticTeledeclaredSiteOpenDataListView,
)
from common.api.datagouv.client import update_dataset_resources
from common.api.datagouv.pat import fetch_pat_name, map_pats_id_name
from common.api.decoupage_administratif import (
    fetch_commune_detail,
    fetch_epci_name,
    map_communes_infos,
    map_epcis_code_name,
)
from data.models.diagnostic_teledeclaration_dates import YEARS_WITH_1TD1SITE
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
            for obj, item in zip(chunk, serializer_class(chunk, many=True).data):
                # no duplicates (on the object's id: the "id" column is not always unique, see 1TD1Site)
                if obj.id in ids:
                    continue
                ids.add(obj.id)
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
    The geo data of the canteens comes from their canteen snapshot (same as the stats of the Observatoire)
    - the codes (city_insee_code, epci, pat_list, department, region) are read from the snapshot
    - the names (_lib columns) are not stored in the snapshot: we look them up from the snapshot's codes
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
        self.geo_names = None

    def get_queryset(self):
        return self.view().get_queryset(self.year)

    def get_geo_names(self):
        """
        Mappings code -> name
        Fetched once (external APIs for the EPCI & PAT), at the first row
        """
        if self.geo_names is None:
            logger.info("Start fetching EPCI & PAT names")
            self.geo_names = {
                "epcis_names": map_epcis_code_name(),
                "pats_names": map_pats_id_name(),
                "department_names": {i.value: i.label for i in Department},
                "region_names": {i.value: i.label for i in Region},
            }
        return self.geo_names

    def transform_row(self, row: dict) -> dict:
        for column in ["teledeclaration_ratio_bio", "teledeclaration_ratio_egalim_hors_bio"]:
            if row[column] is not None:
                row[column] = round(row[column], 4)

        # geo names: from the codes of the canteen snapshot
        geo_names = self.get_geo_names()
        row["canteen_epci_lib"] = fetch_epci_name(row["canteen_epci"], geo_names["epcis_names"])
        pat_id_list = row["canteen_pat_list"].split(",") if row["canteen_pat_list"] else []
        pat_name_list = [fetch_pat_name(pat_id, geo_names["pats_names"]) for pat_id in pat_id_list]
        row["canteen_pat_lib_list"] = ",".join(pat_name for pat_name in pat_name_list if pat_name)
        row["canteen_department_lib"] = format_geo_name(row["canteen_department"], geo_names["department_names"])
        row["canteen_region_lib"] = format_geo_name(row["canteen_region"], geo_names["region_names"])
        return row


class ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(ETL_OPEN_DATA_TELEDECLARATIONS):
    """
    1TD1Site: 1 row per site (same queryset as the stats of the Observatoire)
    Exported alongside ETL_OPEN_DATA_TELEDECLARATIONS (same data.gouv dataset), for the 1TD1Site years only
    It has its own schema:
    - id: the diagnostic's id (unique). teledeclaration_id is shared by the satellites of a groupe
    - canteen_city: the name of the commune, looked up from the city_insee_code of the canteen snapshot
    """

    def __init__(self, year: int):
        if year not in YEARS_WITH_1TD1SITE:
            raise ValueError(f"{year} is not a 1TD1Site year")
        super().__init__(year)
        self.dataset_name = f"campagne_td_{year}_1td1site"
        self.schema = json.load(open(MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_FILE_PATH))
        self.schema_url = MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_URL
        self.columns = [field["name"] for field in self.schema["fields"]]
        self.view = DiagnosticTeledeclaredSiteOpenDataListView
        self.communes_infos = None

    def get_communes_infos(self):
        """
        Mapping city_insee_code -> commune details
        Fetched once (external API), at the first row
        """
        if self.communes_infos is None:
            logger.info("Start fetching communes details")
            self.communes_infos = map_communes_infos()
        return self.communes_infos

    def transform_row(self, row: dict) -> dict:
        row = super().transform_row(row)
        row["canteen_city"] = fetch_commune_detail(row["canteen_city_insee_code"], self.get_communes_infos(), "city")
        return row
