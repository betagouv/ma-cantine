import json
import logging

import requests

from common.api.datagouv.client import DATAGOUV_API_URL, get_dataset_resource
from common.cache.utils import CACHE_TIMEOUT_30_days, get_or_set_cache
from common.utils.utils import normalize_geo_label

logger = logging.getLogger(__name__)

# ------------------------------------------------------------------------------
# DECOUPAGE ADMINISTRATIF (data.gouv.fr)
# URL: https://www.data.gouv.fr/datasets/decoupage-administratif-1
# Note: 1 resource per year & per level (the JSON files of the @etalab/decoupage-administratif package, also used by the API)
# Note: the year is pinned (like the PAT): to update it, change the year & the resource ids (see docs/geo.md)
# Note: the communes, departments, regions & EPCI come from data.gouv.fr (not from the geo.api.gouv.fr API anymore)

DECOUPAGE_ADMINISTRATIF_DATAGOUV_DATASET_ID = "decoupage-administratif-1"
DECOUPAGE_ADMINISTRATIF_DATAGOUV_YEAR = 2025
DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS = {
    "regions": "ba17057f-bb3f-4b94-959b-b11e8296371b",  # Données régions 2025
    "departements": "55a1e568-f2c5-4f56-a942-ee7fd347e5f3",  # Données départements 2025
    "communes": "9dc54906-1e5b-4795-bc9f-6d0f537495dc",  # Données communes (...) 2025
    "epci": "4f02ce39-2a91-4a8b-85cb-c6a0f912516b",  # Données EPCI 2025
}

CITY_WITH_ARRONDISSEMENTS = [
    {
        "code": "13055",
        "nom": "Marseille",
        "codeArrondissementPrefix": "132",
    },
    {
        "code": "69123",
        "nom": "Lyon",
        "codeArrondissementPrefix": "6938",
    },
    {
        "code": "75056",
        "nom": "Paris",
        "codeArrondissementPrefix": "751",
    },
]


# ------------------------------------------------------------------------------
# Caching
# Note: the resources are pinned (their files never change): the cache keys contain the resource id, and last 30 days

CACHE_KEY_PREFIX = "api_datagouv_decoupage_administratif"


def fetch_decoupage_administratif_datagouv_resource(level):
    """
    Download the JSON file of a level (e.g. "epci") for the pinned year (see DECOUPAGE_ADMINISTRATIF_DATAGOUV_*)
    """
    resource_id = DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS[level]
    resource = get_dataset_resource(DECOUPAGE_ADMINISTRATIF_DATAGOUV_DATASET_ID, resource_id)
    if not resource or not resource.get("url"):
        raise requests.exceptions.HTTPError(f"Découpage administratif data.gouv.fr resource not found: {resource_id}")
    response = requests.get(resource["url"], timeout=50)
    response.raise_for_status()
    return response.json()


def fetch_communes():
    """
    Communes (current communes & arrondissements of Paris, Lyon & Marseille) of the pinned year, from data.gouv.fr
    (see DECOUPAGE_ADMINISTRATIF_DATAGOUV_*)
    Fields returned: code, nom, codeDepartement, codeRegion, codesPostaux (same names as the API)
    - missing: codeEpci (see map_epci_to_communes_insee_code)
    """

    def compute_communes():
        communes = fetch_decoupage_administratif_datagouv_resource("communes")
        # the file is BIG (8 MB). So we only keep the communes & fields we need (and order by code)
        return sorted(
            [
                {
                    "code": commune["code"],
                    "nom": commune["nom"],
                    "codeDepartement": commune.get("departement"),
                    "codeRegion": commune.get("region"),
                    "codesPostaux": commune.get("codesPostaux", []),
                }
                for commune in communes
                if commune.get("type") in ["commune-actuelle", "arrondissement-municipal"]
            ],
            key=lambda x: x["code"],
        )

    cache_key = f"{CACHE_KEY_PREFIX}_communes_{DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS['communes']}"
    return get_or_set_cache(cache_key, compute_communes, CACHE_TIMEOUT_30_days)


def fetch_departements():
    """
    Departments (metro, DROM & COM) of the pinned year, from data.gouv.fr (see DECOUPAGE_ADMINISTRATIF_DATAGOUV_*)
    Fields returned: code, nom, codeRegion (same names as the API), ordered by code
    """

    def compute_departements():
        departements = fetch_decoupage_administratif_datagouv_resource("departements")
        return sorted(
            [
                {"code": departement["code"], "nom": departement["nom"], "codeRegion": departement.get("region")}
                for departement in departements
            ],
            key=lambda x: x["code"],
        )

    cache_key = f"{CACHE_KEY_PREFIX}_departements_{DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS['departements']}"
    return get_or_set_cache(cache_key, compute_departements, CACHE_TIMEOUT_30_days)


def fetch_regions():
    """
    Regions (metro, DROM & COM) of the pinned year, from data.gouv.fr (see DECOUPAGE_ADMINISTRATIF_DATAGOUV_*)
    Fields returned: code, nom, ordered by code
    """

    def compute_regions():
        regions = fetch_decoupage_administratif_datagouv_resource("regions")
        return sorted([{"code": region["code"], "nom": region["nom"]} for region in regions], key=lambda x: x["code"])

    cache_key = f"{CACHE_KEY_PREFIX}_regions_{DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS['regions']}"
    return get_or_set_cache(cache_key, compute_regions, CACHE_TIMEOUT_30_days)


def fetch_epcis():
    """
    EPCI (à fiscalité propre) of the pinned year, from data.gouv.fr (see DECOUPAGE_ADMINISTRATIF_DATAGOUV_*)
    Fields returned: code, nom, membres (the insee codes of their communes)
    """

    def compute_epcis():
        epcis = fetch_decoupage_administratif_datagouv_resource("epci")
        # the file is BIG (4 MB). So we only keep the fields we need.
        return [
            {
                "code": epci["code"],
                "nom": epci["nom"],
                "membres": [commune["code"] for commune in epci.get("membres", [])],
            }
            for epci in epcis
        ]

    cache_key = f"{CACHE_KEY_PREFIX}_epcis_{DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS['epci']}"
    return get_or_set_cache(cache_key, compute_epcis, CACHE_TIMEOUT_30_days)


def map_communes_infos():
    """
    Create a dict that maps cities with their name/postal_code/department/region/epci
    Input: a list of communes (see fetch_communes) & the EPCI mapping (see map_epci_to_communes_insee_code)
    Output: a dict with the commune's insee code as pivot. {"01001": {"city": "L'Abergement-Clémenciat", "postal_code_list": ["01400"], "department": "01", "region": "84", "epci": "200069193"}}
    """
    commune_details = {}
    try:
        communes = fetch_communes()
        epci_mapping = map_epci_to_communes_insee_code()
        for commune in communes:
            commune_details[commune["code"]] = {}
            commune_details[commune["code"]]["city"] = normalize_geo_label(commune.get("nom", None))
            commune_details[commune["code"]]["postal_code_list"] = commune.get("codesPostaux", [])
            commune_details[commune["code"]]["department"] = commune.get("codeDepartement", None)
            commune_details[commune["code"]]["region"] = commune.get("codeRegion", None)
            commune_details[commune["code"]]["epci"] = fetch_commune_epci(commune["code"], epci_mapping)
    except requests.exceptions.HTTPError as e:
        logger.info(e)
    return commune_details


def fetch_commune_detail(code_insee_commune, commune_details, geo_detail_type):
    """
    Provide EPCI code/ Department code/ Region code for a city, given the insee code of the city
    """
    if (
        code_insee_commune
        and code_insee_commune in commune_details.keys()
        and geo_detail_type in commune_details[code_insee_commune].keys()
    ):
        return commune_details[code_insee_commune][geo_detail_type]


def map_epcis_code_name():
    """
    Create a dict that maps epci with their name
    Input: a list of epcis. {"nom":"CC Faucigny - Glières","code":"200000172","codesDepartements":["74"],"codesRegions":["84"],"population":28363}
    Output: a dict with the epci's code as pivot. {"200000172": "CC Faucigny - Glières"}
    """
    epcis_names = {}
    try:
        epcis = fetch_epcis()
        for epci in epcis:
            epcis_names[epci["code"]] = normalize_geo_label(epci["nom"])
    except requests.exceptions.HTTPError as e:
        logger.info(e)
    return epcis_names


def map_epci_to_communes_insee_code():
    """
    Create a dict that maps communes with their EPCI
    Input: a list of epcis, with their member communes (see fetch_epcis)
    Output: a dict with the commune's insee code as pivot. {"38185": "200040715"}
    Note: a commune belongs to at most 1 EPCI (some communes don't belong to any EPCI)
    Note: the arrondissements of Paris, Lyon & Marseille are not members: see fetch_commune_epci
    """
    epci_mapping = {}
    try:
        epcis = fetch_epcis()
        for epci in epcis:
            for city_insee_code in epci["membres"]:
                epci_mapping[city_insee_code] = epci["code"]
    except requests.exceptions.HTTPError as e:
        logger.info(e)
    return epci_mapping


def fetch_commune_epci(code_insee_commune, epci_mapping):
    """
    Provide the EPCI code of a city, given the insee code of the city (see map_epci_to_communes_insee_code)
    The arrondissements of Paris, Lyon & Marseille get the EPCI of their city
    """
    if not code_insee_commune:
        return None
    if code_insee_commune in epci_mapping:
        return epci_mapping[code_insee_commune]
    for city in CITY_WITH_ARRONDISSEMENTS:
        if code_insee_commune.startswith(city["codeArrondissementPrefix"]):
            return epci_mapping.get(city["code"])
    return None


def fetch_epci_name(code_insee_epci, epcis_names):
    """
    Provide EPCI code for an epci, given its insee code
    """
    if code_insee_epci and code_insee_epci in epcis_names.keys():
        return epcis_names[code_insee_epci]


DECOUPAGE_ADMINISTRATIF_DATAGOUV_COMMUNES_URL_MOCK = (
    "https://unpkg.com/@etalab/decoupage-administratif@5.3.0/data/communes.json"
)


def mock_fetch_communes(mock, success=True):
    resource_id = DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS["communes"]
    mock.get(
        f"{DATAGOUV_API_URL}/datasets/{DECOUPAGE_ADMINISTRATIF_DATAGOUV_DATASET_ID}/resources/{resource_id}",
        text=json.dumps(
            {"id": resource_id, "title": "Données communes", "url": DECOUPAGE_ADMINISTRATIF_DATAGOUV_COMMUNES_URL_MOCK}
        ),
        status_code=200,
    )
    if success:
        mock.get(
            DECOUPAGE_ADMINISTRATIF_DATAGOUV_COMMUNES_URL_MOCK,
            text=json.dumps(
                [
                    {
                        "code": "01002",
                        "nom": "L\u2019Abergement-de-Varey",  # typographic quote: see normalize_geo_label
                        "type": "commune-actuelle",
                        "departement": "01",
                        "region": "84",
                        "codesPostaux": ["01640"],
                        "siren": "210100020",
                        "population": 267,
                    },
                    {
                        "code": "01015",
                        "nom": "Arbignieu",
                        "type": "commune-deleguee",  # not kept (only current communes & arrondissements)
                        "chefLieu": "01015",
                    },
                    {
                        "code": "34172",
                        "nom": "Montpellier",
                        "type": "commune-actuelle",
                        "departement": "34",
                        "region": "76",
                        "codesPostaux": ["34000"],
                        "siren": "213401722",
                        "population": 290053,
                    },
                    {
                        "code": "38185",
                        "nom": "Grenoble",
                        "type": "commune-actuelle",
                        "departement": "38",
                        "region": "84",
                        "codesPostaux": ["38000", "38100"],
                        "siren": "213801855",
                        "population": 156389,
                    },
                    {
                        "code": "59512",
                        "nom": "Roubaix",
                        "type": "commune-actuelle",
                        "departement": "59",
                        "region": "32",
                        "codesPostaux": ["59100"],
                        "siren": "215905126",
                        "population": 98286,
                    },
                    {
                        "code": "75115",
                        "nom": "Paris 15e Arrondissement",
                        "type": "arrondissement-municipal",
                        "commune": "75056",
                        "departement": "75",
                        "region": "11",
                        "codesPostaux": ["75015"],
                        "population": 227746,
                    },
                ]
            ),
        )
    else:
        mock.get(DECOUPAGE_ADMINISTRATIF_DATAGOUV_COMMUNES_URL_MOCK, text="", status_code=403)


DECOUPAGE_ADMINISTRATIF_DATAGOUV_EPCI_URL_MOCK = (
    "https://unpkg.com/@etalab/decoupage-administratif@5.3.0/data/epci.json"
)


def mock_fetch_epcis(mock, success=True):
    resource_id = DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS["epci"]
    mock.get(
        f"{DATAGOUV_API_URL}/datasets/{DECOUPAGE_ADMINISTRATIF_DATAGOUV_DATASET_ID}/resources/{resource_id}",
        text=json.dumps(
            {"id": resource_id, "title": "Données EPCI 2025", "url": DECOUPAGE_ADMINISTRATIF_DATAGOUV_EPCI_URL_MOCK}
        ),
        status_code=200,
    )
    if success:
        mock.get(
            DECOUPAGE_ADMINISTRATIF_DATAGOUV_EPCI_URL_MOCK,
            text=json.dumps(
                [
                    {"code": "200000172", "nom": "CC Faucigny - Glières", "type": "CC", "membres": []},
                    {
                        "code": "200040715",
                        "nom": "Grenoble-Alpes-Métropole",
                        "type": "METRO",
                        "membres": [{"code": "38185", "nom": "Grenoble"}],
                    },
                    {
                        "code": "200054781",
                        "nom": "Métropole du Grand Paris",
                        "type": "METRO",
                        "membres": [{"code": "75056", "nom": "Paris"}],
                    },
                    {
                        "code": "200093201",
                        "nom": "Métropole Européenne de Lille",
                        "type": "METRO",
                        "membres": [{"code": "59512", "nom": "Roubaix"}],
                    },
                    {
                        "code": "240100883",
                        "nom": "CC de la Plaine de l'Ain",
                        "type": "CC",
                        "membres": [{"code": "01002", "nom": "L'Abergement-de-Varey"}],
                    },
                    # trailing space: see normalize_geo_label
                    {
                        "code": "243400017",
                        "nom": "Montpellier Méditerranée Métropole ",
                        "type": "METRO",
                        "membres": [{"code": "34172", "nom": "Montpellier"}],
                    },
                ]
            ),
        )
    else:
        mock.get(DECOUPAGE_ADMINISTRATIF_DATAGOUV_EPCI_URL_MOCK, text="", status_code=403)


DECOUPAGE_ADMINISTRATIF_DATAGOUV_DEPARTEMENTS_URL_MOCK = (
    "https://unpkg.com/@etalab/decoupage-administratif@5.3.0/data/departements.json"
)


def mock_fetch_departements(mock, success=True):
    resource_id = DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS["departements"]
    mock.get(
        f"{DATAGOUV_API_URL}/datasets/{DECOUPAGE_ADMINISTRATIF_DATAGOUV_DATASET_ID}/resources/{resource_id}",
        text=json.dumps(
            {
                "id": resource_id,
                "title": "Données départements 2025",
                "url": DECOUPAGE_ADMINISTRATIF_DATAGOUV_DEPARTEMENTS_URL_MOCK,
            }
        ),
        status_code=200,
    )
    if success:
        mock.get(
            DECOUPAGE_ADMINISTRATIF_DATAGOUV_DEPARTEMENTS_URL_MOCK,
            text=json.dumps(
                [
                    {"code": "01", "region": "84", "chefLieu": "01053", "nom": "Ain", "zone": "metro"},
                    {
                        "code": "975",
                        "region": "975",
                        "chefLieu": "97502",
                        "nom": "Saint-Pierre-et-Miquelon",
                        "zone": "com",
                    },
                    {"code": "2A", "region": "94", "chefLieu": "2A004", "nom": "Corse-du-Sud", "zone": "metro"},
                    {"code": "974", "region": "04", "chefLieu": "97411", "nom": "La Réunion", "zone": "drom"},
                ]
            ),
        )
    else:
        mock.get(DECOUPAGE_ADMINISTRATIF_DATAGOUV_DEPARTEMENTS_URL_MOCK, text="", status_code=403)


DECOUPAGE_ADMINISTRATIF_DATAGOUV_REGIONS_URL_MOCK = (
    "https://unpkg.com/@etalab/decoupage-administratif@5.3.0/data/regions.json"
)


def mock_fetch_regions(mock, success=True):
    resource_id = DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS["regions"]
    mock.get(
        f"{DATAGOUV_API_URL}/datasets/{DECOUPAGE_ADMINISTRATIF_DATAGOUV_DATASET_ID}/resources/{resource_id}",
        text=json.dumps(
            {
                "id": resource_id,
                "title": "Données régions 2025",
                "url": DECOUPAGE_ADMINISTRATIF_DATAGOUV_REGIONS_URL_MOCK,
            }
        ),
        status_code=200,
    )
    if success:
        mock.get(
            DECOUPAGE_ADMINISTRATIF_DATAGOUV_REGIONS_URL_MOCK,
            text=json.dumps(
                [
                    {"code": "11", "chefLieu": "75056", "nom": "Île-de-France", "zone": "metro"},
                    {"code": "01", "chefLieu": "97105", "nom": "Guadeloupe", "zone": "drom"},
                    {"code": "975", "chefLieu": "97502", "nom": "Saint-Pierre-et-Miquelon", "zone": "com"},
                ]
            ),
        )
    else:
        mock.get(DECOUPAGE_ADMINISTRATIF_DATAGOUV_REGIONS_URL_MOCK, text="", status_code=403)
