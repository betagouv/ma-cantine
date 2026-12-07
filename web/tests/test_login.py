from django.test import TestCase, override_settings
from django.urls import reverse
from rest_framework import status

from data.factories import UserFactory


@override_settings(AXES_FAILURE_LIMIT=3)
class LoginLockoutTest(TestCase):
    PASSWORD = "Mot-de-passe-123"

    def setUp(self):
        self.user = UserFactory(email="user@example.com")
        self.user.set_password(self.PASSWORD)
        self.user.save()

    def login(self, username, password):
        return self.client.post(reverse("login"), {"username": username, "password": password})

    def test_can_login_with_any_email_case(self):
        response = self.login("User@Example.com", self.PASSWORD)
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)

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
