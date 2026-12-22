import logging

from django.utils import timezone

from data.models import User

logger = logging.getLogger(__name__)


class LastSeenMiddleware:
    """
    Update User.last_seen at most once a day (on the first request of the day),
    for the web app (session) and the API (OAuth2 token)

    On that same request, renew the session (sliding expiry: an active user stays logged in),
    instead of SESSION_SAVE_EVERY_REQUEST which would write the session in DB on every request

    DRF propagates request.user to the Django request once the view has authenticated it (OAuth2):
    so it can only be read after the response
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        self._update_last_seen(request)
        return response

    def _update_last_seen(self, request):
        try:
            user = getattr(request, "user", None)
            if not user or not user.is_authenticated:
                return
            now = timezone.now()
            if user.last_seen and timezone.localdate(user.last_seen) == timezone.localdate(now):
                return
            # update() rather than save(): a single column, without the User post_save signals
            User.objects.filter(pk=user.pk).update(last_seen=now)
            user.last_seen = now
            # sliding expiry: the SessionMiddleware (after this one) saves the session & renews the cookie
            if hasattr(request, "session") and not request.session.is_empty():
                request.session.modified = True
        except Exception:
            logger.exception(f"LastSeen: could not update User.last_seen ({request.method} {request.path})")
