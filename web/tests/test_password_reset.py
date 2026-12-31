import re

from django.contrib.auth import tokens
from django.core import mail
from django.test import TestCase
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from freezegun import freeze_time
from rest_framework import status

from data.factories import UserFactory
from web.tokens import password_reset_link_token_generator


class PasswordResetTest(TestCase):
    NEW_PASSWORD = "nouveauPw1234#!"

    def setUp(self):
        self.user = UserFactory(email="user@example.com")
        self.user.set_password("testPw1234#!")
        self.user.save(update_fields=["password"])

    def request_password_reset_link(self):
        """Returns the uidb64 & token of the link sent by email"""
        response = self.client.post(reverse("password_reset"), {"email": self.user.email})
        self.assertRedirects(response, reverse("password_reset_done"), fetch_redirect_response=False)
        self.assertEqual(len(mail.outbox), 1)
        matches = re.findall(r"nouveau-mot-de-passe\/(?P<uidb64>.*)\/(?P<token>.*)", mail.outbox[0].body)
        self.assertEqual(len(matches), 1)
        return matches[0]

    def open_password_reset_link(self, uidb64, token):
        return self.client.get(reverse("password_reset_confirm", kwargs={"uidb64": uidb64, "token": token}))

    def test_password_reset_link_works_within_the_hour(self):
        with freeze_time("2027-01-04 10:00:00"):
            uidb64, token = self.request_password_reset_link()

        with freeze_time("2027-01-04 10:59:00"):
            response = self.open_password_reset_link(uidb64, token)
            # a valid link redirects to the form (the token is moved to the session)
            self.assertEqual(response.status_code, status.HTTP_302_FOUND)
            response = self.client.post(
                response.url, {"new_password1": self.NEW_PASSWORD, "new_password2": self.NEW_PASSWORD}
            )
            self.assertRedirects(response, reverse("password_reset_complete"), fetch_redirect_response=False)

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password(self.NEW_PASSWORD))

    def test_password_reset_link_expires_after_one_hour(self):
        with freeze_time("2027-01-04 10:00:00"):
            uidb64, token = self.request_password_reset_link()

        with freeze_time("2027-01-04 11:01:00"):
            response = self.open_password_reset_link(uidb64, token)
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            self.assertFalse(response.context["validlink"])

    def test_email_confirmation_token_is_not_a_password_reset_token(self):
        uidb64 = urlsafe_base64_encode(force_bytes(self.user.pk))
        token = tokens.default_token_generator.make_token(self.user)

        response = self.open_password_reset_link(uidb64, token)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(response.context["validlink"])


class EmailConfirmationLinkLifetimeTest(TestCase):
    def test_email_confirmation_link_still_works_after_one_hour(self):
        """The password reset link lifetime does not apply to the email confirmation links"""
        user = UserFactory(email="to-confirm@example.com", email_confirmed=False)
        uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
        with freeze_time("2027-01-04 10:00:00"):
            token = tokens.default_token_generator.make_token(user)

        with freeze_time("2027-01-05 10:00:00"):
            response = self.client.get(reverse("activate", kwargs={"uidb64": uidb64, "token": token}))
            self.assertRedirects(response, reverse("app"), fetch_redirect_response=False)

        user.refresh_from_db()
        self.assertTrue(user.email_confirmed)

    def test_password_reset_token_is_not_an_email_confirmation_token(self):
        user = UserFactory(email="to-confirm@example.com", email_confirmed=False)
        uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
        token = password_reset_link_token_generator.make_token(user)

        response = self.client.get(reverse("activate", kwargs={"uidb64": uidb64, "token": token}))
        self.assertRedirects(response, reverse("invalid_token"), fetch_redirect_response=False)
        user.refresh_from_db()
        self.assertFalse(user.email_confirmed)
