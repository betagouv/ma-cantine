import logging

import html2text
from django.conf import settings
from django.contrib.auth import get_user_model, tokens
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

logger = logging.getLogger(__name__)


def send_mail(**kwargs):
    html_content = None
    if kwargs.get("template"):
        template = kwargs.pop("template")
        context = kwargs.pop("context")
        _add_additional_context(context, **kwargs)
        html_content = render_to_string(f"{template}.html", context)

        text_maker = html2text.HTML2Text()
        text_maker.ignore_links = True
        text_maker.ignore_emphasis = True
        text_content = text_maker.handle(html_content)
    else:
        text_content = kwargs.pop("message")
    fail_silently = kwargs.pop("fail_silently", False)
    subject = kwargs.pop("subject")
    env = getattr(settings, "ENVIRONMENT", "")
    if env == "demo" or env == "staging":
        subject = f"({env.upper()}) {subject}"
    message = EmailMultiAlternatives(**kwargs, subject=subject, body=text_content)
    if html_content:
        message.attach_alternative(html_content, "text/html")
    message.send(fail_silently=fail_silently)


def _add_additional_context(context, **kwargs):
    reply_to = kwargs.get("reply_to") or kwargs.get("from")
    replies_to_team = True
    if reply_to and reply_to != [settings.CONTACT_EMAIL]:
        replies_to_team = False
    context["repliesToTeam"] = replies_to_team
    if "us" not in context:
        context["us"] = settings.DEFAULT_FROM_EMAIL


def send_activation_email(email):
    # NOTE: must never log the requester in here — this is reachable unauthenticated
    # (ActivationTokenView.post) with an attacker-supplied email and no credential check.
    if not email:
        return
    try:
        # emails are stored in lowercase (see User.lowercase_fields)
        user = get_user_model().objects.get(email=email.lower(), email_confirmed=False)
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
