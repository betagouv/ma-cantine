import logging
import json
import requests

from common.api.datagouv.client import DATAGOUV_API_URL, get_dataset_resource
from common.cache.utils import CACHE_TIMEOUT_7_days, get_or_set_cache
from common.utils.utils import normalize_geo_label

logger = logging.getLogger(__name__)

# ------------------------------------------------------------------------------
# DECOUPAGE ADMINISTRATIF
# API DOCUMENTATION: https://geo.api.gouv.fr/decoupage-administratif

DECOUPAGE_ADMINISTRATIF_API_URL = "https://geo.api.gouv.fr"

# DECOUPAGE ADMINISTRATIF (data.gouv.fr)
# URL: https://www.data.gouv.fr/datasets/decoupage-administratif-1
# Note: 1 resource per year & per level (the JSON files of the @etalab/decoupage-administratif package, also used by the API)
# Note: the year is pinned (like the PAT): to update it, change the year & the resource ids (see docs/geo.md)
# Note: for now, only the EPCI come from data.gouv.fr (the other levels still come from the API)

DECOUPAGE_ADMINISTRATIF_DATAGOUV_DATASET_ID = "decoupage-administratif-1"
DECOUPAGE_ADMINISTRATIF_DATAGOUV_YEAR = 2025
DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS = {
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

CACHE_KEY_PREFIX = "api_decoupage_administratif"


def fetch_communes():
    """
    Fields returned: nom, code, codeDepartement, codeRegion, codesPostaux, population
    - missing: siren, codeEpci
    """

    def compute_communes():
        api_url = f"{DECOUPAGE_ADMINISTRATIF_API_URL}/communes?type=arrondissement-municipal,commune-actuelle"
        response = requests.get(api_url, timeout=50)
        response.raise_for_status()
        # order by code
        return sorted(response.json(), key=lambda x: x["code"])

    return get_or_set_cache(f"{CACHE_KEY_PREFIX}_communes", compute_communes, CACHE_TIMEOUT_7_days)


def fetch_communes_with_more_fields(with_arrondissements=True):
    """
    Fields returned: nom, code, codeDepartement, siren, codeEpci, codeRegion, codesPostaux, population
    - missing: department, region
    - missing: arrondissements (132**, 6938*, 751**)
    """

    def compute_communes_with_more_fields():
        api_url = f"{DECOUPAGE_ADMINISTRATIF_API_URL}/communes"
        response = requests.get(api_url, timeout=50)
        response.raise_for_status()
        response_json = response.json()

        if with_arrondissements:
            # we do another query to also get the arrondissements
            communes_json = fetch_communes()
            # keep only the arrondissements
            code_arrondisement_prefix_list = [city["codeArrondissementPrefix"] for city in CITY_WITH_ARRONDISSEMENTS]
            communes_json_arrondissements = [
                commune
                for commune in communes_json
                if any(commune["code"].startswith(prefix) for prefix in code_arrondisement_prefix_list)
            ]
            # set the extra fields
            for index, arrondissement in enumerate(communes_json_arrondissements):
                arrondissement_mapping = next(
                    (
                        city
                        for city in CITY_WITH_ARRONDISSEMENTS
                        if arrondissement["code"].startswith(city["codeArrondissementPrefix"])
                    ),
                    None,
                )
                commune = next(
                    (commune for commune in response_json if commune["code"] == arrondissement_mapping["code"]), None
                )
                if commune:
                    communes_json_arrondissements[index]["siren"] = commune["siren"]
                    communes_json_arrondissements[index]["population"] = None
                    communes_json_arrondissements[index]["codeEpci"] = commune["codeEpci"]
                    # communes_json_arrondissements[index]["codeDepartement"] = commune["codeDepartement"]
                    # communes_json_arrondissements[index]["codeRegion"] = commune["codeRegion"]
            # merge the two lists (arrondissements at the top, similar to fetch_communes)
            response_json = communes_json_arrondissements + response_json

        # order by code
        return sorted(response_json, key=lambda x: x["code"])

    cache_key = f"{CACHE_KEY_PREFIX}_communes_with_more_fields"
    return get_or_set_cache(cache_key, compute_communes_with_more_fields, CACHE_TIMEOUT_7_days)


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
    return get_or_set_cache(cache_key, compute_epcis, CACHE_TIMEOUT_7_days)


def fetch_communes_from_epci(epci):
    """
    Fields returned: nom, code (codeDepartement, siren, codeEpci, codeRegion, codePostaux, population)
    """
    api_url = f"{DECOUPAGE_ADMINISTRATIF_API_URL}/epcis/{epci}/communes?fields=nom,code"
    response = requests.get(api_url, timeout=5)
    response.raise_for_status()
    return response.json()


def fetch_departements():
    """
    Fields returned: nom, code, codeRegion
    """

    def compute_departements():
        api_url = f"{DECOUPAGE_ADMINISTRATIF_API_URL}/departements?zone=metro,drom,com"
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        return response.json()

    return get_or_set_cache(f"{CACHE_KEY_PREFIX}_departements", compute_departements, CACHE_TIMEOUT_7_days)


def fetch_regions():
    """
    Fields returned: nom, code
    """

    def compute_regions():
        api_url = f"{DECOUPAGE_ADMINISTRATIF_API_URL}/regions?zone=metro,drom,com"
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        return response.json()

    return get_or_set_cache(f"{CACHE_KEY_PREFIX}_regions", compute_regions, CACHE_TIMEOUT_7_days)


def map_communes_infos():
    """
    Create a dict that maps cities with their name/postal_code/department/region/epci
    Input: a list of communes. {"nom":"L'Abergement-Clémenciat","code":"01001","codeDepartement":"01","siren":"210100012","codeEpci":"200069193","codeRegion":"84","codesPostaux":["01400"],"population":859}
    Output: a dict with the commune's insee code as pivot. {"01001": {"city": "L'Abergement-Clémenciat", "postal_code_list": ["01400"], "department": "01", "region": "84", "epci": "200069193"}}
    """
    commune_details = {}
    try:
        communes = fetch_communes_with_more_fields()
        for commune in communes:
            commune_details[commune["code"]] = {}
            commune_details[commune["code"]]["city"] = normalize_geo_label(commune.get("nom", None))
            commune_details[commune["code"]]["postal_code_list"] = commune.get("codesPostaux", [])
            commune_details[commune["code"]]["department"] = commune.get("codeDepartement", None)
            commune_details[commune["code"]]["region"] = commune.get("codeRegion", None)
            commune_details[commune["code"]]["epci"] = commune.get("codeEpci", None)
    except requests.exceptions.HTTPError as e:
        logger.info(e)
    return commune_details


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


def fetch_epci_name(code_insee_epci, epcis_names):
    """
    Provide EPCI code for an epci, given its insee code
    """
    if code_insee_epci and code_insee_epci in epcis_names.keys():
        return epcis_names[code_insee_epci]


def mock_fetch_communes(mock, success=True):
    api_url = f"{DECOUPAGE_ADMINISTRATIF_API_URL}/communes?type=arrondissement-municipal,commune-actuelle"
    api_url_with_more_fields = f"{DECOUPAGE_ADMINISTRATIF_API_URL}/communes"
    if success:
        mock.get(api_url, text=json.dumps([]))
        mock.get(
            api_url_with_more_fields,
            text=json.dumps(
                [
                    {
                        "nom": "L\u2019Abergement-de-Varey",  # typographic quote: see normalize_geo_label
                        "code": "01002",
                        "codeDepartement": "01",
                        "siren": "210100020",
                        "codeEpci": "240100883",
                        "codeRegion": "84",
                        "codesPostaux": ["01640"],
                        "population": "267",
                    },
                    {
                        "nom": "Grenoble",
                        "code": "38185",
                        "codeDepartement": "38",
                        "siren": "213801855",
                        "codeEpci": "200040715",
                        "codeRegion": "84",
                        "codesPostaux": ["38000", "38100"],
                        "population": 156389,
                    },
                    {
                        "nom": "Roubaix",
                        "code": "59512",
                        "codeDepartement": "59",
                        "siren": "215905126",
                        "codeEpci": "200093201",
                        "codeRegion": "32",
                        "codesPostaux": ["59100"],
                        "population": 98286,
                    },
                    {
                        "nom": "Montpellier",
                        "code": "34172",
                        "codeDepartement": "34",
                        "siren": "213401722",
                        "codeEpci": "243400017",
                        "codeRegion": "76",
                        "codesPostaux": ["34000"],
                        "population": 290053,
                    },
                ]
            ),
        )
    else:
        mock.get(api_url, text="", status_code=403)
        mock.get(api_url_with_more_fields, text="", status_code=403)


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
