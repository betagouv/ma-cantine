import logging

from django.utils import timezone

from common.utils.commands import MaCantineBaseCommand
from data.models import Invitation

logger = logging.getLogger(__name__)


class Command(MaCantineBaseCommand):
    """
    Cancel the pending ADD_SATELLITE invitations that can never be accepted
    (see InvitationQuerySet.pending_cannot_be_accepted)
    - answer_user is empty: cancelled by the platform, not by a user

    Usage:
    - python manage.py invitation_cleanup
    - python manage.py invitation_cleanup --apply
    """

    help = "Cancel the pending invitations that can never be accepted"

    def add_arguments(self, parser):
        parser.add_argument(
            "--apply",
            action="store_true",
            help="To apply changes, otherwise just show what would be done (dry run).",
            default=False,
        )

    def handle(self, *args, **options):
        apply = options["apply"]
        logger.info(f"Start task: invitation_cleanup (apply={apply})")

        invitations = Invitation.objects.pending_cannot_be_accepted()

        if not apply:
            logger.info("Dry run mode, no changes will be applied.")
            logger.info(f"Invitations to cancel: {invitations.count()}")
            return

        now = timezone.now()
        # update(): skips the validations (the canteens are not valid anymore, that's the point)
        count = invitations.update(
            status=Invitation.Status.CANCELLED, answer_user=None, answer_date=now, modification_date=now
        )
        logger.info(f"Invitations cancelled: {count}")
