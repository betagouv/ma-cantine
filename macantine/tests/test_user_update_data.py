from unittest import mock

from django.core.management import call_command
from django.test import TestCase

from data.factories import CanteenFactory, UserFactory
from data.models import Canteen, User


class UserUpdateDataCommandTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user_with_canteens = UserFactory()
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, managers=[cls.user_with_canteens])
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, managers=[cls.user_with_canteens])
        cls.user_without_canteen = UserFactory()
        cls.user_other = UserFactory()

    @mock.patch("macantine.management.commands.user_update_data.BATCH_SIZE", 2)
    def test_update_data_by_batches(self):
        # 3 users, batches of 2: the last (incomplete) batch is also saved
        call_command("user_update_data")

        user_with_canteens = User.objects.get(id=self.user_with_canteens.id)
        self.assertEqual(user_with_canteens.data["nb_cantines"], 2)
        self.assertEqual(user_with_canteens.data["nb_cantines_site"], 1)
        self.assertEqual(user_with_canteens.data["nb_cantines_satellite"], 1)
        self.assertIn("modification_date", user_with_canteens.data)
        for user_id in [self.user_without_canteen.id, self.user_other.id]:
            user = User.objects.get(id=user_id)
            self.assertEqual(user.data["nb_cantines"], 0)

    def test_update_data_skips_user_save(self):
        # bulk_update: no User.save() (validations, avatar optimization...)
        with mock.patch.object(User, "save") as save_mock:
            call_command("user_update_data")
        save_mock.assert_not_called()
        self.assertEqual(User.objects.filter(data__isnull=True).count(), 0)

    def test_update_data_only_if_changed(self):
        call_command("user_update_data")
        user = User.objects.get(id=self.user_with_canteens.id)
        modification_date = user.data["modification_date"]
        other_user_modification_date = User.objects.get(id=self.user_other.id).data["modification_date"]

        # nothing changed: the user is not saved again
        with mock.patch.object(User.objects, "bulk_update") as bulk_update_mock:
            call_command("user_update_data")
        bulk_update_mock.assert_not_called()
        self.assertEqual(User.objects.get(id=self.user_with_canteens.id).data["modification_date"], modification_date)

        # a new canteen: only this user is updated
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, managers=[self.user_with_canteens])
        call_command("user_update_data")
        user = User.objects.get(id=self.user_with_canteens.id)
        self.assertEqual(user.data["nb_cantines"], 3)
        self.assertNotEqual(user.data["modification_date"], modification_date)
        other_user = User.objects.get(id=self.user_other.id)
        self.assertEqual(other_user.data["modification_date"], other_user_modification_date)

    def test_update_data_new_stats_field(self):
        # e.g. a new campaign year in DATA_CANTEEN_DIAGNOSTIC_FIELDS: missing in the stored data, so updated
        call_command("user_update_data")
        user = User.objects.get(id=self.user_without_canteen.id)
        data = {key: value for key, value in user.data.items() if key != "nb_cantines_td_2025"}
        User.objects.filter(id=user.id).update(data=data)

        call_command("user_update_data")
        self.assertEqual(User.objects.get(id=user.id).data["nb_cantines_td_2025"], 0)
