from unittest.mock import patch

import requests_mock
import sib_api_v3_sdk
from django.test.utils import override_settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


@requests_mock.Mocker()
@override_settings(ENVIRONMENT="prod")
class SubscriptionApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.url = reverse("subscribe_newsletter")

    @patch("api.views.subscription.create_newsletter_contact")
    def test_can_subscribe_newsletter(self, _, create_newsletter_contact):
        payload = {"email": "test@example.com"}
        self.client.post(self.url, payload, format="json")

        create_newsletter_contact.assert_called_once_with("test@example.com")

    @patch("api.views.subscription.create_newsletter_contact")
    def test_can_subscribe_newsletter_with_email_whitespace(self, _, create_newsletter_contact):
        payload = {"email": "  test@example.com      "}
        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        create_newsletter_contact.assert_called_once_with("test@example.com")  # stripped

    @patch("api.views.subscription.create_newsletter_contact")
    def test_subscribe_newsletter_brevo_error(self, _, create_newsletter_contact):
        for body in ['{"code": "unauthorized", "message": "Key not found"}', "Bad Gateway", None]:
            with self.subTest(body=body):
                error = sib_api_v3_sdk.rest.ApiException(status=400, reason="Bad Request")
                error.body = body
                create_newsletter_contact.side_effect = error
                response = self.client.post(self.url, {"email": "test@example.com"}, format="json")

                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @patch("api.views.subscription.create_newsletter_contact")
    def test_subscribe_newsletter_outside_prod_does_nothing(self, _, create_newsletter_contact):
        for environment in ["dev", "staging", "demo", None]:
            with self.subTest(environment=environment), override_settings(ENVIRONMENT=environment):
                response = self.client.post(self.url, {"email": "test@example.com"}, format="json")

                self.assertEqual(response.status_code, status.HTTP_200_OK)
                create_newsletter_contact.assert_not_called()

    @patch("api.views.subscription.create_newsletter_contact")
    def test_subscribe_newsletter_outside_prod_still_validates_email(self, _, create_newsletter_contact):
        with override_settings(ENVIRONMENT="staging"):
            response = self.client.post(self.url, {"email": "pas-un-email"}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        create_newsletter_contact.assert_not_called()
