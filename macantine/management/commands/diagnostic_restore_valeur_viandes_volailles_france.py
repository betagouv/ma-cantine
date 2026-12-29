import csv
import logging
from decimal import Decimal, InvalidOperation

from common.utils.commands import MaCantineBaseCommand
from data.models import Diagnostic
from data.models.teledeclaration import Teledeclaration

logger = logging.getLogger(__name__)

OLD_FIELD_NAME = "value_meat_poultry_france_ht"
FIELD_NAME = "valeur_viandes_volailles_france"
# the computed fields that depend on the restored value
COMPUTED_FIELD_LIST = ["pourcentage_viandes_volailles_france", "pourcentage_france"]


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

    Rules
    - only the diagnostics still teledeclared for the year, linked to a submitted legacy Teledeclaration
    - the teledeclared value wins: valeur_viandes_volailles_france is filled if empty ("restored"),
      or replaced if different ("overridden")
    - the diagnostics without the old field in their Teledeclaration (e.g. COMPLETE) are never changed
    - a backup CSV lists every change (id, previous values, new value): also written in dry run, to review
    - the computed fields that depend on it are updated (see COMPUTED_FIELD_LIST)
    - update() instead of save(): no signals, no historical record & modification_date unchanged

    Afterwards (1TD1Site years): run teledeclaration_generate_1td1site, so that the diagnostics generated
    for the satellites get the restored values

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

        logger.info("Step 1: find the legacy teledeclarations for the specified year")
        teledeclaration_qs = Teledeclaration.objects.submitted().in_year(year).select_related("diagnostic")
        logger.info(f"Found {teledeclaration_qs.count()} legacy teledeclarations for year {year}")

        logger.info(f"Step 2: restore {FIELD_NAME} from {OLD_FIELD_NAME}")
        count = {
            "restored": 0,
            "overridden": 0,
            "already_same_value": 0,
            "without_old_value": 0,
            "invalid_old_value": 0,
            "diagnostic_missing_or_not_teledeclared": 0,
        }
        backup_rows = []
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
            backup_rows.append(
                [diagnostic.id, action, previous_value, value]
                + [getattr(diagnostic, field_name) for field_name in COMPUTED_FIELD_LIST]
            )
            if apply:
                setattr(diagnostic, FIELD_NAME, value)
                # explicit call: save() doesn't populate the computed fields of teledeclared diagnostics (frozen)
                diagnostic.populate_computed_fields()
                Diagnostic.all_objects.filter(id=diagnostic.id).update(
                    **{FIELD_NAME: value},
                    **{field_name: getattr(diagnostic, field_name) for field_name in COMPUTED_FIELD_LIST},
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
            result = f"{count['restored']} diagnostics restored, {count['overridden']} overridden for year {year}"
        else:
            result = f"{count['restored']} diagnostics to restore, {count['overridden']} to override for year {year}"
        logger.info(f"Task completed: {result}")
        return result
