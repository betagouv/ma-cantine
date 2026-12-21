from collections import OrderedDict

from django.utils.translation import gettext_lazy as _
from oauth2_provider.oauth2_validators import OAuth2Validator


class MaCantineOAuth2Validator(OAuth2Validator):
    """
    Check user.is_active before validating the token.
    Errors inspired from OAuth2Validator.validate_bearer_token
    https://github.com/django-oauth/django-oauth-toolkit/blob/3.4.1/oauth2_provider/oauth2_validators.py#L669-L676
    """

    @staticmethod
    def _has_inactive_user(request):
        user = getattr(request, "user", None)
        return user is not None and not user.is_active

    def validate_bearer_token(self, token, scopes, request):
        if not super().validate_bearer_token(token, scopes, request):
            return False

        if self._has_inactive_user(request):
            request.oauth2_error = OrderedDict(
                [
                    ("error", "invalid_token"),
                    ("error_description", _("The access token is invalid.")),
                ]
            )
            return False
        return True

    def validate_refresh_token(self, refresh_token, client, request, *args, **kwargs):
        if not super().validate_refresh_token(refresh_token, client, request, *args, **kwargs):
            return False
        return not self._has_inactive_user(request)
