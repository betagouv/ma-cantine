import logging

import clamd
from django.conf import settings

logger = logging.getLogger(__name__)


class AntivirusUnavailable(Exception):
    pass


class FileInfected(Exception):
    pass


def scan(file):
    if not settings.CLAMAV_ENABLED:
        return

    daemon = clamd.ClamdUnixSocket(path=settings.CLAMAV_SOCKET, timeout=settings.CLAMAV_TIMEOUT)
    try:
        file.seek(0)
        status, signature = daemon.instream(file)["stream"]
    except (clamd.ClamdError, OSError) as e:
        raise AntivirusUnavailable(f"clamd sur {settings.CLAMAV_SOCKET} : {e}") from e
    finally:
        file.seek(0)

    if status == "FOUND":
        raise FileInfected(signature)
    if status != "OK":
        raise AntivirusUnavailable(f"réponse inattendue de clamd : {status} {signature}")
