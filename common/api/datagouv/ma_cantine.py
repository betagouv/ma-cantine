from django.conf import settings

# ------------------------------------------------------------------------------
# Ma Cantine
# URL: https://ma-cantine.agriculture.gouv.fr

# Cantines
MA_CANTINE_DATAGOUV_CANTEEN_DATASET_ID = "registre-national-des-cantines"
MA_CANTINE_DATAGOUV_CANTEEN_URL = f"https://www.data.gouv.fr/datasets/{MA_CANTINE_DATAGOUV_CANTEEN_DATASET_ID}"
MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_NAME = "schema_cantines.json"
MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_PATH = (
    f"data/schemas/export_opendata/{MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_NAME}"
)
MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_URL = (
    f"{settings.GITHUB_RAW_BASE_URL}/data/schemas/export_opendata/{MA_CANTINE_DATAGOUV_CANTEEN_SCHEMA_FILE_NAME}"
)

# Teledeclarations
MA_CANTINE_DATAGOUV_TELEDECLARATION_DATASET_ID = "resultats-de-campagnes-de-teledeclaration-des-cantines"
MA_CANTINE_DATAGOUV_TELEDECLARATION_URL = (
    f"https://www.data.gouv.fr/datasets/{MA_CANTINE_DATAGOUV_TELEDECLARATION_DATASET_ID}"
)
MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_NAME = "schema_teledeclarations.json"
MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_PATH = (
    f"data/schemas/export_opendata/{MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_NAME}"
)
MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_URL = f"{settings.GITHUB_RAW_BASE_URL}/data/schemas/export_opendata/{MA_CANTINE_DATAGOUV_TELEDECLARATION_SCHEMA_FILE_NAME}"
# Teledeclarations 1TD1Site (1 row per site): same dataset, with its own schema
MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_FILE_NAME = "schema_teledeclarations_1td1site.json"
MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_FILE_PATH = (
    f"data/schemas/export_opendata/{MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_FILE_NAME}"
)
MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_URL = f"{settings.GITHUB_RAW_BASE_URL}/data/schemas/export_opendata/{MA_CANTINE_DATAGOUV_TELEDECLARATION_1TD1SITE_SCHEMA_FILE_NAME}"
