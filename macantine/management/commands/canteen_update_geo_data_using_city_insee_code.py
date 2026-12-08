import logging
from collections import Counter

from django.core.management.base import CommandError
from simple_history.utils import bulk_update_with_history

from common.api.datagouv.pat import PAT_DATAGOUV_DATE, map_pat_list_to_communes_insee_code
from common.api.decoupage_administratif import map_communes_infos, map_epcis_code_name
from common.utils.commands import MaCantineBaseCommand
from data.models import Canteen
from data.models.historyauthenticationmethod import get_history_source_custom_historical_attrs
from macantine.tasks import (
    fill_missing_canteen_geo_fields_from_insee_code,
    overwrite_canteen_pat_fields_from_insee_code,
)

logger = logging.getLogger(__name__)

COMMAND_NAME = "canteen_update_geo_data_using_city_insee_code"
GEO_FIELDS_FROM_CITY_INSEE_CODE = [field for field in Canteen.GEO_FIELDS if field != "city_insee_code"]
# for now, only the PAT fields can be overwritten (see the possible v2 below)
GEO_FIELDS_OVERWRITABLE = Canteen.GEO_PAT_FIELDS
BATCH_SIZE = 500


class Command(MaCantineBaseCommand):
    """
    Update the geo fields of canteens that have a city_insee_code
    (API Découpage Administratif & DataGouv PAT dataset, cached: no API call per canteen)
    - default: fill the missing (empty) fields, existing values are never overwritten
      (same logic as the post_save signal: fill_missing_canteen_geo_fields_from_insee_code)
    - --overwrite --fields ...: update these fields to match the current dataset (replace or clear the existing
      values). Only for the PAT fields for now (e.g. after a PAT dataset update, see docs/geo.md)
    - loops over all the canteens with a city_insee_code (including deleted ones), and only saves the updated ones
    - saves in batches with bulk_update_with_history (only the updated geo fields): much faster than 1 save() per canteen
        - the history is kept (with the change_reason & the COMMAND source), modification_date is not updated
        - --skip-history: no history entries (plain bulk_update), e.g. for a mass update of the PAT labels
        - Canteen.save() & the post_save signals are skipped: fine here, as none of their logic depends on these geo fields
          (and the city_insee_code is never changed)

    Possible v2 (e.g. yearly refresh of the communes & EPCI, or when adding new geo fields, such as PNR or SCOT):
    - --overwrite for the other fields that fully come from a dataset (epci, department, region, *_lib...),
      never for city & postal_code (can be filled by the user, and a commune can have multiple postal codes)
    - --fields without --overwrite (fill only some fields): beware of the *_lib fields, derived from their code field
    - --fields: only load the data sources needed by the fields

    Usage:
    - python manage.py canteen_update_geo_data_using_city_insee_code
    - python manage.py canteen_update_geo_data_using_city_insee_code --apply
    - python manage.py canteen_update_geo_data_using_city_insee_code --fields pat_list pat_lib_list --overwrite --apply
    - python manage.py canteen_update_geo_data_using_city_insee_code --fields pat_list pat_lib_list --overwrite --skip-history --apply
    """

    help = "Update the geo fields of canteens using their city_insee_code (fill the missing ones, or overwrite)"

    def add_arguments(self, parser):
        parser.add_argument(
            "--fields",
            nargs="+",
            choices=GEO_FIELDS_FROM_CITY_INSEE_CODE,
            default=None,
            help="Geo fields to overwrite (required with --overwrite, and only supported with it for now).",
        )
        parser.add_argument(
            "--overwrite",
            action="store_true",
            help=f"Overwrite the existing values (only for: {', '.join(GEO_FIELDS_OVERWRITABLE)}).",
            default=False,
        )
        parser.add_argument(
            "--skip-history",
            action="store_true",
            help="Don't create history entries for the updated canteens (USE WITH CAUTION: no trace of the change).",
            default=False,
        )
        parser.add_argument(
            "--apply",
            action="store_true",
            help="To apply changes, otherwise just show what would be done (dry run).",
            default=False,
        )

    def handle(self, *args, **options):
        logger.info(f"Start task: {COMMAND_NAME}")
        fields = options["fields"]
        overwrite = options["overwrite"]
        apply = options["apply"]
        self.skip_history = options["skip_history"]

        if overwrite and (not fields or not set(fields).issubset(GEO_FIELDS_OVERWRITABLE)):
            raise CommandError(f"--overwrite requires --fields, among: {', '.join(GEO_FIELDS_OVERWRITABLE)}")
        if not overwrite and fields:
            raise CommandError("--fields is only supported with --overwrite (for now)")
        fields = fields or GEO_FIELDS_FROM_CITY_INSEE_CODE

        logger.info(f"Mode: {'overwrite' if overwrite else 'fill missing'} ({', '.join(fields)})")
        if not apply:
            logger.info("Dry run mode, no changes will be applied.")
        if self.skip_history:
            logger.info("Skip history mode, no history entries will be created.")

        pat_mapping = map_pat_list_to_communes_insee_code()
        if overwrite:
            # avoid clearing the PAT fields of all the canteens if the PAT dataset could not be fetched
            if not pat_mapping:
                raise CommandError("PAT dataset unavailable (empty mapping): aborting")
            logger.info(f"PAT dataset: {PAT_DATAGOUV_DATE} ({len(pat_mapping)} communes)")
            change_reason = f"Données PAT MAJ ({PAT_DATAGOUV_DATE}) ({COMMAND_NAME})"
        else:
            communes_details = map_communes_infos()
            epcis_names = map_epcis_code_name()
            change_reason = f"Données de localisation complétées ({COMMAND_NAME})"

        canteen_qs = Canteen.all_objects.has_city_insee_code().order_by("id")
        logger.info(f"Found {canteen_qs.count()} canteens with a city_insee_code")

        canteen_updated_count = 0
        field_updated_counter = Counter()
        canteen_batch = []
        canteen_batch_fields = set()

        for canteen in canteen_qs.iterator():
            if overwrite:
                updated_fields = overwrite_canteen_pat_fields_from_insee_code(canteen, pat_mapping)
            else:
                updated_fields = fill_missing_canteen_geo_fields_from_insee_code(
                    canteen, communes_details, epcis_names, pat_mapping
                )
            # only keep (and save) the requested fields
            updated_fields = [field for field in updated_fields if field in fields]
            if updated_fields:
                canteen_updated_count += 1
                field_updated_counter.update(updated_fields)
                if apply:
                    canteen_batch.append(canteen)
                    canteen_batch_fields.update(updated_fields)
                    if len(canteen_batch) >= BATCH_SIZE:
                        self.save_batch(canteen_batch, canteen_batch_fields, change_reason)
                        canteen_batch, canteen_batch_fields = [], set()

        if canteen_batch:
            self.save_batch(canteen_batch, canteen_batch_fields, change_reason)

        logger.info(f"Canteens {'updated' if apply else 'to update'}: {canteen_updated_count}")
        for field_name, count in sorted(field_updated_counter.items()):
            logger.info(f"- {field_name}: {count}")

    def save_batch(self, canteen_batch, canteen_batch_fields, change_reason):
        """
        Save a batch of canteens (only the updated geo fields), with their history (unless --skip-history)
        - fields: all the fields updated in the batch (a canteen may not have updated all of them: same value rewritten)
        - manager: all_objects, to also update the deleted canteens (the default manager excludes them)
        """
        if self.skip_history:
            Canteen.all_objects.bulk_update(canteen_batch, fields=sorted(canteen_batch_fields))
            return
        bulk_update_with_history(
            canteen_batch,
            Canteen,
            fields=sorted(canteen_batch_fields),
            default_change_reason=change_reason,
            manager=Canteen.all_objects,
            custom_historical_attrs=get_history_source_custom_historical_attrs(),
        )
