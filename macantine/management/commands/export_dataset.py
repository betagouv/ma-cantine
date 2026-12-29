import logging

from django.core.management.base import CommandError

from common.utils.commands import MaCantineBaseCommand
from macantine.etl.datasets import (
    TELEDECLARATION_OPENDATA_MODES,
    export_datasets,
    get_canteen_opendata_datasets,
    get_raw_analysis_datasets,
    get_teledeclaration_opendata_datasets,
)

logger = logging.getLogger(__name__)

# (model, destination) -> function returning the datasets to export
DATASETS = {
    ("Canteen", "opendata"): get_canteen_opendata_datasets,
    ("Teledeclaration", "opendata"): get_teledeclaration_opendata_datasets,
    ("Raw", "analysis"): get_raw_analysis_datasets,
}


class Command(MaCantineBaseCommand):
    """
    Export datasets (see macantine/etl/datasets.py)
    - Canteen (opendata): the canteens, to data.gouv.fr
    - Teledeclaration (opendata): the teledeclarations of a year, to data.gouv.fr (--year & --mode are required)
        - mode historique: 1 row per teledeclaration (until 2024)
        - mode 1td1site: 1 row per site (1TD1Site years whose report is published)
    - Raw (analysis): the raw tables, to the analytics data warehouse (Metabase, dbt sources)

    Usage:
    - python manage.py export_dataset --model Canteen --destination opendata
    - python manage.py export_dataset --model Teledeclaration --destination opendata --year 2024 --mode historique
    - python manage.py export_dataset --model Teledeclaration --destination opendata --year 2024 --mode 1td1site
    - python manage.py export_dataset --model Raw --destination analysis
    """

    help = "Export datasets. 3 choices: Cantines (opendata) ; TD par années (opendata) ; Raw (analysis)"

    def add_arguments(self, parser):
        parser.add_argument(
            "--model",
            dest="model",
            type=str,
            choices=["Canteen", "Teledeclaration", "Raw"],
            required=True,
            help="Choose the model to export",
        )
        parser.add_argument(
            "--destination",
            dest="destination",
            type=str,
            choices=["analysis", "opendata"],
            required=True,
            help="Choose the destination of the export",
        )
        parser.add_argument(
            "--year",
            dest="year",
            type=int,
            help="Teledeclaration only (required): the year to export",
        )
        parser.add_argument(
            "--mode",
            dest="mode",
            type=str,
            choices=TELEDECLARATION_OPENDATA_MODES,
            help="Teledeclaration only (required): the export's mode (not the diagnostic's teledeclaration_mode). "
            "historique: 1 row per teledeclaration ; 1td1site: 1 row per site",
        )

    def handle(self, *args, **options):
        model = options["model"]
        destination = options["destination"]

        get_datasets = DATASETS.get((model, destination))
        if get_datasets is None:
            choices = ", ".join(f"{m} ({d})" for m, d in DATASETS)
            raise CommandError(f"No dataset for {model} ({destination}). Choices: {choices}")

        year = options.get("year")
        mode = options.get("mode")
        if model == "Teledeclaration":
            if year is None or mode is None:
                raise CommandError("--year & --mode are required for the Teledeclaration model")
            try:
                datasets = get_datasets(year, mode)
            except ValueError as e:
                raise CommandError(str(e))
        else:
            if year is not None or mode is not None:
                raise CommandError("--year & --mode are only available for the Teledeclaration model")
            datasets = get_datasets()

        logger.info(f"Start task: export_dataset {model} ({destination})")
        export_datasets(datasets)
