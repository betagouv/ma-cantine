import datetime
from unittest import mock

from django.test import TestCase, TransactionTestCase
from django.test.utils import override_settings
from django.utils import timezone
from freezegun import freeze_time
from sib_api_v3_sdk.rest import ApiException
from django.core.exceptions import ValidationError
from django.core.management import call_command

from common.tests.utils import date_in_campaign
from data.factories import CanteenFactory, UserFactory, DiagnosticFactory
from data.models import Canteen, User


class UserModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user_with_canteens = UserFactory()
        cls.user_without_canteens = UserFactory()

        cls.canteen_empty = CanteenFactory(
            managers=[cls.user_with_canteens],
            management_type=None,
            production_type=None,
            economic_model=None,
            skip_validations=True,
        )
        cls.canteen_groupe = CanteenFactory(
            production_type=Canteen.ProductionType.GROUPE,
            management_type=Canteen.ManagementType.DIRECT,
            economic_model=None,
            managers=[cls.user_with_canteens],
        )
        cls.canteen_centrale = CanteenFactory(
            production_type=Canteen.ProductionType.CENTRAL,
            management_type=Canteen.ManagementType.DIRECT,
            economic_model=Canteen.EconomicModel.PUBLIC,
            managers=[cls.user_with_canteens],
            skip_validations=True,
        )
        cls.canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            management_type=Canteen.ManagementType.DIRECT,
            economic_model=Canteen.EconomicModel.PUBLIC,
            groupe=cls.canteen_groupe,
            managers=[cls.user_with_canteens],
        )
        cls.canteen_site_armee = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE,
            management_type=Canteen.ManagementType.DIRECT,
            economic_model=Canteen.EconomicModel.PUBLIC,
            managers=[cls.user_with_canteens],
        )
        cls.canteen_site_concedee = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE,
            management_type=Canteen.ManagementType.CONCEDED,
            economic_model=Canteen.EconomicModel.PRIVATE,
            managers=[cls.user_with_canteens],
        )
        cls.canteen_site_deleted = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE,
            managers=[cls.user_with_canteens],
        )

        cls.canteen_centrale_diagnostic_teledeclared = DiagnosticFactory(year=2025, canteen=cls.canteen_centrale)
        cls.canteen_satellite_diagnostic = DiagnosticFactory(year=2025, canteen=cls.canteen_satellite)
        cls.canteen_site_armee_diagnostic = DiagnosticFactory(year=2025, canteen=cls.canteen_site_armee)
        cls.canteen_site_deleted_diagnostic = DiagnosticFactory(year=2025, canteen=cls.canteen_site_deleted)

        cls.canteen_site_deleted.delete()

        with freeze_time(date_in_campaign(2025)):
            cls.canteen_centrale_diagnostic_teledeclared.teledeclare(
                applicant=cls.user_with_canteens, skip_validations=True
            )  # legacy production_type: not valid anymore

        call_command("canteen_fill_declaration_donnees_year_field", year=2025)

    def test_boolean_fields_default(self):
        # before being saved (e.g. the Brevo contact created at signup)
        user = User(email="jean@example.com")
        for field in ["email_confirmed", "is_dev", "created_with_mcp", "opt_out_reminder_emails"]:
            with self.subTest(field=field):
                self.assertIs(getattr(user, field), False)

    @override_settings(EMAIL_CONFIRMATION_REQUIRED_FROM=datetime.date(2027, 1, 1))
    def test_model_property_must_confirm_email(self):
        before_the_rule = timezone.make_aware(datetime.datetime(2026, 12, 31, 12))
        after_the_rule = timezone.make_aware(datetime.datetime(2027, 1, 1, 12))
        for date_joined, email_confirmed, must_confirm_email in [
            (before_the_rule, False, False),
            (before_the_rule, True, False),
            (after_the_rule, False, True),
            (after_the_rule, True, False),
        ]:
            with self.subTest(date_joined=date_joined, email_confirmed=email_confirmed):
                user = UserFactory(date_joined=date_joined, email_confirmed=email_confirmed)
                self.assertEqual(user.must_confirm_email, must_confirm_email)

    @override_settings(EMAIL_CONFIRMATION_REQUIRED_FROM=None)
    def test_model_property_must_confirm_email_without_a_date(self):
        long_ago = timezone.make_aware(datetime.datetime(2020, 1, 1, 12))
        for email_confirmed, must_confirm_email in [(False, True), (True, False)]:
            with self.subTest(email_confirmed=email_confirmed):
                user = UserFactory(date_joined=long_ago, email_confirmed=email_confirmed)
                self.assertEqual(user.must_confirm_email, must_confirm_email)

    def test_queryset_brevo_to_create(self):
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(User.objects.brevo_to_create().count(), 2)

    def test_queryset_brevo_to_update(self):
        # No users have brevo_last_update_date set yet
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(User.objects.brevo_to_update().count(), 0)

        # Set brevo_last_update_date for the first user
        now = timezone.now()
        User.objects.filter(id=self.user_with_canteens.id).update(brevo_last_update_date=now)
        self.assertEqual(User.objects.brevo_to_update().count(), 0)

        # Set brevo_last_update_date for the other user to 2 days ago
        two_days_ago = timezone.now() - timezone.timedelta(days=2)
        User.objects.filter(id=self.user_without_canteens.id).update(brevo_last_update_date=two_days_ago)
        self.assertEqual(User.objects.brevo_to_update().count(), 1)

        # delete the other user from brevo
        User.objects.filter(id=self.user_without_canteens.id).update(brevo_is_deleted=True)
        self.assertEqual(User.objects.brevo_to_update().count(), 0)

    def test_queryset_brevo_to_create_excludes_inactive_users(self):
        User.objects.filter(id=self.user_without_canteens.id).update(is_active=False)
        self.assertEqual(list(User.objects.brevo_to_create()), [self.user_with_canteens])

    def test_queryset_brevo_to_update_excludes_inactive_users(self):
        two_days_ago = timezone.now() - timezone.timedelta(days=2)
        User.objects.update(brevo_last_update_date=two_days_ago)
        self.assertEqual(User.objects.brevo_to_update().count(), 2)

        User.objects.filter(id=self.user_without_canteens.id).update(is_active=False)
        self.assertEqual(list(User.objects.brevo_to_update()), [self.user_with_canteens])

        # reactivated: synced again
        User.objects.filter(id=self.user_without_canteens.id).update(is_active=True)
        self.assertEqual(User.objects.brevo_to_update().count(), 2)

    def test_queryset_brevo_to_update_threshold(self):
        # synced last night, slightly less than 24h ago (the cron start time varies): to update
        almost_one_day_ago = timezone.now() - timezone.timedelta(hours=24) + timezone.timedelta(seconds=1)
        User.objects.filter(id=self.user_with_canteens.id).update(brevo_last_update_date=almost_one_day_ago)
        self.assertEqual(list(User.objects.brevo_to_update()), [self.user_with_canteens])

        # synced a few hours ago (e.g. command run again manually): not to update
        six_hours_ago = timezone.now() - timezone.timedelta(hours=6)
        User.objects.filter(id=self.user_with_canteens.id).update(brevo_last_update_date=six_hours_ago)
        self.assertEqual(User.objects.brevo_to_update().count(), 0)

    def test_queryset_annotate_with_totp_device(self):
        user_qs = User.objects.annotate_with_totp_device()

        user_with_canteens = user_qs.get(id=self.user_with_canteens.id)

        self.assertFalse(user_with_canteens.has_totp_device)
        self.assertEqual(user_with_canteens.totp_device_count, 0)

        # Add 2 TOTP devices to the user
        from django_otp.plugins.otp_totp.models import TOTPDevice

        self.user_with_canteens.is_staff = True
        self.user_with_canteens.save(update_fields=["is_staff"])
        TOTPDevice.objects.create(user=self.user_with_canteens, name="test1", confirmed=True)
        TOTPDevice.objects.create(user=self.user_with_canteens, name="test2", confirmed=False)

        user_qs = User.objects.annotate_with_totp_device()
        user_with_canteens = user_qs.get(id=self.user_with_canteens.id)
        self.assertTrue(user_with_canteens.has_totp_device)
        self.assertEqual(user_with_canteens.totp_device_count, 2)

    def test_queryset_with_canteen_stats(self):
        user_qs = User.objects.with_canteen_stats()

        user_with_canteens = user_qs.get(id=self.user_with_canteens.id)
        user_without_canteens = user_qs.get(id=self.user_without_canteens.id)

        self.assertEqual(user_with_canteens.nb_cantines, 6)
        self.assertEqual(user_with_canteens.nb_cantines_groupe, 1 + 1)
        self.assertEqual(user_with_canteens.nb_cantines_site, 2)
        self.assertEqual(user_with_canteens.nb_cantines_satellite, 1)
        self.assertEqual(user_with_canteens.nb_cantines_gestion_concedee, 1)

        self.assertEqual(user_without_canteens.nb_cantines, 0)
        self.assertEqual(user_without_canteens.nb_cantines_groupe, 0)
        self.assertEqual(user_without_canteens.nb_cantines_site, 0)
        self.assertEqual(user_without_canteens.nb_cantines_satellite, 0)
        self.assertEqual(user_without_canteens.nb_cantines_gestion_concedee, 0)

    def test_queryset_with_canteen_diagnostic_stats(self):
        user_qs = User.objects.with_canteen_diagnostic_stats()

        user_with_canteens = user_qs.get(id=self.user_with_canteens.id)
        user_without_canteens = user_qs.get(id=self.user_without_canteens.id)

        self.assertEqual(user_with_canteens.nb_cantines_bilan_2025, 3)
        self.assertEqual(user_with_canteens.nb_cantines_bilan_todo_2025, 3)  # nb_cantines - nb_bilans_2025
        self.assertEqual(user_with_canteens.nb_cantines_td_2025, 1)  # canteen_centrale
        self.assertEqual(user_with_canteens.nb_cantines_td_todo_2025, 5)  # nb_cantines - nb_td_2025

        self.assertEqual(user_without_canteens.nb_cantines_bilan_2025, 0)
        self.assertEqual(user_without_canteens.nb_cantines_bilan_todo_2025, 0)
        self.assertEqual(user_without_canteens.nb_cantines_td_2025, 0)
        self.assertEqual(user_without_canteens.nb_cantines_td_todo_2025, 0)

    def test_queryset_with_canteen_stats_and_diagnostic_stats_single_query(self):
        # annotations only: no prefetch of the canteens & diagnostics
        with self.assertNumQueries(1):
            list(User.objects.with_canteen_stats().with_canteen_diagnostic_stats())

    def test_model_method_update_data_without_save(self):
        user_qs = User.objects.with_canteen_stats().with_canteen_diagnostic_stats()
        user_with_canteens = user_qs.get(id=self.user_with_canteens.id)
        user_with_canteens.update_data(with_save=False)
        self.assertEqual(user_with_canteens.data["nb_cantines"], 6)  # in memory
        user_with_canteens.refresh_from_db()
        self.assertIsNone(user_with_canteens.data)  # not saved

    def test_model_method_update_data(self):
        self.assertIsNone(self.user_with_canteens.data)

        user_qs = User.objects.with_canteen_stats().with_canteen_diagnostic_stats()
        self.user_with_canteens = user_qs.get(id=self.user_with_canteens.id)
        self.user_with_canteens.update_data()
        self.user_with_canteens.refresh_from_db()

        self.assertEqual(self.user_with_canteens.data["nb_cantines"], 6)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_groupe"], 1 + 1)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_site"], 2)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_satellite"], 1)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_gestion_concedee"], 1)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_bilan_2025"], 3)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_bilan_todo_2025"], 3)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_td_2025"], 1)
        self.assertEqual(self.user_with_canteens.data["nb_cantines_td_todo_2025"], 5)

        self.user_without_canteens = user_qs.get(id=self.user_without_canteens.id)
        self.user_without_canteens.update_data()
        self.user_without_canteens.refresh_from_db()

        self.assertEqual(self.user_without_canteens.data["nb_cantines"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_groupe"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_site"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_satellite"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_gestion_concedee"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_bilan_2025"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_bilan_todo_2025"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_td_2025"], 0)
        self.assertEqual(self.user_without_canteens.data["nb_cantines_td_todo_2025"], 0)


class UserModelSaveTest(TransactionTestCase):
    @classmethod
    def setUpTestData(cls):
        pass

    def test_email_unique(self):
        UserFactory(email="user@example.com")
        with self.assertRaises(Exception):
            UserFactory(email="user@example.com")

    def test_email_normalized_on_save(self):
        user = UserFactory(email="user@example.com ")
        self.assertEqual(user.email, "user@example.com")

    def test_email_lower_on_save(self):
        user = UserFactory(email="USER@EXAMPLE.COM")
        self.assertEqual(user.email, "user@example.com")

    def test_email_lower_unique_on_save(self):
        UserFactory(email="user@example.com")
        # some old users have capital letters in their email
        user_duplicate = UserFactory()
        User.objects.filter(id=user_duplicate.id).update(email="USER@EXAMPLE.COM")
        user_duplicate.refresh_from_db()
        # email will not be set to lower
        user_duplicate.save()
        # change email. this time it will conflict
        user_duplicate.email = "USER@example.com"
        with self.assertRaises(Exception):
            user_duplicate.save()

    def test_user_dirty_fields_on_save(self):
        user = UserFactory(email="user1@example.com")
        self.assertFalse(user.is_dirty())
        self.assertEqual(user.get_dirty_fields(), {})

        user.email = "user1@example.com"  # same email
        self.assertFalse(user.is_dirty())
        self.assertEqual(user.get_dirty_fields(), {})

        user.email = "user2@example.com"  # different email
        self.assertTrue(user.is_dirty())
        self.assertEqual(user.get_dirty_fields(), {"email": "user1@example.com"})

        user.save()
        self.assertEqual(user.email, "user2@example.com")
        self.assertFalse(user.is_dirty())
        self.assertEqual(user.get_dirty_fields(), {})

    def test_update_brevo_fields_on_save(self):
        user = UserFactory(email="user1@example.com", brevo_last_update_date=timezone.now(), brevo_is_deleted=True)
        user.email = "user2@example.com"  # different email
        user.save()
        user.refresh_from_db()

        self.assertEqual(user.brevo_last_update_date, None)
        self.assertFalse(user.brevo_is_deleted)


class UserStaffSuperuserTest(TestCase):
    def test_cannot_create_superuser_without_staff(self):
        user = UserFactory.build(is_staff=False, is_superuser=True)
        self.assertRaises(ValidationError, user.save)

    def test_can_set_user_to_superuser_if_staff(self):
        user = UserFactory.build(is_staff=True, is_superuser=False)
        user.save()
        self.assertFalse(user.is_superuser)

        user.is_superuser = True
        user.save()
        self.assertTrue(user.is_superuser)

    def test_user_factory_skip_validations(self):
        # without skip_validations
        self.assertRaises(ValidationError, UserFactory, is_staff=False, is_superuser=True)

        # with skip_validations
        user = UserFactory(is_staff=False, is_superuser=True, skip_validations=True)
        user.refresh_from_db()
        self.assertTrue(user.is_superuser)


class UserTOTPDeviceTest(TestCase):
    def test_can_create_and_save_non_staff_without_totp_device(self):
        user = UserFactory.build(is_staff=False, is_superuser=False)
        user.save()
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_cannot_add_totp_device_to_user_non_staff(self):
        from django_otp.plugins.otp_totp.models import TOTPDevice

        user = UserFactory.build(is_staff=False, is_superuser=False)
        user.save()
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

        self.assertRaises(ValidationError, TOTPDevice.objects.create, user=user, name="test-device")

    def test_can_create_and_save_staff_without_totp_device(self):
        user = UserFactory.build(is_staff=True, is_superuser=False)
        user.save()
        self.assertFalse(user.is_superuser)

    def test_can_add_totp_device_to_user_staff(self):
        from django_otp.plugins.otp_totp.models import TOTPDevice

        user = UserFactory.build(is_staff=True, is_superuser=False)
        user.save()
        self.assertFalse(user.is_superuser)

        device = TOTPDevice.objects.create(user=user, name="test-device")
        self.assertEqual(device.user, user)

    def test_can_create_and_save_superuser_without_totp_device(self):
        from django_otp.plugins.otp_totp.models import TOTPDevice

        user = UserFactory.build(is_staff=True, is_superuser=False)
        user.save()
        self.assertTrue(user.is_staff)
        self.assertFalse(user.is_superuser)

        user.is_superuser = True
        user.save()
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)

        device = TOTPDevice.objects.create(user=user, name="test-device")
        self.assertEqual(device.user, user)


@override_settings(ENVIRONMENT="prod")
@mock.patch("macantine.brevo.contacts_api_instance.create_contact")
class UserBrevoContactCreationTest(TestCase):
    def test_user_creation_creates_brevo_contact(self, create_contact_mock):
        user = UserFactory(email="jean@example.com")

        create_contact_mock.assert_called_once()
        self.assertEqual(create_contact_mock.call_args[0][0].email, "jean@example.com")
        user.refresh_from_db()
        self.assertIsNotNone(user.brevo_last_update_date)

    @override_settings(ENVIRONMENT="staging")
    def test_user_creation_outside_prod_does_not_create_brevo_contact(self, create_contact_mock):
        user = UserFactory()

        create_contact_mock.assert_not_called()
        user.refresh_from_db()
        self.assertIsNone(user.brevo_last_update_date)

    def test_user_creation_brevo_error_does_not_block_creation(self, create_contact_mock):
        create_contact_mock.side_effect = Exception("Brevo error")
        user = UserFactory()

        create_contact_mock.assert_called_once()
        user.refresh_from_db()
        self.assertIsNone(user.brevo_last_update_date)  # the nightly sync will retry

    def test_user_creation_brevo_contact_with_boolean_fields(self, create_contact_mock):
        # not UserFactory (sets is_dev explicitly): the model defaults are used
        user = User.objects.create_user(email="jean@example.com", password="mot-de-passe-123")

        attributes = create_contact_mock.call_args[0][0].attributes
        self.assertIs(attributes["MA_CANTINE_COMPTE_DEV"], False)
        user.refresh_from_db()
        self.assertEqual(user.brevo_snapshot, attributes)
        self.assertFalse(user.has_brevo_data_changed())

    def test_user_update_does_not_create_brevo_contact(self, create_contact_mock):
        user = UserFactory()
        create_contact_mock.reset_mock()

        user.first_name = "Jean"
        user.save()
        create_contact_mock.assert_not_called()


@override_settings(ENVIRONMENT="prod")
@mock.patch("macantine.brevo.contacts_api_instance.delete_contact")
@mock.patch("macantine.brevo.contacts_api_instance.create_contact")
class UserBrevoContactDeletionTest(TestCase):
    def test_user_deletion_deletes_brevo_contact(self, create_contact_mock, delete_contact_mock):
        user = UserFactory(email="jean@example.com")  # synced on creation (prod)
        User.objects.get(id=user.id).delete()  # reloaded (like in the admin): brevo_last_update_date is set

        delete_contact_mock.assert_called_once_with("jean@example.com")

    def test_user_never_synced_deletion_does_not_call_brevo(self, create_contact_mock, delete_contact_mock):
        create_contact_mock.side_effect = Exception("Brevo error")  # not synced
        user = UserFactory()
        User.objects.get(id=user.id).delete()

        delete_contact_mock.assert_not_called()

    @override_settings(ENVIRONMENT="staging")
    def test_user_deletion_outside_prod_does_not_call_brevo(self, create_contact_mock, delete_contact_mock):
        user = UserFactory()
        User.objects.filter(id=user.id).update(brevo_last_update_date=timezone.now())
        User.objects.get(id=user.id).delete()

        delete_contact_mock.assert_not_called()

    def test_user_deletion_brevo_error_does_not_block_deletion(self, create_contact_mock, delete_contact_mock):
        for error in [ApiException(status=404, reason="Not Found"), ApiException(status=500), Exception("Brevo")]:
            with self.subTest(error=error):
                delete_contact_mock.reset_mock()
                delete_contact_mock.side_effect = error
                user = UserFactory()
                User.objects.get(id=user.id).delete()

                delete_contact_mock.assert_called_once()
                self.assertFalse(User.objects.filter(id=user.id).exists())
