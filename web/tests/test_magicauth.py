import re
from datetime import timedelta

from django.contrib import admin
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from magicauth.models import MagicToken

from data.factories import UserFactory


class MagicauthLoginViewTest(TestCase):
    def test_get_login_page(self):
        response = self.client.get(reverse("magicauth-login"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "magicauth/login_magicauth.html")

    def test_get_login_page_redirects_if_authenticated(self):
        user = UserFactory()
        self.client.force_login(user)
        response = self.client.get(reverse("magicauth-login"))
        self.assertRedirects(response, reverse("app"), fetch_redirect_response=False)

    def test_post_known_email_sends_link(self):
        user = UserFactory(email="jean@example.com")
        response = self.client.post(reverse("magicauth-login"), {"email": "jean@example.com"})
        self.assertRedirects(response, f"{reverse('magicauth-email-sent')}?next=%2F", fetch_redirect_response=False)
        self.assertEqual(MagicToken.objects.filter(user=user).count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["jean@example.com"])
        self.assertEqual(mail.outbox[0].subject, "Votre lien de connexion avec Ma Cantine")
        token = MagicToken.objects.get(user=user)
        self.assertIn(reverse("magicauth-wait", kwargs={"key": token.key}), mail.outbox[0].body)

    def test_post_known_email_is_case_insensitive(self):
        user = UserFactory(email="jean@example.com")
        response = self.client.post(reverse("magicauth-login"), {"email": "Jean@Example.com"})
        self.assertRedirects(response, f"{reverse('magicauth-email-sent')}?next=%2F", fetch_redirect_response=False)
        self.assertEqual(MagicToken.objects.filter(user=user).count(), 1)
        self.assertEqual(mail.outbox[0].to, ["jean@example.com"])

    def test_post_lookalike_email_sends_link_to_database_email(self):
        user = UserFactory(email="jean@lille.fr")
        # dotless "ı": matches "lille.fr" with a case-insensitive lookup, but is another domain
        self.client.post(reverse("magicauth-login"), {"email": "jean@lılle.fr"})
        self.assertEqual(MagicToken.objects.filter(user=user).count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["jean@lille.fr"])

    def test_post_unknown_email_dont_allow_oracle(self):
        response = self.client.post(reverse("magicauth-login"), {"email": "inconnu@example.com"})
        self.assertRedirects(response, f"{reverse('magicauth-email-sent')}?next=%2F", fetch_redirect_response=False)
        self.assertEqual(MagicToken.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_post_known_and_unknown_emails_get_the_same_response(self):
        UserFactory(email="jean@example.com")
        known_response = self.client.post(reverse("magicauth-login"), {"email": "jean@example.com"})
        unknown_response = self.client.post(reverse("magicauth-login"), {"email": "inconnu@example.com"})
        self.assertEqual(known_response.status_code, unknown_response.status_code)
        self.assertEqual(known_response["Location"], unknown_response["Location"])
        self.assertEqual(len(mail.outbox), 1)

    def test_post_invalid_email_shows_error(self):
        response = self.client.post(reverse("magicauth-login"), {"email": "pas-un-email"})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors["email"])
        self.assertEqual(len(mail.outbox), 0)


class MagicauthEmailSentViewTest(TestCase):
    def test_get_email_sent_page(self):
        response = self.client.get(reverse("magicauth-email-sent"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "magicauth/magicauth_email_sent.html")


class MagicauthWaitViewTest(TestCase):
    def test_get_wait_page(self):
        token = MagicToken.objects.create(user=UserFactory())
        response = self.client.get(reverse("magicauth-wait", kwargs={"key": token.key}))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            response.context["next_step_url"].startswith(
                reverse("magicauth-validate-token", kwargs={"key": token.key})
            )
        )
        # the wait page does not consume the token
        self.assertTrue(MagicToken.objects.filter(key=token.key).exists())


class MagicauthValidateTokenViewTest(TestCase):
    def test_valid_token_logs_user_in(self):
        user = UserFactory()
        token = MagicToken.objects.create(user=user)
        MagicToken.objects.create(user=user)
        response = self.client.get(f"/code/{token.key}/")
        self.assertRedirects(response, reverse("app"), fetch_redirect_response=False)
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.id)
        # all the user's tokens are deleted
        self.assertFalse(MagicToken.objects.filter(user=user).exists())

    def test_valid_token_redirects_to_next_url(self):
        token = MagicToken.objects.create(user=UserFactory())
        url = reverse("magicauth-validate-token", kwargs={"key": token.key})
        response = self.client.get(f"{url}?next=/mon-compte")
        self.assertRedirects(response, "/mon-compte", fetch_redirect_response=False)

    def test_valid_token_with_unsafe_next_url_returns_404(self):
        user = UserFactory()
        token = MagicToken.objects.create(user=user)
        url = reverse("magicauth-validate-token", kwargs={"key": token.key})
        response = self.client.get(f"{url}?next=https://evil.example.com")
        self.assertEqual(response.status_code, 404)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_unknown_token_redirects_to_login(self):
        response = self.client.get(reverse("magicauth-validate-token", kwargs={"key": "inconnu"}), follow=True)
        self.assertRedirects(response, reverse("magicauth-login"))
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertIn("Ce lien de connexion ne fonctionne plus", str(list(response.context["messages"])[0]))

    def test_expired_token_redirects_to_login_and_is_deleted(self):
        user = UserFactory()
        token = MagicToken.objects.create(user=user)
        MagicToken.objects.filter(key=token.key).update(created=timezone.now() - timedelta(minutes=6))
        response = self.client.get(reverse("magicauth-validate-token", kwargs={"key": token.key}))
        self.assertRedirects(response, reverse("magicauth-login"), fetch_redirect_response=False)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertFalse(MagicToken.objects.filter(key=token.key).exists())


class MagicauthFullFlowTest(TestCase):
    def test_login_with_link_from_email(self):
        user = UserFactory(email="jean@example.com")
        self.client.post(reverse("magicauth-login"), {"email": "jean@example.com"})
        wait_path = re.search(r"https://[^/]+(/\S+)", mail.outbox[0].body).group(1)
        response = self.client.get(wait_path)
        self.assertEqual(response.status_code, 200)
        response = self.client.get(response.context["next_step_url"])
        self.assertRedirects(response, reverse("app"), fetch_redirect_response=False)
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.id)


class MagicauthAdminTest(TestCase):
    """
    A staff user must not be able to create a token for another user (and log in as them)
    """

    def test_magic_tokens_are_not_registered_in_the_admin(self):
        self.assertFalse(admin.site.is_registered(MagicToken))

    @override_settings(DEBUG=True)  # skip the superuser 2FA check of the admin
    def test_magic_tokens_admin_pages_do_not_exist(self):
        self.client.force_login(UserFactory(is_staff=True, is_superuser=True))
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 200)
        for url in ["/admin/magicauth/", "/admin/magicauth/magictoken/", "/admin/magicauth/magictoken/add/"]:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 404)
