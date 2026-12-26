import logging
import time
from itertools import batched

from django.utils import timezone

import macantine.brevo as brevo
from common.utils.commands import MaCantineBaseCommand
from data.models import User

logger = logging.getLogger(__name__)


class Command(MaCantineBaseCommand):
    """
    Send custom information on Brevo contacts (for the Brevo automations)
    - create the new contacts individually (allowing the update flag to be set)
    - update the existing contacts by batch
        - only the contacts whose data changed since the last sync (see User.has_brevo_data_changed)
        - --all: update all the existing contacts (e.g. after a change on the Brevo side)
    API rate limit is 10 req per second: https://developers.brevo.com/docs/api-limits

    Run user_update_data before (it computes the User.data sent to Brevo)

    Usage:
    - python manage.py user_update_brevo_contacts
    - python manage.py user_update_brevo_contacts --all
    """

    help = "Create & update the Brevo contacts"

    def add_arguments(self, parser):
        parser.add_argument(
            "--all",
            action="store_true",
            help="Update all the existing contacts, even if their data didn't change since the last sync",
        )

    def handle(self, *args, **options):
        logger.info("Start task: user_update_brevo_contacts")
        start = time.time()

        # count before the sync (afterwards, the synced users don't match the querysets anymore)
        logger.info("Create individually new Brevo users (allowing the update flag to be set)")
        users_to_create_qs = User.objects.brevo_to_create()
        users_to_create_count = users_to_create_qs.count()
        brevo.create_new_brevo_contacts(users_to_create_qs, timezone.now())

        logger.info("Update existing Brevo contacts by batch")
        users_to_update = list(User.objects.brevo_to_update())
        users_unchanged_count = 0
        if not options["all"]:
            users_to_check_count = len(users_to_update)
            users_to_update = [user for user in users_to_update if user.has_brevo_data_changed()]
            users_unchanged_count = users_to_check_count - len(users_to_update)
        chunks = batched(users_to_update, brevo.CONTACT_BULK_UPDATE_SIZE)
        brevo.update_existing_brevo_contacts(chunks, timezone.now())

        end = time.time()
        logger.info(
            f"Synced Brevo contacts ({users_to_create_count} to create, {len(users_to_update)} to update, "
            f"{users_unchanged_count} unchanged) in {end - start:.2f} seconds"
        )
