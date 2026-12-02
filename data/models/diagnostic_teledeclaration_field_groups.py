from data.models.diagnostic_teledeclaration_fields import get_teledeclaration_year

# one entry per TELEDECLARATION_YEARS year (see the tests)
TELEDECLARATION_FIELD_GROUPS = {
    2021: {
        "APPRO_FAMILIES": [
            "viandes_volailles",
            "produits_de_la_mer",
            "fruits_et_legumes",
            "charcuterie",
            "produits_laitiers",
            "boulangerie",
            "boissons",
            "autres",
        ],
        "APPRO_LABELS_EGALIM": [
            "bio",
            # "bio_dont_commerce_equitable",
            "label_rouge",
            "aocaop_igp_stg",
            "hve",
            "peche_durable",
            "rup",
            "commerce_equitable",
            "fermier",
            "externalites",
            "performance",
        ],
        "APPRO_LABELS_NON_EGALIM": ["non_egalim"],
        "APPRO_LABELS_ORIGINE": ["france"],
        "APPRO_LABELS_GROUPS_MAPPING": {
            "bio": ["bio"],
            "siqo": ["label_rouge", "aocaop_igp_stg"],
            "externalites_performance": ["externalites", "performance"],
            "egalim_autres": ["hve", "peche_durable", "rup", "commerce_equitable", "fermier"],
        },
        "APPRO_LABELS_GROUPS_GROUPS_MAPPING": {
            "egalim_hors_bio": ["siqo", "externalites_performance", "egalim_autres"],
            "egalim": ["bio", "siqo", "externalites_performance", "egalim_autres"],
        },
    },
    2022: {
        "APPRO_FAMILIES": [
            "viandes_volailles",
            "produits_de_la_mer",
            "fruits_et_legumes",
            "charcuterie",
            "produits_laitiers",
            "boulangerie",
            "boissons",
            "autres",
        ],
        "APPRO_LABELS_EGALIM": [
            "bio",
            # "bio_dont_commerce_equitable",
            "label_rouge",
            "aocaop_igp_stg",
            "hve",
            "peche_durable",
            "rup",
            "commerce_equitable",
            "fermier",
            "externalites",
            "performance",
        ],
        "APPRO_LABELS_NON_EGALIM": ["non_egalim"],
        "APPRO_LABELS_ORIGINE": ["france"],
        "APPRO_LABELS_GROUPS_MAPPING": {
            "bio": ["bio"],
            "siqo": ["label_rouge", "aocaop_igp_stg"],
            "externalites_performance": ["externalites", "performance"],
            "egalim_autres": ["hve", "peche_durable", "rup", "commerce_equitable", "fermier"],
        },
        "APPRO_LABELS_GROUPS_GROUPS_MAPPING": {
            "egalim_hors_bio": ["siqo", "externalites_performance", "egalim_autres"],
            "egalim": ["bio", "siqo", "externalites_performance", "egalim_autres"],
        },
    },
    2023: {
        "APPRO_FAMILIES": [
            "viandes_volailles",
            "produits_de_la_mer",
            "fruits_et_legumes",
            "charcuterie",
            "produits_laitiers",
            "boulangerie",
            "boissons",
            "autres",
        ],
        "APPRO_LABELS_EGALIM": [
            "bio",
            # "bio_dont_commerce_equitable",
            "label_rouge",
            "aocaop_igp_stg",
            "hve",
            "peche_durable",
            "rup",
            "commerce_equitable",
            "fermier",
            "externalites",
            "performance",
        ],
        "APPRO_LABELS_NON_EGALIM": ["non_egalim"],
        "APPRO_LABELS_ORIGINE": ["france"],
        "APPRO_LABELS_GROUPS_MAPPING": {
            "bio": ["bio"],
            "siqo": ["label_rouge", "aocaop_igp_stg"],
            "externalites_performance": ["externalites", "performance"],
            "egalim_autres": ["hve", "peche_durable", "rup", "commerce_equitable", "fermier"],
        },
        "APPRO_LABELS_GROUPS_GROUPS_MAPPING": {
            "egalim_hors_bio": ["siqo", "externalites_performance", "egalim_autres"],
            "egalim": ["bio", "siqo", "externalites_performance", "egalim_autres"],
        },
    },
    2024: {
        "APPRO_FAMILIES": [
            "viandes_volailles",
            "produits_de_la_mer",
            "fruits_et_legumes",
            "charcuterie",
            "produits_laitiers",
            "boulangerie",
            "boissons",
            "autres",
        ],
        "APPRO_LABELS_EGALIM": [
            "bio",
            # "bio_dont_commerce_equitable",
            "label_rouge",
            "aocaop_igp_stg",
            "hve",
            "peche_durable",
            "rup",
            "commerce_equitable",
            "fermier",
            "externalites",
            "performance",
        ],
        "APPRO_LABELS_NON_EGALIM": ["non_egalim"],
        "APPRO_LABELS_ORIGINE": ["france"],
        "APPRO_LABELS_GROUPS_MAPPING": {
            "bio": ["bio"],
            "siqo": ["label_rouge", "aocaop_igp_stg"],
            "externalites_performance": ["externalites", "performance"],
            "egalim_autres": ["hve", "peche_durable", "rup", "commerce_equitable", "fermier"],
        },
        "APPRO_LABELS_GROUPS_GROUPS_MAPPING": {
            "egalim_hors_bio": ["siqo", "externalites_performance", "egalim_autres"],
            "egalim": ["bio", "siqo", "externalites_performance", "egalim_autres"],
        },
    },
    2025: {
        "APPRO_FAMILIES": [
            "viandes_volailles",
            "produits_de_la_mer",
            "fruits_et_legumes",
            "charcuterie",
            "produits_laitiers",
            "boulangerie",
            "boissons",
            "autres",
        ],
        "APPRO_LABELS_EGALIM": [
            "bio",
            # "bio_dont_commerce_equitable",
            "label_rouge",
            "aocaop_igp_stg",
            "hve",
            "peche_durable",
            "rup",
            "commerce_equitable",
            "fermier",
            "externalites",
            "performance",
        ],
        "APPRO_LABELS_NON_EGALIM": ["non_egalim"],
        "APPRO_LABELS_ORIGINE": ["france"],
        "APPRO_LABELS_GROUPS_MAPPING": {
            "bio": ["bio"],
            "siqo": ["label_rouge", "aocaop_igp_stg"],
            "externalites_performance": ["externalites", "performance"],
            "egalim_autres": ["hve", "peche_durable", "rup", "commerce_equitable", "fermier"],
        },
        "APPRO_LABELS_GROUPS_GROUPS_MAPPING": {
            "egalim_hors_bio": ["siqo", "externalites_performance", "egalim_autres"],
            "egalim": ["bio", "siqo", "externalites_performance", "egalim_autres"],
        },
    },
    2026: {
        "APPRO_FAMILIES": [
            "viandes_volailles",
            "produits_de_la_mer",
            "fruits_et_legumes",
            "charcuterie",
            "produits_laitiers",
            "boulangerie",
            "boissons",
            "autres",
        ],
        "APPRO_LABELS_EGALIM": [
            "bio",
            # "bio_dont_commerce_equitable",
            "label_rouge",
            "aocaop",
            "igp",
            "stg",
            "hve",
            "peche_durable",
            "rup",
            "commerce_equitable",
            "fermier",
            "externalites",
            "performance",
        ],
        "APPRO_LABELS_NON_EGALIM": ["non_egalim"],
        # APPRO_LABELS_ORIGINE changes: "europe" was added
        "APPRO_LABELS_ORIGINE": ["europe", "france"],
        # APPRO_LABELS_GROUPS_MAPPING changes: siqo: aocaop_igp_stg was split
        "APPRO_LABELS_GROUPS_MAPPING": {
            "bio": ["bio"],
            "siqo": ["label_rouge", "aocaop", "igp", "stg"],
            "externalites_performance": ["externalites", "performance"],
            "egalim_autres": ["hve", "peche_durable", "rup", "commerce_equitable", "fermier"],
        },
        "APPRO_LABELS_GROUPS_GROUPS_MAPPING": {
            "egalim_hors_bio": ["siqo", "externalites_performance", "egalim_autres"],
            "egalim": ["bio", "siqo", "externalites_performance", "egalim_autres"],
        },
    },
}


def get_teledeclaration_field_groups(year, label):
    """
    The years are the TELEDECLARATION_YEARS (see get_teledeclaration_year):
    years before the first one (e.g. 2020 diagnostics) use the first year's field groups,
    other unknown years (e.g. a year after the last one) raise a ValueError.
    """
    year = get_teledeclaration_year(year)
    if label == "APPRO_LABELS":
        return (
            TELEDECLARATION_FIELD_GROUPS[year]["APPRO_LABELS_EGALIM"]
            + TELEDECLARATION_FIELD_GROUPS[year]["APPRO_LABELS_NON_EGALIM"]
        )
    elif label == "APPRO_LABELS_ALL":
        return (
            TELEDECLARATION_FIELD_GROUPS[year]["APPRO_LABELS_EGALIM"]
            + TELEDECLARATION_FIELD_GROUPS[year]["APPRO_LABELS_NON_EGALIM"]
            + ["bio_dont_commerce_equitable"]
            + TELEDECLARATION_FIELD_GROUPS[year]["APPRO_LABELS_ORIGINE"]
            + ["circuit_court", "local"]
        )
    elif label not in TELEDECLARATION_FIELD_GROUPS[year]:
        valid_labels = list(TELEDECLARATION_FIELD_GROUPS[year].keys()) + ["APPRO_LABELS", "APPRO_LABELS_ALL"]
        raise ValueError(f"Field 'label' expected one of {valid_labels} but got '{label}'.")
    return TELEDECLARATION_FIELD_GROUPS[year][label]
