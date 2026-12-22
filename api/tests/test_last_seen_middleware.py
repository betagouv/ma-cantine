from datetime import timedelta

from django.contrib.sessions.models import Session
from django.urls import reverse
from django.utils import timezone
from freezegun import freeze_time
from rest_framework import status
from rest_framework.test import APITestCase

from api.tests.utils import get_oauth2_token
from data.factories import UserFactory


class LastSeenMiddlewareTest(APITestCase):
    def test_anonymous_request(self):
        response = self.client.get(reverse("logged_user"))

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Session.objects.exists())

    @freeze_time("2026-12-22 10:00")
    def test_first_request_of_the_day_updates_last_seen_and_renews_session(self):
        user = UserFactory(last_seen=timezone.now() - timedelta(days=3))
        self.client.force_login(user)
        Session.objects.update(expire_date=timezone.now() + timedelta(days=1))

        response = self.client.get(reverse("logged_user"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        user.refresh_from_db()
        self.assertEqual(user.last_seen, timezone.now())
        self.assertEqual(Session.objects.get().expire_date, timezone.now() + timedelta(days=14))

    def test_first_request_without_last_seen(self):
        user = UserFactory(last_seen=None)
        self.client.force_login(user)

        self.client.get(reverse("logged_user"))

        user.refresh_from_db()
        self.assertIsNotNone(user.last_seen)

    @freeze_time("2026-12-22 18:00")
    def test_next_requests_of_the_day_do_not_update_last_seen_nor_session(self):
        last_seen = timezone.now() - timedelta(hours=2)
        user = UserFactory(last_seen=last_seen)
        self.client.force_login(user)
        expire_date = timezone.now() + timedelta(days=1)
        Session.objects.update(expire_date=expire_date)

        self.client.get(reverse("logged_user"))

        user.refresh_from_db()
        self.assertEqual(user.last_seen, last_seen)
        self.assertEqual(Session.objects.get().expire_date, expire_date)

    @freeze_time("2026-12-22 10:00")
    def test_oauth2_request_updates_last_seen(self):
        user, token = get_oauth2_token("canteen:read")
        self.client.credentials(Authorization=f"Bearer {token.token}")

        response = self.client.get(reverse("user_canteens"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        user.refresh_from_db()
        self.assertEqual(user.last_seen, timezone.now())
        self.assertFalse(Session.objects.exists())
