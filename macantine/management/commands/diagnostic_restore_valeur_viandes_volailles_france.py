import csv
import logging
from decimal import Decimal, InvalidOperation

from django.db.models import F

from common.utils.commands import MaCantineBaseCommand
from data.models import Canteen, Diagnostic
from data.models.diagnostic_teledeclaration_dates import YEARS_WITH_1TD1SITE
from data.models.teledeclaration import Teledeclaration
from macantine.utils import set_satellite_diagnostic_appro_values_from_groupe_diagnostic

logger = logging.getLogger(__name__)

OLD_FIELD_NAME = "value_meat_poultry_france_ht"
FIELD_NAME = "valeur_viandes_volailles_france"
# the computed fields that depend on the restored value
COMPUTED_FIELD_LIST = ["pourcentage_viandes_volailles_france", "pourcentage_france"]
# 1TD1Site: before 2025, every satellite gets the same appro values (groupe value / number of satellites)
YEAR_MAX_1TD1SITE = 2024


class Command(MaCantineBaseCommand):
    """
    Goal: one-off command to restore Diagnostic.valeur_viandes_volailles_france for the teledeclarations until 2024

    Context
    - until 12/2025, the diagnostics SIMPLE stored the "viandes & volailles origine France" value in
      value_meat_poultry_france_ht. This field was removed (replaced by valeur_viandes_volailles_france),
      without copying its values (migration 0224)
    - the legacy Teledeclaration.declared_data (a copy of the diagnostic when it was teledeclared) still has it
    - some of these diagnostics have another value in valeur_viandes_volailles_france: a leftover of the
      "detailed" field, which was not part of what was teledeclared (declared_data only has the old field)
    - see docs/adr/2025-12-03-volet-approvisionnement-champs-francais.md

    Rules: diagnostics teledeclared
    - only the diagnostics still teledeclared for the year, linked to a submitted legacy Teledeclaration
    - the teledeclared value wins: valeur_viandes_volailles_france is filled if empty ("restored"),
      or replaced if different ("overridden")
    - the diagnostics without the old field in their Teledeclaration (e.g. COMPLETE) are never changed
    - the computed fields that depend on it are updated (see COMPUTED_FIELD_LIST)

    Rules: diagnostics generated for the satellites (1TD1Site, only 2024)
    - only the years with 1TD1Site (YEARS_WITH_1TD1SITE) until 2024: the diagnostics generated for the other years
      are not used (see valid_td_site_by_year) and are left as is
    - the value of their groupe's diagnostic is copied to the diagnostics already generated
    - same rules as teledeclaration_generate_1td1site: same groupe diagnostics, same distribution of the value
      (set_satellite_diagnostic_appro_values_from_groupe_diagnostic), computed fields identical to the groupe's
    - why not run teledeclaration_generate_1td1site again? it deletes & recreates the generated diagnostics
      (new ids) and rebuilds their canteen_snapshot. Here nothing is created or deleted

    Both
    - update() instead of save(): no signals, no historical record & modification_date unchanged
    - a backup CSV lists every change (id, previous values, new value): also written in dry run, to review
    - can be run again: only the diagnostics with a different value are changed

    Usage:
    - python manage.py diagnostic_restore_valeur_viandes_volailles_france --year 2024
    - python manage.py diagnostic_restore_valeur_viandes_volailles_france --year 2024 --apply
    - python manage.py diagnostic_restore_valeur_viandes_volailles_france --year 2024 --backup-path /tmp/backup.csv
    """

    help = "Restore Diagnostic.valeur_viandes_volailles_france from the legacy teledeclarations"

    def add_arguments(self, parser):
        parser.add_argument(
            "--year",
            type=int,
            required=True,
            help="Year of the diagnostics to process",
        )
        parser.add_argument(
            "--apply",
            action="store_true",
            help="To apply changes, otherwise just show what would be done (dry run).",
            default=False,
        )
        parser.add_argument(
            "--backup-path",
            type=str,
            help="Path of the backup CSV (default: /tmp/diagnostic_restore_valeur_viandes_volailles_france_<year>.csv)",
        )

    def handle(self, *args, **options):
        year = options["year"]
        apply = options["apply"]
        backup_path = options["backup_path"] or f"/tmp/diagnostic_restore_valeur_viandes_volailles_france_{year}.csv"
        logger.info(f"Start task: diagnostic_restore_valeur_viandes_volailles_france for year {year}")

        if not apply:
            logger.info("Dry run mode, no changes will be applied.")

        self.backup_rows = []

        logger.info("Step 1: find the legacy teledeclarations for the specified year")
        teledeclaration_qs = Teledeclaration.objects.submitted().in_year(year).select_related("diagnostic")
        logger.info(f"Found {teledeclaration_qs.count()} legacy teledeclarations for year {year}")

        logger.info(f"Step 2: restore {FIELD_NAME} from {OLD_FIELD_NAME}")
        count, restored_values_by_diagnostic_id = self.restore_diagnostics_teledeclared(
            teledeclaration_qs, year, apply
        )
        for key, value in count.items():
            logger.info(f"{key}: {value}")

        logger.info(f"Step 3: copy {FIELD_NAME} to the diagnostics generated for the satellites (1TD1Site)")
        count_generated = None
        if year not in YEARS_WITH_1TD1SITE or year > YEAR_MAX_1TD1SITE:
            logger.info(f"Skipped for year {year}: only the years with 1TD1Site, until {YEAR_MAX_1TD1SITE}")
        else:
            count_generated = self.restore_diagnostics_generated(year, apply, restored_values_by_diagnostic_id)
            for key, value in count_generated.items():
                logger.info(f"generated_{key}: {value}")

        logger.info(f"Step 4: write the backup CSV ({'changes applied' if apply else 'changes to apply'})")
        with open(backup_path, "w", newline="") as backup_file:
            writer = csv.writer(backup_file)
            writer.writerow(
                ["id", "type", "action", f"previous_{FIELD_NAME}", f"new_{FIELD_NAME}"]
                + [f"previous_{field_name}" for field_name in COMPUTED_FIELD_LIST]
            )
            writer.writerows(["" if cell is None else cell for cell in row] for row in self.backup_rows)
        logger.info(f"Backup CSV: {backup_path} ({len(self.backup_rows)} rows)")

        # Done!
        if apply:
            result = f"{count['restored']} diagnostics restored, {count['overridden']} overridden for year {year}"
        else:
            result = f"{count['restored']} diagnostics to restore, {count['overridden']} to override for year {year}"
        if count_generated is not None:
            if apply:
                result += (
                    f" (generated: {count_generated['restored']} restored, {count_generated['overridden']} overridden)"
                )
            else:
                result += f" (generated: {count_generated['restored']} to restore, {count_generated['overridden']} to override)"
        logger.info(f"Task completed: {result}")
        return result

    def add_backup_row(self, diagnostic, diagnostic_type, action, previous_value, value):
        self.backup_rows.append(
            [diagnostic.id, diagnostic_type, action, previous_value, value]
            + [getattr(diagnostic, field_name) for field_name in COMPUTED_FIELD_LIST]
        )

    def restore_diagnostics_teledeclared(self, teledeclaration_qs, year, apply):
        """
        Returns the counts, and the new values by diagnostic id
        (used for the diagnostics generated: in dry run, the new values are not in the database)
        """
        count = {
            "restored": 0,
            "overridden": 0,
            "already_same_value": 0,
            "without_old_value": 0,
            "invalid_old_value": 0,
            "diagnostic_missing_or_not_teledeclared": 0,
        }
        restored_values_by_diagnostic_id = {}
        for teledeclaration in teledeclaration_qs.iterator(chunk_size=1000):
            old_value = (teledeclaration.declared_data.get("teledeclaration") or {}).get(OLD_FIELD_NAME)
            if old_value is None or old_value == "":
                count["without_old_value"] += 1
                continue
            try:
                value = Decimal(str(old_value))
            except InvalidOperation:
                value = None
            if value is None or not value.is_finite() or value < 0:
                count["invalid_old_value"] += 1
                continue
            diagnostic = teledeclaration.diagnostic
            if not diagnostic or diagnostic.year != year or not diagnostic.is_teledeclared:
                count["diagnostic_missing_or_not_teledeclared"] += 1
                continue
            previous_value = getattr(diagnostic, FIELD_NAME)
            if previous_value is not None and previous_value == value:
                count["already_same_value"] += 1
                continue

            action = "restored" if previous_value is None else "overridden"
            count[action] += 1
            self.add_backup_row(diagnostic, "teledeclared", action, previous_value, value)
            setattr(diagnostic, FIELD_NAME, value)
            # explicit call: save() doesn't populate the computed fields of teledeclared diagnostics (frozen)
            diagnostic.populate_computed_fields()
            restored_values = {
                FIELD_NAME: value,
                **{field_name: getattr(diagnostic, field_name) for field_name in COMPUTED_FIELD_LIST},
            }
            restored_values_by_diagnostic_id[diagnostic.id] = restored_values
            if apply:
                Diagnostic.all_objects.filter(id=diagnostic.id).update(**restored_values)
        return count, restored_values_by_diagnostic_id

    def restore_diagnostics_generated(self, year, apply, restored_values_by_diagnostic_id):
        count = {
            "restored": 0,
            "overridden": 0,
            "already_same_value": 0,
        }
        # same queryset as teledeclaration_generate_1td1site
        diagnostic_groupe_qs = (
            Diagnostic.objects.teledeclared_for_year(year=year)
            .annotate(canteen_snapshot_production_type=F("canteen_snapshot__production_type"))
            .with_satellites_snapshot_stats()
            .filter(
                canteen_snapshot_production_type__in=[
                    Canteen.ProductionType.CENTRAL,
                    Canteen.ProductionType.CENTRAL_SERVING,
                    Canteen.ProductionType.GROUPE,
                ]
            )
        )
        logger.info(f"Found {diagnostic_groupe_qs.count()} groupe diagnostics teledeclared for year {year}")
        for diagnostic_groupe in diagnostic_groupe_qs.iterator(chunk_size=500):
            if not diagnostic_groupe.satellites_snapshot_count_annotated:
                continue
            # in dry run, the values restored in step 2 are not in the database
            for field_name, value in restored_values_by_diagnostic_id.get(diagnostic_groupe.id, {}).items():
                setattr(diagnostic_groupe, field_name, value)
            # before 2025, the value is the same for every satellite
            value = set_satellite_diagnostic_appro_values_from_groupe_diagnostic(
                diagnostic_groupe, diagnostic_groupe.satellites_snapshot[0]
            )[FIELD_NAME]
            diagnostic_generated_qs = Diagnostic.all_objects.filter(
                generated_from_groupe_diagnostic=True,
                year=year,
                teledeclaration_id=diagnostic_groupe.teledeclaration_id,
            )
            diagnostic_generated_to_update_id_list = []
            for diagnostic_generated in diagnostic_generated_qs:
                previous_value = getattr(diagnostic_generated, FIELD_NAME)
                if previous_value == value:
                    count["already_same_value"] += 1
                    continue
                action = "restored" if previous_value is None else "overridden"
                count[action] += 1
                self.add_backup_row(diagnostic_generated, "generated", action, previous_value, value)
                diagnostic_generated_to_update_id_list.append(diagnostic_generated.id)
            if apply and diagnostic_generated_to_update_id_list:
                Diagnostic.all_objects.filter(id__in=diagnostic_generated_to_update_id_list).update(
                    **{FIELD_NAME: value},
                    # the computed fields of a diagnostic generated are the same as its groupe's
                    **{field_name: getattr(diagnostic_groupe, field_name) for field_name in COMPUTED_FIELD_LIST},
                )
        return count
