from unittest import mock

from django.test import TestCase
from django.core.management import CommandError, call_command

from common.utils import commands as commands_utils
from common.utils import utils as utils_utils
from data.factories import CanteenFactory
from data.models import EventLog
from data.models.creation_source import CreationSource
from data.models.historyauthenticationmethod import (
    get_history_source_custom_historical_attrs,
    in_management_command,
)


class UtilsTest(TestCase):
    def test_normalize_string(self):
        for TUPLE in [
            (" 123 456 789 01234 ", "12345678901234"),
            ("215 903 501 00017", "21590350100017"),
            ("  215 90350100017  ", "21590350100017"),
            ("21590350100017", "21590350100017"),
            ("   ", ""),
            ("", ""),
            (None, None),
        ]:
            with self.subTest(text=TUPLE):
                self.assertEqual(utils_utils.normalize_string(TUPLE[0]), TUPLE[1])

    def test_normalize_geo_label(self):
        for TUPLE in [
            (
                "PAT de la Communauté d\u2019Agglomération de l\u2019Ouest",
                "PAT de la Communauté d'Agglomération de l'Ouest",
            ),
            ("PAT \u201cMange local\u201d \u2018ici\u2019", "PAT \"Mange local\" 'ici'"),
            ("PAT de la Métropole de Brest ", "PAT de la Métropole de Brest"),
            ("PAT Cœur de Savoie", "PAT Cœur de Savoie"),
            ("PAT de l'Ise\u0300re", "PAT de l'Isère"),  # NFC
            ("", ""),
            (None, None),
        ]:
            with self.subTest(text=TUPLE):
                self.assertEqual(utils_utils.normalize_geo_label(TUPLE[0]), TUPLE[1])

    def test_sanitize_html_removes_xss(self):
        for TUPLE in [
            ("<p>Bonjour <script>alert(1)</script>!</p>", "<p>Bonjour !</p>"),
            ("<img src=x onerror=alert(1)>", '<img src="x">'),
            ('<a href="javascript:alert(1)">lien</a>', '<a rel="noopener noreferrer">lien</a>'),
            ('<a href="data:text/html;base64,PHNjcmlwdD4=">lien</a>', '<a rel="noopener noreferrer">lien</a>'),
            ('<form action="https://example.com"><input name="password"></form>ok', "ok"),
            ('<iframe src="https://example.com"></iframe>ok', "ok"),
            (None, None),
            ("", ""),
        ]:
            with self.subTest(html=TUPLE[0]):
                self.assertEqual(utils_utils.sanitize_html(TUPLE[0]), TUPLE[1])

    def test_sanitize_html_keeps_rich_text_content(self):
        for html in [
            # image2 plugin, with a base64 image pasted in the editor
            '<figure class="image" style="float:left">'
            '<img alt="a" height="10" src="data:image/png;base64,iVBO" width="20"><figcaption>Légende</figcaption>'
            "</figure>",
            '<h2>Titre</h2><ol start="3"><li><strong>gras</strong> <em>italique</em></li></ol>'
            '<p style="margin-left:40px">indenté</p>',
            '<p><a href="#_ftn1" name="_ftnref1" rel="noopener noreferrer">[1]</a></p>',  # footnote anchors
            "<table><tbody><tr><td>cellule</td></tr></tbody></table><blockquote>citation</blockquote>",
            '<p class="encadre" style="background-color:#eee; font-size:18px">style et classes libres</p>',
        ]:
            with self.subTest(html=html):
                self.assertEqual(utils_utils.sanitize_html(html), html)


class CommandsTest(TestCase):
    def test_ma_cantine_base_command_creates_event_log(self):
        call_command("canteen_delete", "--canteen-siret-list", "92341284500011,23456789012345")

        event_log = EventLog.objects.get()
        self.assertEqual(event_log.category, EventLog.Category.COMMAND)
        self.assertEqual(event_log.name, "canteen_delete")
        self.assertEqual(event_log.status, EventLog.Status.SUCCESS)
        self.assertIsNone(event_log.user)
        self.assertEqual(set(event_log.data.keys()), {"args", "options", "trigger", "seconds", "message", "output"})
        self.assertEqual(event_log.data["trigger"], "manual")  # default
        self.assertEqual(event_log.data["options"]["canteen_siret_list"], "92341284500011,23456789012345")
        self.assertIsNone(event_log.data["message"])
        self.assertIsInstance(event_log.data["output"], str)

    def test_ma_cantine_base_command_creates_event_log_on_failure(self):
        # unknown combination: the command raises a CommandError
        with self.assertRaises(CommandError):
            call_command("export_dataset", model="Canteen", destination="analysis")

        event_log = EventLog.objects.get()
        self.assertEqual(event_log.category, EventLog.Category.COMMAND)
        self.assertEqual(event_log.name, "export_dataset")
        self.assertEqual(event_log.status, EventLog.Status.FAILURE)
        self.assertIn("No dataset for Canteen (analysis)", event_log.data["message"])
        self.assertIn("ERROR: No dataset for Canteen (analysis)", event_log.data["output"])

    def test_ma_cantine_base_command_output_is_truncated(self):
        short_output = "INFO - Start task\n"
        self.assertEqual(commands_utils._truncate_output(short_output), short_output)

        long_output = "INFO - first line\n" + "INFO - line\n" * 2000 + "INFO - last line\n"
        output = commands_utils._truncate_output(long_output)
        self.assertEqual(
            len(output),
            commands_utils.EVENT_LOG_OUTPUT_MAX_LENGTH + len(commands_utils.EVENT_LOG_OUTPUT_TRUNCATION_MARKER),
        )
        self.assertTrue(output.startswith("INFO - first line\n"))
        self.assertIn(commands_utils.EVENT_LOG_OUTPUT_TRUNCATION_MARKER, output)
        self.assertTrue(output.endswith("INFO - last line\n"))

    def test_ma_cantine_base_command_trigger(self):
        call_command("canteen_delete", "--canteen-siret-list", "92341284500011", "--trigger", "cron")

        self.assertEqual(EventLog.objects.get().data["trigger"], "cron")
        self.assertEqual(EventLog.objects.get().data["options"]["trigger"], "cron")

    def test_ma_cantine_base_command_trigger_choices(self):
        with self.assertRaises(CommandError):
            call_command("canteen_delete", "--canteen-siret-list", "92341284500011", "--trigger", "celery")

    @mock.patch("common.utils.commands.sentry_sdk.capture_exception")
    def test_ma_cantine_base_command_failure_is_sent_to_sentry(self, capture_exception_mock):
        with self.assertRaises(CommandError):
            call_command("export_dataset", model="Canteen", destination="analysis")

        capture_exception_mock.assert_called_once()
        self.assertIn("No dataset for Canteen (analysis)", str(capture_exception_mock.call_args.args[0]))

    def test_ma_cantine_base_command_history_source(self):
        canteen = CanteenFactory(siret="92341284500011")  # no history on creation (see CanteenFactory)
        canteen.save()
        self.assertIsNone(canteen.history.first().history_source)  # outside a command (no request)

        call_command("canteen_delete", "--canteen-siret-list", "92341284500011")

        self.assertEqual(canteen.history.first().history_source, CreationSource.COMMAND)
        self.assertFalse(in_management_command.get())  # reset after the command

    def test_ma_cantine_base_command_history_source_custom_historical_attrs(self):
        # bulk_*_with_history calls (no signal): same source as the save() calls
        self.assertEqual(
            get_history_source_custom_historical_attrs(),
            {"history_source": None, "history_source_api_oauth2_application": None},
        )
        token = in_management_command.set(True)
        try:
            self.assertEqual(
                get_history_source_custom_historical_attrs(),
                {"history_source": CreationSource.COMMAND, "history_source_api_oauth2_application": None},
            )
        finally:
            in_management_command.reset(token)

    @mock.patch("common.utils.commands.sentry_sdk.capture_exception")
    def test_ma_cantine_base_command_success_is_not_sent_to_sentry(self, capture_exception_mock):
        call_command("canteen_delete", "--canteen-siret-list", "92341284500011")

        capture_exception_mock.assert_not_called()
