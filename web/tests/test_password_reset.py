import re

from django.contrib.auth import tokens
from django.core import mail
from django.test import TestCase, override_settings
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
        # the link sometimes gets broken in the middle of the token that has a hyphen, avoid this by replacing the line break
        no_line_break = mail.outbox[0].body.replace("-\n", "-")
        matches = re.findall(r"nouveau-mot-de-passe\/(?P<uidb64>.*)\/(?P<token>.*)", no_line_break)
        self.assertEqual(len(matches), 1)
        return matches[0]

    def open_password_reset_link(self, uidb64, token):
        return self.client.get(reverse("password_reset_confirm", kwargs={"uidb64": uidb64, "token": token}))

    @override_settings(PROTOCOL="https", HOSTNAME="ma-cantine.example.org")
    def test_password_reset_email(self):
        uidb64, token = self.request_password_reset_link()

        email = mail.outbox[0]
        self.assertEqual(email.to, [self.user.email])
        self.assertEqual(email.subject, "Réinitialisation de votre mot de passe - ma cantine")
        link = "https://ma-cantine.example.org" + reverse(
            "password_reset_confirm", kwargs={"uidb64": uidb64, "token": token}
        )
        # text version
        self.assertIn(link, email.body.replace("-\n", "-"))
        self.assertIn("Ce lien n'est valable que 60 minutes.", email.body)
        # html version (same layout as our other emails)
        self.assertEqual(len(email.alternatives), 1)
        html_content, mimetype = email.alternatives[0]
        self.assertEqual(mimetype, "text/html")
        self.assertIn(f'<a href="{link}">', html_content)
        self.assertIn("L'équipe ma cantine", html_content)

    def test_password_reset_for_unknown_email_looks_like_success(self):
        response = self.client.post(reverse("password_reset"), {"email": "unknown@example.com"})
        self.assertRedirects(response, reverse("password_reset_done"), fetch_redirect_response=False)
        self.assertEqual(len(mail.outbox), 0)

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

    def test_password_reset_confirms_the_user_email(self):
        """The user clicked on the link received by email: their email is confirmed"""
        self.assertFalse(self.user.email_confirmed)
        uidb64, token = self.request_password_reset_link()

        response = self.open_password_reset_link(uidb64, token)
        # opening the link is not enough: the password must be reset
        self.user.refresh_from_db()
        self.assertFalse(self.user.email_confirmed)

        response = self.client.post(
            response.url, {"new_password1": self.NEW_PASSWORD, "new_password2": self.NEW_PASSWORD}
        )
        self.assertRedirects(response, reverse("password_reset_complete"), fetch_redirect_response=False)
        self.user.refresh_from_db()
        self.assertTrue(self.user.email_confirmed)

    def test_invalid_password_reset_link_does_not_confirm_the_user_email(self):
        uidb64 = urlsafe_base64_encode(force_bytes(self.user.pk))

        response = self.open_password_reset_link(uidb64, "not-a-valid-token")
        self.assertFalse(response.context["validlink"])
        self.client.post(
            reverse("password_reset_confirm", kwargs={"uidb64": uidb64, "token": "set-password"}),
            {"new_password1": self.NEW_PASSWORD, "new_password2": self.NEW_PASSWORD},
        )

        self.user.refresh_from_db()
        self.assertFalse(self.user.email_confirmed)
        self.assertFalse(self.user.check_password(self.NEW_PASSWORD))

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
            self.assertRedirects(response, "/v2/tableau-de-bord?email-confirme=true", fetch_redirect_response=False)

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
