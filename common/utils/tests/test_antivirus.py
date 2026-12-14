from unittest.mock import patch

import clamd
from django.core.files.base import ContentFile
from django.test import SimpleTestCase, override_settings

from common.utils.antivirus import AntivirusUnavailable, FileInfected, scan


@override_settings(CLAMAV_ENABLED=True, CLAMAV_SOCKET="/run/clamav/clamd.ctl", CLAMAV_TIMEOUT=10)
class ScanTest(SimpleTestCase):
    def setUp(self):
        self.file = ContentFile(b"%PDF-1.7\n", name="facture.pdf")

    def mock_instream(self, result=None, side_effect=None):
        return patch.object(clamd.ClamdUnixSocket, "instream", return_value=result, side_effect=side_effect)

    def test_clean_file_is_accepted(self):
        with self.mock_instream({"stream": ("OK", None)}):
            self.assertIsNone(scan(self.file))

    def test_file_is_rewound_so_the_storage_can_write_it(self):
        with self.mock_instream({"stream": ("OK", None)}):
            scan(self.file)
        self.assertEqual(self.file.read(), b"%PDF-1.7\n")

    def test_already_read_file_is_scanned_from_the_start(self):
        """instream() lit le fichier là où il se trouve : un fichier déjà lu serait analysé vide."""
        self.file.read()
        with patch.object(clamd.ClamdUnixSocket, "instream", return_value={"stream": ("OK", None)}) as instream:
            scan(self.file)
        self.assertEqual(instream.call_args.args[0].read(), b"%PDF-1.7\n")

    def test_infected_file_raises_with_the_signature(self):
        with self.mock_instream({"stream": ("FOUND", "Eicar-Signature")}):
            with self.assertRaises(FileInfected) as context:
                scan(self.file)
        self.assertEqual(str(context.exception), "Eicar-Signature")

    def test_unreachable_daemon_raises_unavailable(self):
        """On refuse le dépôt plutôt que de conclure qu'un fichier non analysé est sain."""
        with self.mock_instream(side_effect=clamd.ConnectionError("Error connecting to socket")):
            with self.assertRaises(AntivirusUnavailable):
                scan(self.file)

    def test_file_too_big_raises_unavailable(self):
        """clamd refuse les flux dépassant StreamMaxLength."""
        with self.mock_instream(side_effect=clamd.BufferTooLongError()):
            with self.assertRaises(AntivirusUnavailable):
                scan(self.file)

    def test_unexpected_status_raises_unavailable(self):
        with self.mock_instream({"stream": ("ERROR", "quelque chose d'inattendu")}):
            with self.assertRaises(AntivirusUnavailable):
                scan(self.file)

    @override_settings(CLAMAV_ENABLED=False)
    def test_disabled_antivirus_accepts_without_scanning(self):
        """CC_CLAMAV absent : dev local et review apps, où aucun démon ne tourne."""
        with self.mock_instream(side_effect=AssertionError("ne doit pas être appelé")):
            self.assertIsNone(scan(self.file))
