import logging
from contextvars import ContextVar

from django.conf import settings
from django.db import models
from django.dispatch import receiver
from simple_history.models import HistoricalRecords
from simple_history.signals import pre_create_historical_record

from data.models.creation_source import CreationSource

logger = logging.getLogger(__name__)

# set by MaCantineBaseCommand during the execution of a management command
in_management_command = ContextVar("in_management_command", default=False)


class AuthenticationMethodHistoricalRecords(models.Model):
    """
    Abstract model for history models tracking the authentication method
    Additional fields to track the source of the change and the OAuth2 application if applicable.

    Existing history fields: history_id, history_date, history_change_reason, history_type, history_user
    """

    history_source = models.CharField(
        max_length=255,
        choices=CreationSource.choices,
        verbose_name="source de modification",
        null=True,
        blank=True,
    )

    history_source_api_oauth2_application = models.ForeignKey(
        settings.OAUTH2_PROVIDER_APPLICATION_MODEL,
        verbose_name="Application OAuth2 (API) qui a fait la modification",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
    )

    class Meta:
        abstract = True


def get_history_source():
    """
    Source of the current change, from the context
    - in a request: ADMIN, IMPORT, API (with the OAuth2 application) or APP
    - outside a request, in a management command (see MaCantineBaseCommand): COMMAND
    - otherwise (e.g. Celery task): None
    Output: (history_source, history_source_api_oauth2_application)
    Used by the pre_create_historical_record signal (save), and by the bulk_*_with_history calls (no signal)
    """
    if not hasattr(HistoricalRecords, "context") or not hasattr(HistoricalRecords.context, "request"):
        if in_management_command.get():
            return CreationSource.COMMAND, None
        return None, None

    request = HistoricalRecords.context.request
    metadata = request.META

    path_info = metadata["PATH_INFO"]
    path_parts = path_info.split("/")
    path_root = path_parts[1] if len(path_parts) > 1 else path_parts[0]
    if path_root == "admin":
        return CreationSource.ADMIN, None
    elif "import" in path_info:
        return CreationSource.IMPORT, None

    if request.auth and hasattr(request.auth, "application"):
        # we already have request.auth, no need to call get_oauth_application(request) again
        return CreationSource.API, request.auth.application
    return CreationSource.APP, None


def get_history_source_custom_historical_attrs():
    """
    For the bulk_*_with_history calls (custom_historical_attrs): they don't send the pre_create_historical_record signal
    """
    history_source, history_source_api_oauth2_application = get_history_source()
    return {
        "history_source": history_source,
        "history_source_api_oauth2_application": history_source_api_oauth2_application,
    }


def historical_record_add_source(history_instance):
    if not hasattr(history_instance, "history_source"):
        return

    history_source, history_source_api_oauth2_application = get_history_source()
    if history_source:
        history_instance.history_source = history_source
    if history_source_api_oauth2_application:
        history_instance.history_source_api_oauth2_application = history_source_api_oauth2_application


@receiver(pre_create_historical_record)
def pre_historical_record_save(sender, **kwargs):
    try:
        history_instance = kwargs["history_instance"]
        historical_record_add_source(history_instance)
    except Exception as e:
        logger.error("Error when attempting to set authentication method on a history object", e)
