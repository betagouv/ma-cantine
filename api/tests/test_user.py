import json

from django.urls import reverse
from magicauth.models import MagicToken
from rest_framework import status
from rest_framework.test import APITestCase

from api.tests.utils import authenticate, get_oauth2_token


class LoggedUserApiTest(APITestCase):
    def test_unauthenticated_logged_user_call(self):
        """
        When calling this API unathenticated we expect a 204
        """
        response = self.client.get(reverse("logged_user"))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_wrong_scope_user_info_call(self):
        _, token = get_oauth2_token("canteen:read")
        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(reverse("user_info"))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_correct_scope_logged_user_call(self):
        _, token = get_oauth2_token("user:read")
        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(reverse("user_info"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    @authenticate
    def test_authenticated_logged_user_call(self):
        """
        When calling this API athenticated we expect to get a
        JSON representation of the authenticated user
        """
        response = self.client.get(reverse("logged_user"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = json.loads(response.content.decode())
        self.assertEqual(body.get("email"), authenticate.user.email)
        self.assertEqual(body.get("firstName"), authenticate.user.first_name)
        self.assertEqual(body.get("lastName"), authenticate.user.last_name)
        self.assertIn("id", body)

    @authenticate
    def test_authenticated_user_info_call(self):
        response = self.client.get(reverse("user_info"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = json.loads(response.content.decode())
        self.assertEqual(body.get("firstName"), authenticate.user.first_name)
        self.assertEqual(body.get("lastName"), authenticate.user.last_name)
        self.assertIsNone(body.get("username"))

    @authenticate
    def test_user_job_update(self):
        """
        User can update their job details if logged in
        """
        user = authenticate.user
        self.assertNotEqual(user.job, "OTHER")
        self.assertNotEqual(user.other_job_description, "Magician")
        payload = {
            "job": "OTHER",
            "otherJobDescription": "Magician",
        }
        response = self.client.patch(reverse("update_user", kwargs={"pk": user.id}), payload)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["job"], "OTHER")
        self.assertEqual(body["otherJobDescription"], "Magician")

    @authenticate
    def test_user_source_update(self):
        """
        User can update how they heard of us if logged in
        """
        user = authenticate.user
        self.assertNotEqual(user.source, "OTHER")
        self.assertNotEqual(user.other_source_description, "Narnia")
        payload = {
            "source": "OTHER",
            "otherSourceDescription": "Narnia",
        }
        response = self.client.patch(reverse("update_user", kwargs={"pk": user.id}), payload)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["source"], "OTHER")
        self.assertEqual(body["otherSourceDescription"], "Narnia")

    @authenticate
    def test_user_email_update_invalidates_magic_tokens(self):
        """
        A magic link sent to the previous email can no longer log in (nor confirm the new email)
        """
        user = authenticate.user
        user.email_confirmed = True
        user.save()
        token = MagicToken.objects.create(user=user)

        response = self.client.patch(reverse("update_user", kwargs={"pk": user.id}), {"email": "new@example.com"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        user.refresh_from_db()
        self.assertEqual(user.email, "new@example.com")
        self.assertFalse(user.email_confirmed)
        self.assertFalse(MagicToken.objects.filter(user=user).exists())

        self.client.logout()
        self.client.get(reverse("magicauth-validate-token", kwargs={"key": token.key}))
        self.assertNotIn("_auth_user_id", self.client.session)
        user.refresh_from_db()
        self.assertFalse(user.email_confirmed)

    @authenticate
    def test_user_update_without_email_change_keeps_magic_tokens(self):
        user = authenticate.user
        MagicToken.objects.create(user=user)

        response = self.client.patch(reverse("update_user", kwargs={"pk": user.id}), {"job": "OTHER"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(MagicToken.objects.filter(user=user).exists())

    def test_cannot_update_user_with_wrong_oauth2_token(self):
        user, token = get_oauth2_token("user:read")
        self.client.credentials(Authorization=f"Bearer {token.token}")
        payload = {
            "source": "OTHER",
            "otherSourceDescription": "Narnia",
        }
        response = self.client.patch(reverse("update_user", kwargs={"pk": user.id}), payload)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
