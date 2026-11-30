import csv
import json
import os
import shutil
import tempfile
import time
from io import BytesIO
from itertools import batched

import pandas as pd
from django.core.files.storage import default_storage
from openpyxl import Workbook

import macantine.etl.utils
from common.api.datagouv import (
    MA_CANTINE_DATAGOUV_CANTEEN_DATASET_ID,
    MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_PATH,
    MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_URL,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_DATASET_ID,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_PATH,
    MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_URL,
)
from api.views.canteen import CanteenOpenDataListView
from api.views.diagnostic_teledeclaration import DiagnosticTeledeclaredOpenDataListView
from common.api.datagouv import update_dataset_resources, map_pat_list_to_communes_insee_code, fetch_commune_pat_list
from common.api.decoupage_administratif import (
    fetch_commune_detail,
    fetch_epci_name,
    map_communes_infos,
    map_epcis_code_name,
)
from macantine.etl import etl
from macantine.etl.etl import logger

CHUNK_SIZE = 1000
ROWS_TO_VALIDATE = 1000  # same as ETL.is_valid
XLSX_SHEET_NAME = "Sheet1"  # same as pandas


class OPEN_DATA(etl.TRANSFORMER_LOADER):
    """
    Abstract class implementing the specifity for open data export
    """

    def transform_canteen_geo_data(self, prefix=""):
        """
        Only for (old) TD datasets
        TODO: don't run this on new TD datasets (we store geo data now)
        """
        logger.info("Start fetching communes details")
        if "campagne_td" in self.dataset_name:
            communes_infos = map_communes_infos()
            epcis_names = map_epcis_code_name()
            pat_mapping = map_pat_list_to_communes_insee_code()

            self.df["canteen_department"] = self.df["canteen_city_insee_code"].apply(
                lambda x: fetch_commune_detail(x, communes_infos, "department")
            )
            self.df["canteen_region"] = self.df["canteen_city_insee_code"].apply(
                lambda x: fetch_commune_detail(x, communes_infos, "region")
            )
            self.df["canteen_epci"] = self.df["canteen_city_insee_code"].apply(
                lambda x: fetch_commune_detail(x, communes_infos, "epci")
            )
            self.df["canteen_epci_lib"] = self.df["canteen_epci"].apply(lambda x: fetch_epci_name(x, epcis_names))
            self.df["canteen_pat_list"] = self.df["canteen_city_insee_code"].apply(
                lambda x: ",".join(fetch_commune_pat_list(x, pat_mapping, "id") or [])
            )
            self.df["canteen_pat_lib_list"] = self.df["canteen_city_insee_code"].apply(
                lambda x: ",".join(fetch_commune_pat_list(x, pat_mapping, "lib") or [])
            )

        logger.info("Start filling geo_name")
        self.fill_geo_names(prefix)

    def _clean_dataset(self):
        columns = [i["name"] for i in self.schema["fields"]]

        self.df = self.df.loc[:, ~self.df.columns.duplicated()]

        self.df = self.df.reindex(columns, axis="columns")
        self.df.columns = self.df.columns.str.replace(".", "_")
        self.df = self.df.drop_duplicates(subset=["id"])
        self.df = self.df.reset_index(drop=True)

        for col_int in self.schema["fields"]:
            if col_int["type"] == "integer":
                # Force column o Int64 to maintain an integer column despite the NaN values
                self.df[col_int["name"]] = self.df[col_int["name"]].astype("Int64")
            if col_int["type"] == "float":
                self.df[col_int["name"]] = self.df[col_int["name"]].round(decimals=4)
        self.df = self.df.replace("<NA>", "")

    def _load_data_csv(self, filename):
        df_csv = self.df.copy()
        with default_storage.open(filename + ".csv", "w") as csv_file:
            df_csv.to_csv(
                csv_file,
                sep=",",
                index=False,
                na_rep="",
                encoding="utf_8_sig",
            )

    def _load_data_xlsx(self, filename):
        chunk_size = 1000
        start_row = 0

        # Create an in-memory bytes buffer
        output = BytesIO()

        # Create ExcelWriter with the actual file path
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            dataframe_chunks = [self.df[i : i + chunk_size] for i in range(0, len(self.df), chunk_size)]
            for chunk in dataframe_chunks:
                # Convert datetime to string and create copy to avoid modifications on the original dataframe
                chunk = macantine.etl.utils.datetimes_to_str(chunk.copy())

                # Write chunk to the sheet, accumulating data
                chunk.to_excel(
                    writer,
                    startrow=start_row,
                    index=False,
                    header=True if start_row == 0 else False,
                )
                start_row += len(chunk)  # Update starting row for next chunk

        # Ensure the buffer is ready for reading
        output.seek(0)

        # Save the in-memory bytes buffer to the storage backend
        with default_storage.open(filename + ".xlsx", "wb") as f:
            f.write(output.getvalue())

    def load_dataset(self, datagouv=True):
        filepath = f"open_data/{self.dataset_name}"
        if not self.is_valid(filepath):
            logger.error(f"The dataset {self.dataset_name} is invalid and therefore will not be exported to s3")
            raise Exception(f"Le dataset {self.dataset_name} est invalide et ne peut pas être exporté.")
        try:
            self._load_data_csv(filepath)
            self._load_data_xlsx(filepath)
            if datagouv:
                update_dataset_resources(self.datagouv_dataset_id)
        except Exception as e:
            raise Exception(f"Erreur lors de l'export du dataset {self.dataset_name}") from e


class ETL_OPEN_DATA_CANTEEN(etl.ETL):
    """
    The Canteen dataset for open data (data.gouv.fr), without pandas: the rows are streamed,
    so the memory usage doesn't depend on the number of canteens.
    * Extract & transform: read the canteens by chunks, format each row (schema columns & types),
      and write it to temporary csv & xlsx files
    * Load: validate the first rows (Validata), then copy the files to the storage & update data.gouv
    The files are the same as the ones generated with pandas (see OPEN_DATA), except the xlsx header (not bold).
    """

    def __init__(self):
        super().__init__()
        self.dataset_name = "registre_cantines"
        self.datagouv_dataset_id = MA_CANTINE_DATAGOUV_CANTEEN_DATASET_ID
        self.schema = json.load(open(MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_PATH))
        self.schema_url = MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_URL
        self.columns = [field["name"] for field in self.schema["fields"]]
        self.view = CanteenOpenDataListView
        self.row_count = 0
        self.rows_to_validate = []
        self.tmp_dir = None

    def len_dataset(self):
        return self.row_count

    def get_dataset(self):
        raise NotImplementedError("The rows are streamed to the files: see get_rows()")

    def format_row(self, canteen: dict) -> dict:
        """
        Same rules as OPEN_DATA._clean_dataset: schema columns (missing ones are empty), integers & floats
        """
        row = {}
        for field in self.schema["fields"]:
            value = canteen.get(field["name"])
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
        The formatted rows (dicts), read from the database by chunks
        """
        view = self.view()
        serializer_class = view.get_serializer_class()
        canteen_ids = set()
        for chunk in batched(view.get_queryset().iterator(chunk_size=CHUNK_SIZE), CHUNK_SIZE):
            for canteen in serializer_class(chunk, many=True).data:
                # same as drop_duplicates(subset=["id"]) (pandas)
                if canteen["id"] in canteen_ids:
                    continue
                canteen_ids.add(canteen["id"])
                yield self.format_row(canteen)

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
        # the rows are formatted during the extraction (see format_row)
        pass

    def is_valid(self, filepath) -> bool:
        """
        Same as ETL.is_valid: only the first rows are sent to Validata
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


class ETL_OPEN_DATA_TELEDECLARATIONS(etl.EXTRACTOR, OPEN_DATA):
    def __init__(self, year: int):
        super().__init__()
        self.year = year
        self.dataset_name = f"campagne_td_{year}"
        self.datagouv_dataset_id = MA_CANTINE_DATAGOUV_TELEDECLARATION_DATASET_ID
        self.schema = json.load(open(MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_PATH))
        self.schema_url = MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_URL
        self.view = DiagnosticTeledeclaredOpenDataListView
        self.df = None

    def transform_dataset(self):
        logger.info("TD campagne: Clean dataset...")
        self._clean_dataset()
        logger.info("TD campagne: Format the decimals...")
        self._format_decimals(["teledeclaration_ratio_bio", "teledeclaration_ratio_egalim_hors_bio"])
        logger.info("TD campagne: Fill geo name...")
        self.transform_canteen_geo_data(prefix="canteen_")
        # TODO: self.flatten_central_kitchen_td()
