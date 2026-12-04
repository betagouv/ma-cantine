import logging

from django.db.models import Q
from django.utils import timezone

from common.utils.commands import MaCantineBaseCommand
from data.models import Canteen, Invitation

logger = logging.getLogger(__name__)


def invitation_cannot_be_accepted_query():
    """
    Pending ADD_SATELLITE invitations that can never be accepted (the canteens changed since it was sent):
    - the invited canteen was linked to a groupe another way (import, link endpoint...)
    - the groupe or the invited canteen was deleted
    - the groupe is not a groupe anymore, or the invited canteen is not a satellite or a site anymore
    """
    return (
        Q(invited_canteen__groupe__isnull=False)
        | Q(creation_canteen__deletion_date__isnull=False)
        | Q(invited_canteen__deletion_date__isnull=False)
        | ~Q(creation_canteen__production_type=Canteen.ProductionType.GROUPE)
        | ~Q(
            invited_canteen__production_type__in=[
                Canteen.ProductionType.ON_SITE_CENTRAL,
                Canteen.ProductionType.ON_SITE,
            ]
        )
    )


class Command(MaCantineBaseCommand):
    """
    Cancel the pending ADD_SATELLITE invitations that can never be accepted
    (see invitation_cannot_be_accepted_query)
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

        invitations = Invitation.objects.filter(
            invitation_cannot_be_accepted_query(),
            category=Invitation.Category.ADD_SATELLITE,
            status=Invitation.Status.SENT,
        )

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
