from unittest import mock

from django.contrib.auth import get_user_model
from django.test.utils import override_settings
from rest_framework.test import APITestCase

from data.factories import UserFactory
from web.views import OIDCAuthorizeView


class MonComptePropGetOrCreateUserTest(APITestCase):
    def test_creates_user_despite_special_chars_in_family_name(self):
        mcp_data = {
            "sub": "12345",
            "email": "test@example.com",
            "given_name": "Jean",
            "family_name": "D'Angelo De La Crüz",
            "phone_number": "0600000000",
            "organizations": [],
        }
        user = OIDCAuthorizeView.get_or_create_user(mcp_data)
        user.full_clean(exclude=["password"])  # should not raise
        self.assertTrue(get_user_model().objects.filter(pk=user.pk).exists())
        self.assertEqual(user.email, "test@example.com")
        self.assertEqual(user.last_name, "D'Angelo De La Crüz")


class MonCompteProEmailConfirmedTest(APITestCase):
    mcp_data = {
        "sub": "12345",
        "email": "jean@example.com",
        "given_name": "Jean",
        "family_name": "Dupont",
        "organizations": [],
    }

    def test_new_user_has_email_confirmed(self):
        user = OIDCAuthorizeView.get_or_create_user(self.mcp_data)
        user.refresh_from_db()
        self.assertTrue(user.created_with_mcp)
        self.assertTrue(user.email_confirmed)

    def test_existing_user_found_by_email_gets_email_confirmed(self):
        existing_user = UserFactory(email="jean@example.com", email_confirmed=False)
        user = OIDCAuthorizeView.get_or_create_user(self.mcp_data)
        self.assertEqual(user.pk, existing_user.pk)
        user.refresh_from_db()
        self.assertEqual(user.mcp_id, "12345")
        self.assertTrue(user.email_confirmed)

    def test_existing_user_found_by_mcp_id_gets_email_confirmed(self):
        existing_user = UserFactory(email="Jean@Example.com", mcp_id="12345", email_confirmed=False)
        user = OIDCAuthorizeView.get_or_create_user(self.mcp_data)
        self.assertEqual(user.pk, existing_user.pk)
        user.refresh_from_db()
        self.assertTrue(user.email_confirmed)

    def test_existing_user_found_by_mcp_id_with_another_email_stays_unconfirmed(self):
        # the user changed their email in ma cantine: MonComptePro didn't verify the new one
        existing_user = UserFactory(email="jean.dupont@example.com", mcp_id="12345", email_confirmed=False)
        user = OIDCAuthorizeView.get_or_create_user(self.mcp_data)
        self.assertEqual(user.pk, existing_user.pk)
        user.refresh_from_db()
        self.assertFalse(user.email_confirmed)


class MonCompteProBrevoContactTest(APITestCase):
    @override_settings(ENVIRONMENT="prod")
    @mock.patch("macantine.brevo.contacts_api_instance.create_contact")
    def test_new_user_creates_brevo_contact(self, create_contact_mock):
        mcp_data = {"sub": "12345", "email": "jean@example.com", "given_name": "Jean", "family_name": "Dupont"}
        user = OIDCAuthorizeView.get_or_create_user(mcp_data)

        create_contact_mock.assert_called_once()
        self.assertEqual(create_contact_mock.call_args[0][0].email, "jean@example.com")
        user.refresh_from_db()
        self.assertIsNotNone(user.brevo_last_update_date)
