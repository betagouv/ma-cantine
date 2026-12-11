import logging

from authlib.integrations.django_client import OAuth
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model, login, tokens
from django.contrib.auth import views as auth_views
from django.contrib.sitemaps.views import sitemap
from django.core.exceptions import ObjectDoesNotExist
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils.cache import patch_response_headers
from django.utils.encoding import force_bytes
from django.utils.http import url_has_allowed_host_and_scheme, urlsafe_base64_decode, urlsafe_base64_encode
from django.views.decorators.clickjacking import xframe_options_exempt
from django.views.generic import FormView, TemplateView, View

from common.cache.utils import CACHE_TIMEOUT_1_day, get_or_set_cache
from common.utils import send_mail
from magicauth.views import LoginView as MagicauthLoginView
from web.forms import LoginUserForm, RegisterUserForm
from web.sitemaps import BlogPostSitemap, CanteenSitemap, PartnerSitemap, WebSitemap

logger = logging.getLogger(__name__)

if settings.USES_MONCOMPTEPRO:
    oauth = OAuth()
    oauth.register(
        name="moncomptepro",
        server_metadata_url=settings.MONCOMPTEPRO_CONFIG,
        client_kwargs={"scope": "openid email profile organizations"},
    )


class WidgetView(TemplateView):
    template_name = "vue-app.html"

    @xframe_options_exempt
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_widget"] = True
        return context


class VueAppDisplayView(TemplateView):
    """
    This template contains the VueJS app in /frontend
    """

    template_name = "vue-app.html"


sitemaps = {
    "canteens": CanteenSitemap,
    "blog": BlogPostSitemap,
    "partners": PartnerSitemap,
    "other": WebSitemap,
}

SITEMAP_CACHE_KEY = "sitemap_xml"


class SitemapView(View):
    def get(self, request, *args, **kwargs):
        def compute_sitemap_content():
            response = sitemap(request, sitemaps)
            response.render()
            return response.content

        content = get_or_set_cache(SITEMAP_CACHE_KEY, compute_sitemap_content, CACHE_TIMEOUT_1_day)
        response = HttpResponse(content, content_type="application/xml")
        patch_response_headers(response, cache_timeout=CACHE_TIMEOUT_1_day)
        return response


class RobotsTxtView(TemplateView):
    content_type = "text/plain"

    def get_template_names(self):
        return ["robots.txt" if settings.ENVIRONMENT == "prod" else "robots-noindex.txt"]


class Vue3AppDisplayView(TemplateView):
    """
    This template contains the VueJS app in /frontend
    """

    template_name = "vue3-app.html"


class LoginUserView(auth_views.LoginView):
    form_class = LoginUserForm


class RegisterUserView(FormView):
    """
    View containing the user-only form to create an account
    """

    form_class = RegisterUserForm
    template_name = "auth/register.html"

    def get_initial(self):
        initial = super().get_initial()
        initial["email"] = self.request.GET.get("email") if self.request.GET else None
        return initial

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return HttpResponseRedirect("/")
        return super().get(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user, backend=settings.DEFAULT_AUTH_BACKEND)
        email = form.cleaned_data["email"]
        try:
            _send_activation_email(email)
        except Exception:
            self.success_url = reverse_lazy("registration_email_sent_error", kwargs={"email": email})
            return super().form_valid(form)
        else:
            next_url = self.request.GET.get("next")
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts=None):
                self.success_url = next_url
            elif self.request.user.is_dev:
                self.success_url = "/v2/developpement-et-apis"
            else:
                has_canteens = not self.request.user.is_anonymous and self.request.user.canteens.count() > 0
                self.success_url = reverse_lazy("app") if has_canteens else "/v2/tableau-de-bord"
            return super().form_valid(form)


class ActivationTokenView(View):
    """
    View allowing to resend an activation email
    """

    def get(self, request, *args, **kwargs):
        return render(request, "auth/register_resend_email.html")

    def post(self, request, *args, **kwargs):
        email = request.POST.get("email")
        try:
            _send_activation_email(email)
        except Exception:
            return redirect(reverse_lazy("registration_email_sent_error", kwargs={"email": email}))
        # same redirect whether or not this email is actually registered/unconfirmed: avoid leaking that
        return redirect(reverse_lazy("registration_email_sent", kwargs={"email": email}))


class RegisterDoneView(TemplateView):
    """
    This view is used after the registration form
    to indicate a confirmation email has been sent
    """

    template_name = "auth/register_done.html"


class RegisterSendMailFailedView(TemplateView):
    """
    This view is used when an error occurred when sending mail
    """

    template_name = "auth/register_send_mail_failed.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        has_canteens = not self.request.user.is_anonymous and self.request.user.canteens.count() > 0
        context["redirection_url"] = reverse_lazy("app") if has_canteens else "/nouvelle-cantine"
        return context


class RegisterInvalidTokenView(TemplateView):
    """
    This view is used after the user clicks in a token
    contained in the registration confirmation email
    but the token is wrong
    """

    template_name = "auth/register_token_invalid.html"


class AccountActivationView(View):
    """
    This view will activate the account of a newly
    registered user
    """

    def get(self, request, *args, **kwargs):
        uidb64 = kwargs.get("uidb64", "")
        token = kwargs.get("token", "")
        try:
            uid = urlsafe_base64_decode(uidb64).decode()
            user = get_user_model().objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, ObjectDoesNotExist):
            user = None
        if user and user.email_confirmed:
            messages.info(
                request,
                "Votre adresse email a bien été validée, vous pouvez vous identifier.",
            )
            return redirect(reverse_lazy("login"))
        if user is not None and tokens.default_token_generator.check_token(user, token):
            user.email_confirmed = True
            user.save()
            login(request, user, backend=settings.DEFAULT_AUTH_BACKEND)
            return redirect(reverse_lazy("app"))
        else:
            return redirect(reverse_lazy("invalid_token"))


def _send_activation_email(email):
    # NOTE: must never log the requester in here — this is reachable unauthenticated
    # (ActivationTokenView.post) with an attacker-supplied email and no credential check.
    if not email:
        return
    try:
        user = get_user_model().objects.get(email=email, email_confirmed=False)
    except get_user_model().DoesNotExist:
        # Don't reveal whether this email is registered or already confirmed: the caller
        # must treat this exactly like a successful send (same redirect either way).
        return
    try:
        token = tokens.default_token_generator.make_token(user)
        context = {
            "token": token,
            "uid": urlsafe_base64_encode(force_bytes(user.pk)),
            "protocol": settings.PROTOCOL,
            "domain": settings.HOSTNAME,
        }
        send_mail(
            subject="Confirmation de votre adresse email - ma cantine",
            template="auth/account_activate_email",
            context=context,
            to=[user.email],
        )
    except Exception:
        raise Exception("Error occurred : the mail could not be sent.")


class OIDCLoginView(View):
    def get(self, request, *args, **kwargs):
        redirect_uri = request.build_absolute_uri(reverse_lazy("oidc-authorize"))
        return oauth.moncomptepro.authorize_redirect(request, redirect_uri)


class OIDCAuthorizeView(View):
    def get(self, request, *args, **kwargs):
        try:
            token = oauth.moncomptepro.authorize_access_token(request)
            mcp_data = oauth.moncomptepro.userinfo(token=token)
            user = OIDCAuthorizeView.get_or_create_user(mcp_data)
            login(request, user, backend=settings.DEFAULT_AUTH_BACKEND)
            return redirect(reverse_lazy("app"))
        except Exception as e:
            logger.exception("Error authenticating with MonComptePro")
            logger.exception(e)
            return redirect("app")

    @staticmethod
    def get_or_create_user(mcp_data):
        mcp_id = mcp_data.get("sub")
        mcp_email = mcp_data.get("email")

        # Attempt with mcp_id
        try:
            user = get_user_model().objects.get(mcp_id=mcp_id)
            user.mcp_organizations = mcp_data.get("organizations")
            user.save()
            logger.info(f"MonComptePro user {mcp_id} (ID Ma Cantine: {user.id}) was found.")
            return user
        except get_user_model().DoesNotExist:
            pass

        # Attempt with email
        try:
            user = get_user_model().objects.get(email=mcp_email)
            user.mcp_id = mcp_data.get("sub")
            user.mcp_organizations = mcp_data.get("organizations")
            user.save()
            logger.info(f"MonComptePro user {mcp_id} was already registered in MaCantine with email {mcp_email}.")
            return user
        except get_user_model().DoesNotExist:
            pass

        # Create user
        logger.info(f"Creating new user from MonComptePro user {mcp_id} with email {mcp_email}.")
        user = get_user_model().objects.create(
            first_name=mcp_data.get("given_name"),
            last_name=mcp_data.get("family_name"),
            email=mcp_email,
            mcp_id=mcp_id,
            phone_number=mcp_data.get("phone_number"),
            mcp_organizations=mcp_data.get("organizations"),
            created_with_mcp=True,
        )
        return user


class MagicauthLoginNoOracleView(MagicauthLoginView):
    def form_valid(self, form, *args, **kwargs):
        try:
            return super().form_valid(form, *args, **kwargs)
        except get_user_model().DoesNotExist:
            return redirect(self.get_success_url())
