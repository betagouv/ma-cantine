import logging
from decimal import InvalidOperation

from axes.helpers import get_username_from_data

from data.utils import to_decimal

logger = logging.getLogger(__name__)


# increment this when the teledeclaration format changes
# and update docs/teledeclaration_versions.md
TELEDECLARATION_CURRENT_VERSION = 16
YEARS_WITH_1TD1SITE = [2024, 2025, 2026]


def get_axes_username(request, credentials=None) -> str:
    """
    Normalize the username used by django-axes to count failed logins
    EmailBackend matches emails case-insensitively: without this, each case variant
    of an email (User@x.fr, user@x.fr...) would get its own failure counter
    """
    data = credentials or getattr(request, "data", request.POST)
    username = get_username_from_data(data) or ""
    return username.strip().lower()


def set_satellite_common_fields_from_groupe_diagnostic(diagnostic, satellite_dict) -> dict:
    """
    Generate a dict with common fields values for a satellite from a groupe diagnostic

    Rules:
    - before 2025, we override the satellite with the groupe's values: geo data, sector_list, line_ministry. We also change the yearly_meal_count (divided by the number of satellites)
    - since 2025, we stop overriding fields
    """
    from data.models import Canteen  # avoid circular import

    updated_common_fields = {}

    # some hard-coded rules
    updated_common_fields["production_type"] = Canteen.ProductionType.ON_SITE_CENTRAL
    updated_common_fields["satellite_canteens_count"] = 0

    # rules depending on the campaign year
    if diagnostic.year <= 2024:
        fields_overridden_by_groupe = [
            "city_insee_code",
            "epci",
            "pat_list",
            "department",
            "region",
            "sector_list",
            "line_ministry",
        ]
    else:
        fields_overridden_by_groupe = []

    # build dict
    for field in fields_overridden_by_groupe:
        if field in diagnostic.canteen_snapshot:
            updated_common_fields[field] = diagnostic.canteen_snapshot[field]

    # yearly_meal_count (before 2025)
    if diagnostic.year <= 2024:
        divisor = len(diagnostic.satellites_snapshot) if diagnostic.satellites_snapshot else 0
        try:
            updated_common_fields["yearly_meal_count"] = int(
                diagnostic.canteen_snapshot["yearly_meal_count"] / divisor
            )
        except (TypeError, ZeroDivisionError):
            updated_common_fields["yearly_meal_count"] = None

    return updated_common_fields


def set_satellite_diagnostic_appro_values_from_groupe_diagnostic(diagnostic, satellite_dict) -> dict:
    """
    Generate a dict with appro values distributed to satellites from a groupe diagnostic

    Note:
    - we divide only the APPRO values
    - the APPRO_STATS_FIELDS (pourcentage_* & objectifs_egalim_atteints) stay the same
    - the other fields (WASTE_FIELDS, DIVERSIFICATION_FIELDS, PLASTIC_FIELDS, INFO_FIELDS) stay the same

    Rules:
    - before 2025, we divide by the number of satellites
    - in 2025, we divide by the satellite's yearly_meal_count (ratio)
        - Note: requires with_satellites_snapshot_stats() queryset
    - since 2026, we divide by the satellite's nombre_repas_an (ratio), declared in the groupe's diagnostic
        - see satellites_nombre_repas_an_list & satellites_nombre_repas_an_sum
    """
    from data.models import Diagnostic  # avoid circular import

    appro_fields_satellite = {}

    # get the divisor
    if diagnostic.year <= 2024:
        divisor = len(diagnostic.satellites_snapshot) if diagnostic.satellites_snapshot else 0
        # no +1 for central_serving? we already added it in canteen_migrate_central_to_groupe.py
    elif diagnostic.year == 2025:
        divisor = (
            diagnostic.satellites_snapshot_yearly_meal_count_sum / satellite_dict.get("yearly_meal_count")
            if satellite_dict.get("yearly_meal_count")
            else 0
        )
    else:
        satellite_nombre_repas_an = get_satellite_nombre_repas_an_from_groupe_diagnostic(diagnostic, satellite_dict)
        divisor = (
            diagnostic.satellites_nombre_repas_an_sum / satellite_nombre_repas_an
            if diagnostic.satellites_nombre_repas_an_sum and satellite_nombre_repas_an
            else 0
        )

    # build dict
    for field in Diagnostic.APPRO_1TD1SITE_FIELDS:
        value = getattr(diagnostic, field)
        try:
            appro_fields_satellite[field] = (
                None if value is None else round(to_decimal(value) / to_decimal(divisor), 2)
            )
        except (ZeroDivisionError, InvalidOperation):  # x / 0 raises ZeroDivisionError, but 0 / 0 InvalidOperation
            appro_fields_satellite[field] = None

    return appro_fields_satellite


def get_satellite_nombre_repas_an_from_groupe_diagnostic(diagnostic, satellite_dict) -> int | None:
    """
    [NEW in 2026] The nombre_repas_an of a satellite, declared in its groupe's diagnostic
    (see satellites_nombre_repas_an_list)
    """
    for item in diagnostic.satellites_nombre_repas_an_list or []:
        if isinstance(item, dict) and item.get("id") == satellite_dict["id"]:
            return item.get("nombre_repas_an")
    return None
