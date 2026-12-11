from django.core.exceptions import ValidationError
from django_zxcvbn_password_validator import ZxcvbnPasswordValidator


class FriendlyPasswordValidator(ZxcvbnPasswordValidator):

    def validate(self, password, user=None):
        results = self._run_zxcvbn(password, user)
        password_strength = results["score"]
        if password_strength < self.password_minimal_strength:
            raise ValidationError(["Ce mot de passe est trop simple, veuillez choisir un mot de passe plus complexe."])

