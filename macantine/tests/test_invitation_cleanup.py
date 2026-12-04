from django.core.management import call_command
from django.test import TestCase

from data.factories import CanteenFactory, InvitationFactory
from data.models import Canteen, Invitation


class InvitationCleanupCommandTest(TestCase):
    def setUp(self):
        self.invitation = InvitationFactory()

    def run_command(self, apply=True):
        call_command("invitation_cleanup", apply=apply)
        self.invitation.refresh_from_db()

    def assertCancelled(self):
        self.assertEqual(self.invitation.status, Invitation.Status.CANCELLED)
        self.assertIsNone(self.invitation.answer_user)
        self.assertIsNotNone(self.invitation.answer_date)

    def test_valid_pending_invitation_is_not_cancelled(self):
        self.run_command()
        self.assertEqual(self.invitation.status, Invitation.Status.SENT)
        self.assertIsNone(self.invitation.answer_date)

    def test_cancel_if_invited_canteen_linked_to_a_groupe(self):
        # e.g. linked by an import, not by accepting the invitation
        other_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        Canteen.objects.filter(pk=self.invitation.invited_canteen_id).update(groupe=other_groupe)
        self.run_command()
        self.assertCancelled()

    def test_cancel_if_invited_canteen_deleted(self):
        self.invitation.invited_canteen.delete()
        self.run_command()
        self.assertCancelled()

    def test_cancel_if_groupe_deleted(self):
        self.invitation.creation_canteen.delete()
        self.run_command()
        self.assertCancelled()

    def test_cancel_if_groupe_not_a_groupe_anymore(self):
        Canteen.objects.filter(pk=self.invitation.creation_canteen_id).update(
            production_type=Canteen.ProductionType.ON_SITE
        )
        self.run_command()
        self.assertCancelled()

    def test_cancel_if_invited_canteen_not_a_satellite_or_site_anymore(self):
        Canteen.objects.filter(pk=self.invitation.invited_canteen_id).update(
            production_type=Canteen.ProductionType.GROUPE
        )
        self.run_command()
        self.assertCancelled()

    def test_answered_invitation_is_not_changed(self):
        self.invitation.decline(user=None)
        answer_date = self.invitation.answer_date
        self.invitation.invited_canteen.delete()
        self.run_command()
        self.assertEqual(self.invitation.status, Invitation.Status.DECLINED)
        self.assertEqual(self.invitation.answer_date, answer_date)

    def test_dry_run(self):
        self.invitation.invited_canteen.delete()
        self.run_command(apply=False)
        self.assertEqual(self.invitation.status, Invitation.Status.SENT)
