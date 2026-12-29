import csv
import logging

from django.db.models import F

from common.utils.commands import MaCantineBaseCommand
from data.models import Canteen, Diagnostic
from macantine.management.commands.diagnostic_restore_valeur_viandes_volailles_france import (
    COMPUTED_FIELD_LIST,
    FIELD_NAME,
)
from macantine.utils import set_satellite_diagnostic_appro_values_from_groupe_diagnostic

logger = logging.getLogger(__name__)

# before 2025, every satellite gets the same appro values (groupe value / number of satellites)
YEAR_MAX = 2024


class Command(MaCantineBaseCommand):
    """
    Goal: one-off command, to run after diagnostic_restore_valeur_viandes_volailles_france:
    copy the restored valeur_viandes_volailles_france of the groupes to the diagnostics already generated
    for their satellites (1TD1Site), without running teledeclaration_generate_1td1site again

    Why not teledeclaration_generate_1td1site?
    - it deletes & recreates the generated diagnostics (new ids), and rebuilds their canteen_snapshot
    - here only valeur_viandes_volailles_france & the computed fields that depend on it are updated

    Rules
    - same rules as teledeclaration_generate_1td1site: same groupe diagnostics, same distribution of the value
      (set_satellite_diagnostic_appro_values_from_groupe_diagnostic), computed fields identical to the groupe's
    - only the generated diagnostics with a different value are updated ("restored" if empty, else "overridden")
    - nothing is created or deleted
    - update() instead of save(): no signals, no historical record & modification_date unchanged
    - a backup CSV lists every change (id, previous values, new value): also written in dry run, to review

    Usage:
    - python manage.py diagnostic_restore_valeur_viandes_volailles_france_1td1site --year 2024
    - python manage.py diagnostic_restore_valeur_viandes_volailles_france_1td1site --year 2024 --apply
    """

    help = "Copy the restored valeur_viandes_volailles_france of the groupes to the diagnostics generated (1TD1Site)"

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
            help="Path of the backup CSV (default: /tmp/diagnostic_restore_valeur_viandes_volailles_france_1td1site_<year>.csv)",
        )

    def handle(self, *args, **options):
        year = options["year"]
        apply = options["apply"]
        backup_path = (
            options["backup_path"] or f"/tmp/diagnostic_restore_valeur_viandes_volailles_france_1td1site_{year}.csv"
        )
        logger.info(f"Start task: diagnostic_restore_valeur_viandes_volailles_france_1td1site for year {year}")

        if year > YEAR_MAX:
            result = f"Year {year} not supported (only until {YEAR_MAX})"
            logger.error(f"Task error: {result}")
            return result

        if not apply:
            logger.info("Dry run mode, no changes will be applied.")

        logger.info("Step 1: find the groupe diagnostics teledeclared for the specified year")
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

        logger.info(f"Step 2: copy {FIELD_NAME} to the diagnostics generated for their satellites")
        count = {
            "restored": 0,
            "overridden": 0,
            "already_same_value": 0,
            "groupe_without_satellites": 0,
        }
        backup_rows = []
        for diagnostic_groupe in diagnostic_groupe_qs.iterator(chunk_size=500):
            if not diagnostic_groupe.satellites_snapshot_count_annotated:
                count["groupe_without_satellites"] += 1
                continue
            # before 2025, the value is the same for every satellite
            value = set_satellite_diagnostic_appro_values_from_groupe_diagnostic(
                diagnostic_groupe, diagnostic_groupe.satellites_snapshot[0]
            )[FIELD_NAME]
            computed_values = {
                field_name: getattr(diagnostic_groupe, field_name) for field_name in COMPUTED_FIELD_LIST
            }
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
                diagnostic_generated_to_update_id_list.append(diagnostic_generated.id)
                backup_rows.append(
                    [diagnostic_generated.id, action, previous_value, value]
                    + [getattr(diagnostic_generated, field_name) for field_name in COMPUTED_FIELD_LIST]
                )
            if apply and diagnostic_generated_to_update_id_list:
                Diagnostic.all_objects.filter(id__in=diagnostic_generated_to_update_id_list).update(
                    **{FIELD_NAME: value}, **computed_values
                )

        for key, value in count.items():
            logger.info(f"{key}: {value}")

        logger.info(f"Step 3: write the backup CSV ({'changes applied' if apply else 'changes to apply'})")
        with open(backup_path, "w", newline="") as backup_file:
            writer = csv.writer(backup_file)
            writer.writerow(
                ["id", "action", f"previous_{FIELD_NAME}", f"new_{FIELD_NAME}"]
                + [f"previous_{field_name}" for field_name in COMPUTED_FIELD_LIST]
            )
            writer.writerows(["" if cell is None else cell for cell in row] for row in backup_rows)
        logger.info(f"Backup CSV: {backup_path} ({len(backup_rows)} rows)")

        # Done!
        if apply:
            result = (
                f"{count['restored']} generated diagnostics restored, {count['overridden']} overridden for year {year}"
            )
        else:
            result = f"{count['restored']} generated diagnostics to restore, {count['overridden']} to override for year {year}"
        logger.info(f"Task completed: {result}")
        return result
