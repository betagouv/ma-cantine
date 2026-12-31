import datetime

from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from data.factories import UserFactory


class LoginTest(APITestCase):
    def test_login_with_email_authenticates_session(self):
        user = UserFactory(email="user@example.com", email_confirmed=True)
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "USER@example.com", "password": "testPw1234#!"}
        login_response = self.client.post(url, payload)

        self.assertEqual(login_response.status_code, status.HTTP_302_FOUND)
        self.assertEqual(self.client.session.get("_auth_user_id"), str(user.id))

        logged_user_response = self.client.get(reverse("logged_user"))
        self.assertEqual(logged_user_response.status_code, status.HTTP_200_OK)
        self.assertEqual(logged_user_response.json().get("email"), user.email)

    def test_login_with_wrong_password_fails(self):
        user = UserFactory(email="user@example.com", email_confirmed=True)
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "user@example.com", "password": "wrongPassword!"}
        login_response = self.client.post(url, payload)

        self.assertEqual(login_response.status_code, status.HTTP_200_OK)  # form re-rendered with an error
        self.assertIsNone(self.client.session.get("_auth_user_id"))

    @override_settings(EMAIL_CONFIRMATION_REQUIRED_FROM=datetime.date(2027, 1, 1))
    def test_login_with_unconfirmed_email_still_works_for_accounts_created_before_the_rule(self):
        """
        The email confirmation is only required for the accounts created from EMAIL_CONFIRMATION_REQUIRED_FROM
        """
        user = UserFactory(
            email="unconfirmed@example.com",
            email_confirmed=False,
            date_joined=timezone.make_aware(datetime.datetime(2026, 12, 31, 12)),
        )
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "unconfirmed@example.com", "password": "testPw1234#!"}
        login_response = self.client.post(url, payload)

        self.assertEqual(login_response.status_code, status.HTTP_302_FOUND)
        self.assertEqual(self.client.session.get("_auth_user_id"), str(user.id))
        self.assertEqual(len(mail.outbox), 0)

    @override_settings(EMAIL_CONFIRMATION_REQUIRED_FROM=datetime.date(2027, 1, 1))
    def test_login_with_unconfirmed_email_fails_for_accounts_created_after_the_rule(self):
        """
        The user is not logged in, and the confirmation email is sent again
        """
        user = UserFactory(
            email="unconfirmed@example.com",
            email_confirmed=False,
            date_joined=timezone.make_aware(datetime.datetime(2027, 1, 1, 12)),
        )
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "unconfirmed@example.com", "password": "testPw1234#!"}
        login_response = self.client.post(url, payload)

        self.assertRedirects(
            login_response,
            reverse("registration_email_sent", kwargs={"email": user.email}) + "?source=connexion",
            status.HTTP_302_FOUND,
            fetch_redirect_response=False,
        )
        self.assertIsNone(self.client.session.get("_auth_user_id"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [user.email])
        self.assertEqual(mail.outbox[0].subject, "Confirmation de votre adresse email - ma cantine")

    @override_settings(EMAIL_CONFIRMATION_REQUIRED_FROM=None)
    def test_login_with_unconfirmed_email_fails_for_all_accounts_without_a_date(self):
        user = UserFactory(
            email="unconfirmed@example.com",
            email_confirmed=False,
            date_joined=timezone.make_aware(datetime.datetime(2020, 1, 1, 12)),
        )
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "unconfirmed@example.com", "password": "testPw1234#!"}
        login_response = self.client.post(url, payload)

        self.assertRedirects(
            login_response,
            reverse("registration_email_sent", kwargs={"email": user.email}) + "?source=connexion",
            status.HTTP_302_FOUND,
            fetch_redirect_response=False,
        )
        self.assertIsNone(self.client.session.get("_auth_user_id"))
        self.assertEqual(len(mail.outbox), 1)

    @override_settings(EMAIL_CONFIRMATION_REQUIRED_FROM=datetime.date(2027, 1, 1))
    def test_login_with_unconfirmed_email_and_wrong_password_does_not_send_the_confirmation_email(self):
        user = UserFactory(
            email="unconfirmed@example.com",
            email_confirmed=False,
            date_joined=timezone.make_aware(datetime.datetime(2027, 1, 1, 12)),
        )
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "unconfirmed@example.com", "password": "wrongPassword!"}
        login_response = self.client.post(url, payload)

        self.assertEqual(login_response.status_code, status.HTTP_200_OK)  # form re-rendered with an error
        self.assertIsNone(self.client.session.get("_auth_user_id"))
        self.assertEqual(len(mail.outbox), 0)

    @override_settings(EMAIL_CONFIRMATION_REQUIRED_FROM=datetime.date(2027, 1, 1))
    def test_login_with_confirmed_email_works_for_accounts_created_after_the_rule(self):
        user = UserFactory(
            email="confirmed@example.com",
            email_confirmed=True,
            date_joined=timezone.make_aware(datetime.datetime(2027, 1, 1, 12)),
        )
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "confirmed@example.com", "password": "testPw1234#!"}
        login_response = self.client.post(url, payload)

        self.assertEqual(login_response.status_code, status.HTTP_302_FOUND)
        self.assertEqual(self.client.session.get("_auth_user_id"), str(user.id))


@override_settings(AXES_FAILURE_LIMIT=3)
class LoginLockoutTest(TestCase):
    PASSWORD = "Mot-de-passe-123"

    def setUp(self):
        self.user = UserFactory(email="user@example.com", email_confirmed=True)
        self.user.set_password(self.PASSWORD)
        self.user.save()

    def login(self, username, password):
        return self.client.post(reverse("login"), {"username": username, "password": password})

    def test_user_is_locked_out_after_too_many_failures(self):
        for _ in range(3):
            self.login("user@example.com", "mauvais")

        response = self.login("user@example.com", self.PASSWORD)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)

    def test_email_case_variants_share_the_same_failure_counter(self):
        for username in ["user@example.com", "USER@example.com", " User@Example.com "]:
            self.login(username, "mauvais")

        response = self.login("uSeR@example.com", self.PASSWORD)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
