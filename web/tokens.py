from django.conf import settings
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.http import base36_to_int


class PasswordResetLinkTokenGenerator(PasswordResetTokenGenerator):
    """
    Token generator dedicated to the password reset links
    - shorter lifetime: PASSWORD_RESET_LINK_TIMEOUT_SECONDS
      (Django's PASSWORD_RESET_TIMEOUT is hard-coded in the default generator, also used by the email confirmation links)
    - own key_salt: a token from an email confirmation link is not accepted here (and vice versa)
    """

    key_salt = "web.tokens.PasswordResetLinkTokenGenerator"

    def check_token(self, user, token):
        if not super().check_token(user, token):
            return False
        timestamp = base36_to_int(token.split("-")[0])
        return (self._num_seconds(self._now()) - timestamp) <= settings.PASSWORD_RESET_LINK_TIMEOUT_SECONDS


password_reset_link_token_generator = PasswordResetLinkTokenGenerator()
