"""
The datasets exported by the export_dataset command
"""

import logging
import time

from oauth2_provider.models import get_access_token_model, get_application_model, get_refresh_token_model

from data.models import (
    Canteen,
    Diagnostic,
    EventLog,
    Oauth2ProviderApplicationExtra,
    Partner,
    Purchase,
    User,
    WasteMeasurement,
)
from data.models.diagnostic_teledeclaration_dates import YEARS_WITH_1TD1SITE, is_report_published

from .analysis import ETL_ANALYSIS_RAW
from .open_data import (
    ETL_OPEN_DATA_CANTEEN,
    ETL_OPEN_DATA_TELEDECLARATIONS,
    ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE,
)

logger = logging.getLogger(__name__)


def export_datasets(datasets: dict):
    start = time.time()

    for key, etl in datasets.items():
        logger.info(f"Starting {key} dataset extraction")
        etl.extract_dataset()
        etl.transform_dataset()
        etl.load_dataset()

    end = time.time()
    logger.info(f"Exported {len(datasets)} datasets in {end - start:.2f} seconds")


def get_raw_analysis_datasets():
    """
    The raw datasets for analysis (Metabase, dbt sources)
    """
    return {
        "diagnostics_raw_analysis": ETL_ANALYSIS_RAW("diagnostics_raw", Diagnostic.all_objects.all()),
        "canteens_raw_analysis": ETL_ANALYSIS_RAW("canteens_raw", Canteen.all_objects.all()),
        "purchases_raw_analysis": ETL_ANALYSIS_RAW("purchases_raw", Purchase.all_objects.all()),
        "users_raw_analysis": ETL_ANALYSIS_RAW("users_raw", User.objects.all(), exclude_columns=["password"]),
        "canteen_managers_raw_analysis": ETL_ANALYSIS_RAW(
            "canteen_managers_raw", Canteen.managers.through.objects.all()
        ),
        "waste_measurements_raw_analysis": ETL_ANALYSIS_RAW("waste_measurements_raw", WasteMeasurement.objects.all()),
        "event_logs_raw_analysis": ETL_ANALYSIS_RAW("event_logs_raw", EventLog.objects.all()),
        # partners: never export the contact details (of the person who submitted the partner)
        "partners_raw_analysis": ETL_ANALYSIS_RAW(
            "partners_raw",
            Partner.objects.all(),
            exclude_columns=["contact_name", "contact_email", "contact_message", "contact_phone_number"],
        ),
        # OAuth2 (API): never export secrets & tokens
        "oauth2_applications_raw_analysis": ETL_ANALYSIS_RAW(
            "oauth2_applications_raw", get_application_model().objects.all(), exclude_columns=["client_secret"]
        ),
        "oauth2_applications_extra_raw_analysis": ETL_ANALYSIS_RAW(
            "oauth2_applications_extra_raw", Oauth2ProviderApplicationExtra.objects.all()
        ),
        "oauth2_access_tokens_raw_analysis": ETL_ANALYSIS_RAW(
            "oauth2_access_tokens_raw",
            get_access_token_model().objects.all(),
            exclude_columns=["token", "token_checksum"],
        ),
        "oauth2_refresh_tokens_raw_analysis": ETL_ANALYSIS_RAW(
            "oauth2_refresh_tokens_raw",
            get_refresh_token_model().objects.all(),
            exclude_columns=["token", "token_checksum"],
        ),
    }


# the years with a "historique" export (1 row per teledeclaration). From 2025, only the 1TD1Site export exists
TELEDECLARATION_OPENDATA_HISTORIQUE_YEARS = [2021, 2022, 2023, 2024]
TELEDECLARATION_OPENDATA_MODE_HISTORIQUE = "historique"
TELEDECLARATION_OPENDATA_MODE_1TD1SITE = "1td1site"
TELEDECLARATION_OPENDATA_MODES = [TELEDECLARATION_OPENDATA_MODE_HISTORIQUE, TELEDECLARATION_OPENDATA_MODE_1TD1SITE]


def get_teledeclaration_opendata_datasets(year: int, mode: str):
    """
    The Teledeclaration dataset for opendata (data.gouv.fr), for a year & a mode
    (the mode of the export, not to be confused with the diagnostic's teledeclaration_mode)
    - historique: 1 row per teledeclaration (until 2024)
    - 1td1site: 1 row per site (same data.gouv dataset). From 2025, it is the only export
      only the 1TD1Site years whose report is published (rapport_parlement_url in teledeclaration/<year>/campagne.json)
    """
    if mode == TELEDECLARATION_OPENDATA_MODE_HISTORIQUE:
        if year not in TELEDECLARATION_OPENDATA_HISTORIQUE_YEARS:
            raise ValueError(
                f"No '{mode}' export for {year}. Years: {TELEDECLARATION_OPENDATA_HISTORIQUE_YEARS} "
                f"(from 2025, use the '{TELEDECLARATION_OPENDATA_MODE_1TD1SITE}' mode)"
            )
        return {f"teledeclarations_{year}_opendata": ETL_OPEN_DATA_TELEDECLARATIONS(year)}
    if mode == TELEDECLARATION_OPENDATA_MODE_1TD1SITE:
        if year not in YEARS_WITH_1TD1SITE:
            raise ValueError(f"No '{mode}' export for {year}. Years with 1TD1Site: {YEARS_WITH_1TD1SITE}")
        if not is_report_published(year):
            raise ValueError(
                f"No '{mode}' export for {year}: the report is not published yet "
                f"(rapport_parlement_url in teledeclaration/{year}/campagne.json)"
            )
        return {f"teledeclarations_{year}_1td1site_opendata": ETL_OPEN_DATA_TELEDECLARATIONS_1TD1SITE(year)}
    raise ValueError(f"Unknown mode '{mode}'. Choices: {TELEDECLARATION_OPENDATA_MODES}")


def get_canteen_opendata_datasets():
    """
    The Canteen dataset for opendata (data.gouv.fr)
    """
    return {
        "canteens_opendata": ETL_OPEN_DATA_CANTEEN(),
    }
