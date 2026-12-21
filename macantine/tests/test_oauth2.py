from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from data.factories import (
    AccessTokenFactory,
    ApplicationFactory,
    CanteenFactory,
    RefreshTokenFactory,
    UserFactory,
)


class MaCantineOAuth2ValidatorBearerTokenTest(APITestCase):
    """
    Un compte désactivé ne doit plus pouvoir utiliser ses tokens
    """

    def get_canteens(self, access_token):
        self.client.credentials(Authorization=f"Bearer {access_token.token}")
        return self.client.get(reverse("user_canteens"))

    def test_bearer_token_user_deactivated_after_token_creation(self):
        user = UserFactory()
        CanteenFactory(managers=[user])
        access_token = AccessTokenFactory(user=user, application__user=user, scope="canteen:read")
        self.assertEqual(self.get_canteens(access_token).status_code, status.HTTP_200_OK)

        user.is_active = False
        user.save()

        self.assertEqual(self.get_canteens(access_token).status_code, status.HTTP_403_FORBIDDEN)


class MaCantineOAuth2ValidatorRefreshTokenTest(APITestCase):
    """
    Un compte désactivé ne doit plus pouvoir rafraîchir ses tokens
    """

    CLIENT_SECRET = "client-secret"

    def setUp(self):
        self.user = UserFactory()
        self.application = ApplicationFactory(user=self.user, client_secret=self.CLIENT_SECRET)
        access_token = AccessTokenFactory(user=self.user, application=self.application, scope="canteen:read")
        self.refresh_token = RefreshTokenFactory(
            user=self.user, application=self.application, access_token=access_token
        )

    def refresh(self):
        return self.client.post(
            reverse("oauth2_provider:token"),
            {
                "grant_type": "refresh_token",
                "refresh_token": self.refresh_token.token,
                "client_id": self.application.client_id,
                "client_secret": self.CLIENT_SECRET,
            },
        )

    def test_refresh_token_user_active(self):
        response = self.refresh()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access_token", response.json())

    def test_refresh_token_user_deactivated(self):
        self.user.is_active = False
        self.user.save()

        response = self.refresh()

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.json()["error"], "invalid_grant")
