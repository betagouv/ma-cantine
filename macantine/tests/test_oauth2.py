from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from data.factories import AccessTokenFactory, CanteenFactory, UserFactory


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
