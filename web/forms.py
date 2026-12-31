from django import forms
from django.contrib.auth import get_user_model
from django.conf import settings
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm, UserCreationForm
from django.utils.safestring import mark_safe
from disposable_email import is_disposable

from common.utils import mail as utils_mail


class RegisterUserForm(UserCreationForm):
    cgu_approved = forms.BooleanField(
        label=mark_safe('J\'atteste avoir lu et accepté les <a href="/v2/cgu" target="_blank">CGU</a>')
    )
    is_dev = forms.BooleanField(required=False)
    email = forms.EmailField()
    creation_mtm_source = forms.CharField(widget=forms.HiddenInput(), required=False)
    creation_mtm_campaign = forms.CharField(widget=forms.HiddenInput(), required=False)
    creation_mtm_medium = forms.CharField(widget=forms.HiddenInput(), required=False)

    uses_columns = True

    class Meta:
        model = get_user_model()
        fields = (
            "first_name",
            "last_name",
            "is_dev",
            "email",
            "phone_number",
            "password1",
            "password2",
            "cgu_approved",
            "creation_mtm_source",
            "creation_mtm_campaign",
            "creation_mtm_medium",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_suffix = ""
        self.fields["first_name"].widget.attrs.update({"placeholder": "Agnès", "autocomplete": "given-name"})
        self.fields["last_name"].widget.attrs.update({"placeholder": "Dufresne", "autocomplete": "family-name"})
        self.fields["email"].label = "Adresse électronique"
        self.fields["email"].help_text = "Format attendu : nom@domaine.fr"
        self.fields["email"].widget.attrs.update({"placeholder": "agnes.d@example.com", "autocomplete": "email"})
        self.fields["phone_number"].widget.attrs.update({"autocomplete": "tel"})
        self.fields["phone_number"].help_text = "Format attendu : 01 22 33 44 55"
        self.fields["password1"].widget.attrs.update({"placeholder": "Entrez votre mot de passe"})
        self.fields["password2"].widget.attrs.update({"placeholder": "Confirmez votre mot de passe"})

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if is_disposable(email):
            raise forms.ValidationError("Ce nom de domaine email n'est pas autorisé.")
        return email

    def left_column_fields(self):
        field_names = [
            "first_name",
            "last_name",
            "email",
            "phone_number",
        ]
        return [field for field in self if not field.is_hidden and field.name in field_names]

    def right_column_fields(self):
        field_names = [
            "password1",
            "password2",
        ]
        return [field for field in self if not field.is_hidden and field.name in field_names]

    def clean_cgu_approved(self):
        return _clean_cgu_approved(self)

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get("phone_number")
        if not phone_number:
            return phone_number
        number = phone_number.replace(" ", "").replace("-", "")
        if len(number) != 10 or not number.isdigit():
            raise forms.ValidationError("Dix chiffres numériques attendus")
        return phone_number

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = get_user_model().objects.normalize_email(self.cleaned_data.get("email"))

        if commit:
            user.save()

        return user


def _clean_cgu_approved(form):
    if not form.cleaned_data.get("cgu_approved"):
        raise forms.ValidationError("Vous devez accepter les conditions d'utilisation")
    return form.cleaned_data["cgu_approved"]


class LoginUserForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # the login identifier is always an email now, so hint browsers/password managers accordingly
        self.fields["username"].widget.attrs.update({"autocomplete": "email"})
        self.error_messages["invalid_login"] = (
            "Saisissez une adresse électronique et un mot de passe valides. Remarquez que chacun de ces champs est sensible à la casse (différenciation des majuscules/minuscules)."
        )

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if user.must_confirm_email:
            raise forms.ValidationError(
                "Votre adresse email n'a pas encore été confirmée. "
                "Vérifiez votre boîte mail pour trouver le lien de confirmation.",
                code="email_not_confirmed",
            )


class PasswordResetUserForm(PasswordResetForm):
    def send_mail(self, subject_template_name, email_template_name, context, from_email, to_email, **kwargs):
        """
        Send the password reset email like our other emails (same layout, same helper),
        instead of Django's default plain text email
        """
        utils_mail.send_mail(
            subject="Réinitialisation de votre mot de passe - ma cantine",
            template="auth/password_reset_email",
            context={
                "token": context["token"],
                "uid": context["uid"],
                "protocol": settings.PROTOCOL,
                "domain": settings.HOSTNAME,
                "link_timeout_minutes": settings.PASSWORD_RESET_LINK_TIMEOUT_SECONDS // 60,
            },
            to=[to_email],
        )
