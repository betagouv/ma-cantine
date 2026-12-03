import logging
import requests

from common.api.datagouv.decoupage_administratif import CITY_WITH_ARRONDISSEMENTS, fetch_communes
from common.cache.utils import CACHE_TIMEOUT_7_days, get_or_set_cache

logger = logging.getLogger(__name__)

# ------------------------------------------------------------------------------
# DECOUPAGE ADMINISTRATIF
# API DOCUMENTATION: https://geo.api.gouv.fr/decoupage-administratif

DECOUPAGE_ADMINISTRATIF_API_URL = "https://geo.api.gouv.fr"

# ------------------------------------------------------------------------------
# Caching

CACHE_KEY_PREFIX = "api_decoupage_administratif"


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
