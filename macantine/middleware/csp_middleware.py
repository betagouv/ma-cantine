from csp.middleware import CSPMiddleware as OriginalCSPMiddleware
from csp.constants import UNSAFE_INLINE, SELF


class CSPMiddleware(OriginalCSPMiddleware):
    def get_policy_parts(self, request, response, report_only=False):
        parts = super().get_policy_parts(request, response, report_only)

        if request.path_info.startswith(("/admin/", "/cms/")):
            update = dict(parts.update or {})
            current = update.get("script-src", [])
            if isinstance(current, str):
                current = [current]
            update["script-src"] = [*current, SELF, UNSAFE_INLINE]
            parts.update = update

        return parts