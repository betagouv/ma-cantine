import logging

from django.db import transaction

from data.models import Canteen, Diagnostic
from common.utils.commands import MaCantineBaseCommand

logger = logging.getLogger(__name__)

BATCH_SIZE = 1000


class Command(MaCantineBaseCommand):
    """
    Rules:
    - every canteen that has a diagnostic teledeclared for the given year
    - if the diagnostic has satellites, those satellites are also considered teledeclared

    Prerequisite:
    - the declaration_donnees_YEAR BooleanField must exist on the Canteen model

    Usage:
    - python manage.py canteen_fill_declaration_donnees_year_field --year 2025
    """

    help = "Fill canteen declaration_donnees_YEAR field"

    def add_arguments(self, parser):
        parser.add_argument(
            "--year",
            type=int,
            required=True,
            help="Year of the teledeclaration campaign to process",
        )

    def handle(self, *args, **options):
        year = options["year"]
        logger.info(f"Start task: canteen_fill_declaration_donnees_year_field for year {year}")
        field_name = f"declaration_donnees_{year}"

        logger.info("Step 1: find the canteens that have a teledeclaration for the specified year")
        diagnostics_teledeclared = Diagnostic.objects.valid_td_by_year(year)
        logger.info(f"Found {diagnostics_teledeclared.count()} teledeclarations for year {year}")
        canteens_with_teledeclarations = []
        # only fetch the needed fields (not the full Diagnostic objects & their snapshots), in chunks
        for canteen_id, satellites_snapshot in diagnostics_teledeclared.values_list(
            "canteen_snapshot__id", "satellites_snapshot"
        ).iterator(chunk_size=BATCH_SIZE):
            canteens_with_teledeclarations.append(canteen_id)
            if satellites_snapshot and len(satellites_snapshot) > 0:
                for satellite in satellites_snapshot:
                    canteens_with_teledeclarations.append(satellite["id"])

        logger.info("Step 2: reset & update the field")
        with transaction.atomic():
            Canteen.all_objects.all().update(**{field_name: False})
            Canteen.all_objects.filter(id__in=canteens_with_teledeclarations).update(**{field_name: True})

        # Done!
        result = f"{Canteen.all_objects.filter(**{field_name: True}).count()} canteens teledeclared for year {year}"
        logger.info(f"Task completed: {result}")
        return result
