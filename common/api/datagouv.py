import csv
import json
import logging
import os
from datetime import datetime

import requests
from django.conf import settings

from common.cache.utils import CACHE_TIMEOUT_7_days, get_or_set_cache
from common.utils.utils import normalize_geo_label

logger = logging.getLogger(__name__)

# ------------------------------------------------------------------------------
# DATAGOUV
# URL: https://www.data.gouv.fr
# API DOCUMENTATION: https://www.data.gouv.fr/fr/dataservices/api-catalogue-des-donnees-ouvertes-data-gouv-fr/

DATAGOUV_API_URL = "https://www.data.gouv.fr/api/1"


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


# ------------------------------------------------------------------------------
# PAT (Projets Alimentaires Territoriaux)
# URL: https://france-pat.fr/presentation-de-l-observatoire/
# Note: data updated twice a year
# Note: communes can belong to multiple PATs
# Note: why do we use the ISO-8859-1 csv? because the other one contains even weirder characters like "AgglomÃ©ration"
# Note: this csv is in fact Windows-1252 (e.g. "œ", "’"), but it is served with a "charset=utf-8" header:
# we decode it explicitly as cp1252 (see fetch_pats), otherwise the accented characters become "�"

PAT_DATAGOUV_DATASET_ID = "pat-projets-alimentaires-territoriaux-description"
PAT_DATAGOUV_URL = f"https://www.data.gouv.fr/datasets/{PAT_DATAGOUV_DATASET_ID}"
PAT_DATAGOUV_DATE = "20250710"
# PAT_DATAGOUV_RESOURCE_ID = "c85d08a7-ff12-4d31-bb11-27d37523bc7c"  # 20250710
PAT_DATAGOUV_RESOURCE_ID = "0dc55455-022f-4885-8022-34f612aba59c"  # 20250710 (ISO-8859-1)
# PAT_DATAGOUV_CSV_URL = "https://static.data.gouv.fr/resources/pat-projets-alimentaires-territoriaux-description/20250710-204351/pats-20250710.csv"
PAT_DATAGOUV_CSV_URL = "https://static.data.gouv.fr/resources/pat-projets-alimentaires-territoriaux-description/20250710-204354/pats-20250710-win1252.csv"


# ------------------------------------------------------------------------------
# Caching

CACHE_KEY_PREFIX = "api_datagouv"


def get_dataset(dataset_id):
    try:
        api_url = f"{DATAGOUV_API_URL}/datasets/{dataset_id}"
        api_response = requests.get(api_url)
        api_response.raise_for_status()
        return api_response.json()
    except requests.HTTPError as e:
        logger.error(f"Datagouv dataset get: Error while getting dataset: {dataset_id}")
        logger.exception(e)
    except Exception as e:
        logger.exception(e)


def get_dataset_resource(dataset_id, resource_id):
    try:
        api_url = f"{DATAGOUV_API_URL}/datasets/{dataset_id}/resources/{resource_id}"
        api_response = requests.get(api_url)
        api_response.raise_for_status()
        return api_response.json()
    except requests.HTTPError as e:
        logger.error(
            f"Datagouv dataset resource get: Error while getting dataset resource: {dataset_id} / {resource_id}"
        )
        logger.exception(e)
    except Exception as e:
        logger.exception(e)


def update_dataset_resources(dataset_id):
    """
    Updating the URL of the different resources displayed on data.gouv.fr in order to force their cache reload and display the correct update dates
    Returns: Number of updated resources
    """
    DATAGOUV_API_KEY = os.getenv("DATAGOUV_API_KEY", "")
    DATAGOUV_API_HEADER = {"X-API-KEY": DATAGOUV_API_KEY}

    if not (dataset_id and DATAGOUV_API_KEY):
        logger.warning("Datagouv resource update: API key or dataset id incorrect values")
        return

    try:
        dataset = get_dataset(dataset_id)
        resources = dataset["resources"]
        count_updated_resources = 0
        for resource in resources:
            if resource["format"] in ["xlsx", "csv"]:
                now = datetime.now()
                updated_url = resource["url"].split("?v=")[0] + "?v=" + now.strftime("%Y%m%d%H%M")
                api_url = f"{DATAGOUV_API_URL}/datasets/{dataset_id}/resources/{resource['id']}"
                api_response = requests.put(api_url, headers=DATAGOUV_API_HEADER, json={"url": updated_url})
                api_response.raise_for_status()
                count_updated_resources += 1
        logger.info(f"{count_updated_resources} datagouv's ressources have been updated")
        return count_updated_resources
    except requests.HTTPError as e:
        logger.error(f"Datagouv resource update: Error while updating dataset: {dataset_id}")
        logger.exception(e)
    except Exception as e:
        logger.exception(e)


def fetch_pats():
    """
    Fetch PAT list from data.gouv.fr
    Returns: a list of PATs (filtered on fields used in Ma Cantine)
    """
    FIELDS_TO_KEEP = ["id", "nom_administratif", "communes_code_insee", "lien_vers_la_fiche_pat"]

    def compute_pats():
        api_url = get_dataset_resource(PAT_DATAGOUV_DATASET_ID, PAT_DATAGOUV_RESOURCE_ID)
        api_response = requests.get(api_url["url"])
        api_response.raise_for_status()
        # the server announces utf-8, but the file is Windows-1252 (see the PAT notes above)
        api_response.encoding = "cp1252"
        reader = csv.DictReader(api_response.iter_lines(decode_unicode=True), delimiter=";")
        # the csv is BIG (4+ MB). So we only keep the fields we need.
        return [{field: row[field] for field in FIELDS_TO_KEEP} for row in reader]

    try:
        return get_or_set_cache(f"{CACHE_KEY_PREFIX}_pats", compute_pats, CACHE_TIMEOUT_7_days)
    except requests.HTTPError as e:
        logger.info(e)
        return []


def map_pat_list_to_communes_insee_code():
    """
    Create a dict that maps Insee codes with their PAT
    Input: a list of PAT. 891;https://france-pat.fr/pat/redon-agglomeration/;"Programme Agricole et Alimentaire de Territoire de REDON Agglomération";;"Pays de la Loire, Bretagne";"Ille-et-Vilaine, Loire-Atlantique, Morbihan";;35145,56232,44185,56011,56216,56250,44067,35045,35268,35285,35064,35151,35219,56221,35236,56154,56239,35013,35237,56001,56223,44123,35328,44057,44092,56194,35294,44044,44128,56060,44007;...
    Output: a dict with the commune's insee code as pivot. {"35145": [{"pat": "891", "pat_lib": "Programme Agricole et Alimentaire de Territoire de REDON Agglomération"}]}
    """
    pat_mapping = {}
    try:
        pat_list = fetch_pats()
        for pat in pat_list:
            pat_city_insee_code_list = [
                insee_code for insee_code in pat["communes_code_insee"].split(",") if insee_code
            ]
            for city_insee_code in pat_city_insee_code_list:
                if city_insee_code not in pat_mapping.keys():
                    pat_mapping[city_insee_code] = []
                pat_mapping[city_insee_code].append(
                    {
                        "pat": pat["id"],
                        "pat_lib": normalize_geo_label(pat["nom_administratif"]),
                    }
                )
    except requests.HTTPError as e:
        logger.info(e)
    return pat_mapping


def fetch_commune_pat_list(code_insee_commune, pat_mapping, geo_detail_type):
    """
    Provide List of PAT city, given the insee code of the city
    """
    if code_insee_commune and code_insee_commune in pat_mapping.keys():
        if geo_detail_type == "id":
            return [pat["pat"] for pat in pat_mapping[code_insee_commune]]
        elif geo_detail_type == "lib":
            return [pat["pat_lib"] for pat in pat_mapping[code_insee_commune]]


def mock_get_pat_dataset_resource(mock, success=True):
    if not success:
        mock.get(
            f"{DATAGOUV_API_URL}/datasets/{PAT_DATAGOUV_DATASET_ID}/resources/{PAT_DATAGOUV_RESOURCE_ID}",
            text=json.dumps({}),
            status_code=403,
        )
    mock.get(
        f"{DATAGOUV_API_URL}/datasets/{PAT_DATAGOUV_DATASET_ID}/resources/{PAT_DATAGOUV_RESOURCE_ID}",
        text=json.dumps(
            {
                "id": PAT_DATAGOUV_RESOURCE_ID,
                "title": "pats-20250710-win1252.csv",
                "url": PAT_DATAGOUV_CSV_URL,
            }
        ),
        status_code=200,
    )


def mock_get_pat_csv(mock, success=True):
    api_url = PAT_DATAGOUV_CSV_URL
    if success:
        pat_csv_text = (
            "id;lien_vers_la_fiche_pat;nom_administratif;nom_usuel;regions;departement;epci;communes_code_insee\n"
        )
        pat_csv_text += '891;https://france-pat.fr/pat/redon-agglomeration/;"Programme Agricole et Alimentaire de Territoire de REDON Agglomération";;"Pays de la Loire, Bretagne";"Ille-et-Vilaine, Loire-Atlantique, Morbihan";;35145,56232,44185,56011,56216,56250,44067,35045,35268,35285,35064,35151,35219,56221,35236,56154,56239,35013,35237,56001,56223,44123,35328,44057,44092,56194,35294,44044,44128,56060,44007\n'
        pat_csv_text += '1294;https://france-pat.fr/pat/pat-de-lisere/;"PAT du Département de l’Isère ";"PAT de l\'Isère";Auvergne-Rhône-Alpes;Isère;;38019,38039,38055,38071,38089,38106,38127,38146,38162,38182,38199,38217,38237,38254,38271,38288,38308,38325,38342,38358,38376,38393,38409,38426,38444,38462,38479,38498,38517,38533,38551,38567,38001,38020,38040,38056,38072,38090,38107,38128,38147,38163,38183,38200,38218,38238,38255,38272,38289,38309,38326,38343,38359,38377,38394,38410,38427,38445,38463,38480,38499,38518,38535,38552,38002,38022,38041,38057,38073,38091,38108,38129,38148,38166,38184,38203,38219,38239,38256,38273,38290,38310,38328,38344,38360,38378,38395,38412,38428,38446,38464,38481,38500,38519,38536,38553,38003,38023,38042,38058,38074,38092,38109,38130,38149,38167,38185,38204,38221,38240,38257,38275,38291,38311,38329,38345,38361,38379,38396,38413,38429,38448,38465,38483,38501,38520,38537,38554,38004,38026,38043,38059,38075,38093,38110,38131,38150,38169,38186,38205,38222,38241,38258,38276,38292,38313,38330,38346,38362,38380,38397,38414,38430,38449,38466,38484,38503,38521,38538,38555,38005,38027,38044,38060,38076,38094,38111,38132,38151,38170,38187,38206,38223,38242,38259,38277,38294,38314,38331,38347,38363,38381,38398,38415,38431,38450,38467,38485,38504,38522,38539,38556,38006,38029,38045,38061,38077,38095,38112,38133,38152,38171,38188,38207,38224,38243,38260,38278,38295,38315,38332,38348,38364,38382,38399,38416,38432,38451,38468,38486,38505,38523,38540,38557,38008,38030,38046,38062,38078,38097,38113,38134,38153,38172,38189,38208,38225,38244,38261,38279,38296,38316,38333,38349,38365,38383,38400,38417,38433,38452,38469,38487,38507,38524,38542,38558,38009,38031,38047,38063,38080,38098,38114,38135,38154,38173,38190,38209,38226,38245,38263,38280,38297,38317,38334,38350,38366,38384,38401,38418,38434,38453,38470,38488,38508,38525,38543,38559,38010,38032,38048,38064,38081,38099,38115,38136,38155,38174,38191,38210,38228,38246,38264,38281,38298,38318,38335,38351,38368,38386,38402,38419,38436,38454,38471,38489,38509,38526,38544,38560,38011,38033,38049,38065,38082,38100,38116,38137,38156,38175,38192,38211,38229,38247,38265,38282,38299,38319,38336,38352,38369,38387,38403,38420,38437,38455,38472,38490,38511,38527,38545,38561,38012,38034,38050,38066,38083,38101,38117,38138,38157,38176,38193,38212,38230,38248,38266,38283,38300,38320,38337,38353,38370,38388,38404,38421,38438,38456,38473,38492,38512,38528,38546,38562,38013,38035,38051,38067,38084,38102,38118,38139,38158,38177,38194,38213,38231,38249,38267,38284,38301,38321,38338,38354,38372,38389,38405,38422,38439,38457,38474,38494,38513,38529,38547,38563,38015,38036,38052,38068,38085,38103,38120,38140,38159,38179,38195,38214,38232,38250,38268,38285,38303,38322,38339,38355,38373,38390,38406,38423,38440,38458,38475,38495,38514,38530,38548,38564,38017,38037,38053,38069,38086,38104,38124,38141,38160,38180,38197,38215,38235,38252,38269,38286,38304,38323,38340,38356,38374,38391,38407,38424,38442,38459,38476,38496,38515,38531,38549,38565,38018,38038,38054,38070,38087,38105,38126,38144,38161,38181,38198,38216,38236,38253,38270,38287,38307,38324,38341,38357,38375,38392,38408,38425,38443,38460,38478,38497,38516,38532,38550,38566\n'
        pat_csv_text += '1295;https://france-pat.fr/pat/grenoble-alpes-metropole/;"Projet Alimentaire inter Territorial de la Grande région grenobloise";"PAiT de la grande région grenobloise";Auvergne-Rhône-Alpes;"Drôme, Isère, Savoie";;38023,38074,38092,38185,38204,38275,38345,38429,38501,73022,26217,26270,26320,38004,38043,38059,38075,38150,38169,38186,38205,38222,38258,38292,38330,38362,38397,38430,38466,38503,38538,73184,26066,38027,38111,38151,38170,38187,38206,38242,38277,38314,38331,38431,38450,38485,38504,73122,73145,26117,38006,38045,38061,38095,38133,38188,38243,38278,38364,38382,38416,38432,38486,38523,38540,26290,26307,38062,38078,38113,38153,38208,38225,38279,38333,38383,38400,38417,38433,38524,38080,38226,38245,38263,38317,38334,38350,38366,38418,38453,38559,73027,73104,73282,26223,26309,38099,38115,38155,38228,38281,38368,38386,38419,38436,38454,38471,38526,73105,73246,38033,38082,38100,38137,38175,38192,38229,38319,38403,38472,38511,38545,73191,26311,38117,38248,38337,38370,38388,38404,38421,38438,38456,38492,38528,38562,73107,73152,73229,38084,38158,38249,38301,38321,38338,38372,38405,38422,38439,38474,38513,38529,38547,38563,26074,38036,38068,38103,38120,38140,38179,38195,38214,38268,38303,38322,38355,38373,38390,38423,38495,38514,38548,38564,26059,38086,38235,38252,38356,38391,38407,38424,38442,38531,38565,73033,73092,26315,26331,26364,38018,38070,38105,38126,38181,38216,38236,38270,38443,38460,38478,38516,38566,73233,26163,26316,38039,38071,38127,38271,38325,38342,38376,38409,38426,38517,38533,38567,38090,38163,38200,38272,38309,38359,38394,38410,38445,38463,73001,73219,73274,26302,38002,38041,38057,38108,38129,38166,38239,38256,38310,38328,38360,38395,38412,38446,38500,73275\n'
        pat_csv_text += '1415;https://france-pat.fr/pat/patmel/;"PAT de la Métropole Européenne de Lille (MEL) - Cœur de métropole";PAT\'MEL;Hauts-de-France;Nord;;59011,59143,59208,59275,59410,59508,59128,59193,59477,59658,59013,59378,59527,59560,59609,59098,59146,59163,59195,59278,59343,59360,59512,59643,59660,59196,59279,59328,59611,59051,59247,59646,59017,59052,59133,59346,59482,59250,59299,59566,59598,59648,59316,59332,59550,59599,59152,59201,59252,59317,59367,59386,59650,59005,59056,59088,59202,59350,59368,59421,59437,59470,59585,59106,59286,59303,59388,59487,59553,59602,59090,59220,59320,59352,59636,59653,59025,59173,59256,59371,59522,59670,59009,59044,59257,59457,59523,59339,59356,59426,59458,59507,59524,59656\n'
        pat_csv_text += '1554;https://france-pat.fr/pat/pat-de-montpellier-mediterranee-metropole/;"PAT de Montpellier Méditerranée Métropole";"Politique Agroécologique et Alimentaire";Occitanie;Hérault;;34179,34227,34259,34116,34164,34244,34022,34134,34198,34295,34327,34087,34088,34120,34057,34169,34217,34249,34058,34090,34202,34027,34123,34172,34077,34270,34095,34337,34256,34129,34307\n'
        pat_csv_text += '1555;https://france-pat.fr/pat/pat-de-lherault/;"PAT du Département de l\'Hérault";"Vers une alimentation saine, durable et de qualité pour tous dans l’Hérault";Occitanie;Hérault;;34002,34018,34034,34050,34066,34082,34098,34114,34130,34146,34162,34178,34194,34210,34226,34242,34258,34274,34291,34307,34323,34340,34003,34019,34035,34051,34067,34083,34099,34115,34131,34147,34163,34179,34195,34211,34227,34243,34259,34276,34292,34308,34324,34341,34004,34020,34036,34052,34068,34084,34100,34116,34132,34148,34164,34180,34196,34212,34228,34244,34260,34277,34293,34309,34325,34342,34005,34021,34037,34053,34069,34085,34101,34117,34133,34149,34165,34181,34197,34213,34229,34245,34261,34278,34294,34310,34326,34343,34006,34022,34038,34054,34070,34086,34102,34118,34134,34150,34166,34182,34198,34214,34230,34246,34262,34279,34295,34311,34327,34344,34007,34023,34039,34055,34071,34087,34103,34119,34135,34151,34167,34183,34199,34215,34231,34247,34263,34280,34296,34312,34328,34008,34024,34040,34056,34072,34088,34104,34120,34136,34152,34168,34184,34200,34216,34232,34248,34264,34281,34297,34313,34329,34009,34025,34041,34057,34073,34089,34105,34121,34137,34153,34169,34185,34201,34217,34233,34249,34265,34282,34298,34314,34331,34010,34026,34042,34058,34074,34090,34106,34122,34138,34154,34170,34186,34202,34218,34234,34250,34266,34283,34299,34315,34332,34011,34027,34043,34059,34075,34091,34107,34123,34139,34155,34171,34187,34203,34219,34235,34251,34267,34284,34300,34316,34333,34012,34028,34044,34060,34076,34092,34108,34124,34140,34156,34172,34188,34204,34220,34236,34252,34268,34285,34301,34317,34334,34013,34029,34045,34061,34077,34093,34109,34125,34141,34157,34173,34189,34205,34221,34237,34253,34269,34286,34302,34318,34335,34014,34030,34046,34062,34078,34094,34110,34126,34142,34158,34174,34190,34206,34222,34238,34254,34270,34287,34303,34319,34336,34015,34031,34047,34063,34079,34095,34111,34127,34143,34159,34175,34191,34207,34223,34239,34255,34271,34288,34304,34320,34337,34016,34032,34048,34064,34080,34096,34112,34128,34144,34160,34176,34192,34208,34224,34240,34256,34272,34289,34305,34321,34338,34001,34017,34033,34049,34065,34081,34097,34113,34129,34145,34161,34177,34193,34209,34225,34241,34257,34273,34290,34306,34322,34339\n'

        # same as the real file: Windows-1252 content, served with a "charset=utf-8" header
        mock.get(
            api_url,
            content=pat_csv_text.encode("cp1252"),
            headers={"Content-Type": "text/csv; charset=utf-8"},
            status_code=200,
        )
    else:
        mock.get(api_url, text="", status_code=403)
