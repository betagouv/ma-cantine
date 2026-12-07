import logging
import io

import sentry_sdk

from django.utils import timezone
from django.core.management.base import BaseCommand

from data.models import EventLog
from data.models.historyauthenticationmethod import in_management_command


DJANGO_DEFAULT_OPTIONS = {"no_color", "settings", "traceback", "verbosity", "pythonpath", "force_color", "skip_checks"}
EVENT_LOG_MESSAGE_MAX_LENGTH = 1000
EVENT_LOG_OUTPUT_MAX_LENGTH = 10000
EVENT_LOG_OUTPUT_TRUNCATION_MARKER = "\n[...]\n"
TRIGGER_CRON = "cron"
TRIGGER_MANUAL = "manual"


class MaCantineBaseCommand(BaseCommand):
    """
    Custom base command that automatically logs execution
    - creates an EventLog entry (category COMMAND)
    - sets the in_management_command flag: the history entries get the COMMAND source (see get_history_source)
        - data: args, options, trigger, seconds, message (the error, if the command failed)
          & output (captured INFO-level logs and above,
            limited to EVENT_LOG_OUTPUT_MAX_LENGTH: the start and the end are kept)

    Every command gets a --trigger option: "cron" for the scheduled runs (clevercloud/cron.json), "manual" by default
    """

    def create_parser(self, prog_name, subcommand, **kwargs):
        parser = super().create_parser(prog_name, subcommand, **kwargs)
        parser.add_argument(
            "--trigger",
            type=str,
            choices=[TRIGGER_CRON, TRIGGER_MANUAL],
            default=TRIGGER_MANUAL,
            help="How the command was started: cron (scheduled run) or manual (default).",
        )
        return parser

    def execute(self, *args, **options):
        # init
        command_name = self.__class__.__module__.split(".")[-1]
        input_data = {"args": args, "options": {k: v for k, v in options.items() if k not in DJANGO_DEFAULT_OPTIONS}}
        start_date = timezone.now()

        # logging
        log_capture = io.StringIO()
        handler = logging.StreamHandler(log_capture)
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter("%(levelname)s - %(message)s")
        handler.setFormatter(formatter)
        root_logger = logging.getLogger()
        original_level = root_logger.level
        root_logger.setLevel(logging.INFO)
        root_logger.addHandler(handler)

        in_management_command_token = in_management_command.set(True)
        try:
            result = super().execute(*args, **options)
            self._log_run(command_name, input_data, start_date, log_capture.getvalue())
            return result
        except Exception as e:
            log_contents = log_capture.getvalue() + f"\nERROR: {str(e)}"
            self._log_run(command_name, input_data, start_date, log_contents, error=e)
            self._send_to_sentry(command_name, e)
            raise e
        finally:
            in_management_command.reset(in_management_command_token)
            root_logger.removeHandler(handler)
            root_logger.setLevel(original_level)
            log_capture.close()

    @staticmethod
    def _send_to_sentry(command_name, error):
        """
        Management commands are not covered by the Sentry Django integration
        The process may exit right after (e.g. crons, see clevercloud/cron.sh): make sure the event is sent
        """
        with sentry_sdk.new_scope() as scope:
            scope.set_tag("command", command_name)
            sentry_sdk.capture_exception(error)
        sentry_sdk.flush()

    @staticmethod
    def _log_run(command_name, input_data, start_date, log_contents, error=None):
        end_date = timezone.now()
        # never raises (logging must not break the command)
        EventLog.log(
            category=EventLog.Category.COMMAND,
            name=command_name,
            status=EventLog.Status.FAILURE if error else EventLog.Status.SUCCESS,
            data={
                **input_data,
                "trigger": input_data["options"].get("trigger"),
                "seconds": round((end_date - start_date).total_seconds(), 2),
                "message": str(error)[:EVENT_LOG_MESSAGE_MAX_LENGTH] if error else None,
                "output": _truncate_output(log_contents),
            },
        )


def _truncate_output(output):
    """Keep the start (how the command began) and the end (summary, error) of a long output"""
    if len(output) <= EVENT_LOG_OUTPUT_MAX_LENGTH:
        return output
    half = EVENT_LOG_OUTPUT_MAX_LENGTH // 2
    return output[:half] + EVENT_LOG_OUTPUT_TRUNCATION_MARKER + output[-half:]
