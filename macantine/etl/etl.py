import logging
from abc import ABC, abstractmethod

from django.core.files.storage import default_storage

from common.api import validata

logger = logging.getLogger(__name__)


class ETL(ABC):
    """
    Interface for the different ETL
    """

    def __init__(self):
        self.dataset_name = ""
        self.schema = None
        self.schema_url = ""
        self.columns = []
        self.view = None

    def validate_file(self, to_validate_path) -> bool:
        """
        Validates a file (already in the storage) against the schema using Validata API.
        """
        with default_storage.open(to_validate_path, "rb") as file:
            validata_response = validata.validate_file_against_schema(file, self.schema_url)
        if "error" in validata_response:
            logger.error(validata_response["error"])
            return False
        report = validata_response["report"]
        if len(report["errors"]) > 0 or report["stats"]["errors"] > 0:
            logger.error(f"The dataset {self.dataset_name} extraction has errors : ")
            logger.error(report["errors"])
            logger.error(report["tasks"])
            return False
        else:
            return True


class TRANSFORMER_LOADER(ETL):
    @abstractmethod
    def transform_dataset(self):
        pass

    @abstractmethod
    def load_dataset(self):
        pass
