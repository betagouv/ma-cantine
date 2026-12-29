import json
from pathlib import Path

from django.conf import settings
from django.utils import timezone

from common.utils.dates import convert_date_string_to_datetime
from data.models.diagnostic_teledeclaration_fields import TELEDECLARATION_YEARS

# the date fields of teledeclaration/<year>/campagne.json, with their time of day ("start": 00:00, "end": 23:59)
# and their setting to override them in non-prod environments (latest year only)
CAMPAIGN_DATE_FIELDS = {
    "teledeclaration_start_date": ("start", "TELEDECLARATION_START_DATE_OVERRIDE"),
    "teledeclaration_end_date": ("end", "TELEDECLARATION_END_DATE_OVERRIDE"),
    "correction_start_date": ("start", "CORRECTION_START_DATE_OVERRIDE"),
    "correction_end_date": ("end", "CORRECTION_END_DATE_OVERRIDE"),
}


def get_campaign_dates_config(year):
    """
    The campaign configuration of a bilan year: teledeclaration/<year>/campagne.json
    The dates ("YYYY-MM-DD") are converted to datetimes (Europe/Paris)
    """
    config_path = Path(settings.BASE_DIR) / "teledeclaration" / str(year) / "campagne.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    for field_name, (start_or_end, override_setting) in CAMPAIGN_DATE_FIELDS.items():
        override = getattr(settings, override_setting) if year == max(TELEDECLARATION_YEARS) else None
        config[field_name] = convert_date_string_to_datetime(
            override, start_or_end
        ) or convert_date_string_to_datetime(config[field_name], start_or_end)
    return config


CAMPAIGN_DATES = {year: get_campaign_dates_config(year) for year in TELEDECLARATION_YEARS}

# the years whose stats (Observatoire) use 1 TD per site (the diagnostics generated for the satellites of a groupe)
YEARS_WITH_1TD1SITE = [year for year, config in CAMPAIGN_DATES.items() if config["with_1td1site"]]


def is_report_published(year):
    """
    Check if the report of the year's campaign is published (rapport_parlement_url in campagne.json)
    Until then, the year's data is not public: stats of the Observatoire, open data
    """
    year = int(year)
    return year in CAMPAIGN_DATES and bool(CAMPAIGN_DATES[year]["rapport_parlement_url"])


def get_current_campaign_year():
    """
    The year of the diagnostics of the current campaign: the previous year (or TELEDECLARATION_YEAR_OVERRIDE)
    e.g. 2026 diagnostics are teledeclared in 2027
    """
    if settings.TELEDECLARATION_YEAR_OVERRIDE:
        return int(settings.TELEDECLARATION_YEAR_OVERRIDE)
    return timezone.now().year - 1


def is_in_teledeclaration(year=None):
    """
    Check if the current date is within a teledeclaration period.
    If year is passed, double check that it corresponds to the current campaign year.
    """
    now = timezone.now()
    campaign_year = get_current_campaign_year()
    if year is not None:
        if year != campaign_year:
            return False
    if campaign_year in CAMPAIGN_DATES:
        start_date = CAMPAIGN_DATES[campaign_year]["teledeclaration_start_date"]
        end_date = CAMPAIGN_DATES[campaign_year]["teledeclaration_end_date"]
        return start_date <= now <= end_date
    return False


def is_in_correction(year=None):
    """
    Check if the current date is within a correction period.
    If year is passed, double check that it corresponds to the current campaign year.
    """
    now = timezone.now()
    campaign_year = get_current_campaign_year()
    if year is not None:
        if year != campaign_year:
            return False
    if campaign_year in CAMPAIGN_DATES:
        if CAMPAIGN_DATES[campaign_year]["correction_start_date"]:
            start_date = CAMPAIGN_DATES[campaign_year]["correction_start_date"]
            end_date = CAMPAIGN_DATES[campaign_year]["correction_end_date"]
            return start_date <= now <= end_date
    return False


def is_in_teledeclaration_or_correction(year=None):
    """
    Check if the current date is within the teledeclaration or correction period.
    """
    return is_in_teledeclaration(year) or is_in_correction(year)


def get_year_campaign_start_date(year):
    year = int(year)
    if year in CAMPAIGN_DATES:
        return CAMPAIGN_DATES[year]["teledeclaration_start_date"]
    else:
        return None


def get_year_campaign_end_date_or_today_date(year):
    """
    Return the year's campaign end date
    """
    year = int(year)
    now = timezone.now()
    if year in CAMPAIGN_DATES.keys():
        return CAMPAIGN_DATES[year]["teledeclaration_end_date"]
    elif year >= now.year:
        return now
    else:
        return None


def get_year_correction_end_date_or_campaign_end_date_or_today_date(year):
    """
    Return the year's correction end date
    Fallback to the year's campaign end date if it doens't exist
    """
    year = int(year)
    now = timezone.now()
    if year in CAMPAIGN_DATES.keys():
        if CAMPAIGN_DATES[year]["correction_end_date"]:
            return CAMPAIGN_DATES[year]["correction_end_date"]
        else:
            return get_year_campaign_end_date_or_today_date(year)
    elif year >= now.year:
        return now
    else:
        return None
