from django.test import TestCase, override_settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from data.factories import UserFactory


class LoginTest(APITestCase):
    def test_login_with_email_authenticates_session(self):
        user = UserFactory(email="user@example.com")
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
        user = UserFactory(email="user@example.com")
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "user@example.com", "password": "wrongPassword!"}
        login_response = self.client.post(url, payload)

        self.assertEqual(login_response.status_code, status.HTTP_200_OK)  # form re-rendered with an error
        self.assertIsNone(self.client.session.get("_auth_user_id"))

    def test_login_with_unconfirmed_email_still_works(self):
        """
        email_confirmed is not currently a login gate (only Django's is_active is):
        documenting this on purpose so a future change to that behavior is a deliberate one.
        """
        user = UserFactory(email="unconfirmed@example.com", email_confirmed=False)
        user.set_password("testPw1234#!")
        user.save(update_fields=["password"])

        url = reverse("login")
        payload = {"username": "unconfirmed@example.com", "password": "testPw1234#!"}
        login_response = self.client.post(url, payload)

        self.assertEqual(login_response.status_code, status.HTTP_302_FOUND)
        self.assertEqual(self.client.session.get("_auth_user_id"), str(user.id))


@override_settings(AXES_FAILURE_LIMIT=3)
class LoginLockoutTest(TestCase):
    PASSWORD = "Mot-de-passe-123"

    def setUp(self):
        self.user = UserFactory(email="user@example.com")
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
