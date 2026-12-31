from django.contrib import admin
from magicauth import admin as magicauth_admin  # noqa: F401 (registers MagicToken, to unregister it below)
from magicauth.models import MagicToken

# django-magicauth registers MagicToken in the admin: a staff user could then create a token for any user
# (superusers included) and log in as them via /code/<token>/, without password nor 2FA
admin.site.unregister(MagicToken)
