from django.test import TestCase

from data.factories import PartnerFactory


class PartnerModelSaveTest(TestCase):
    def test_long_description_is_sanitized(self):
        # on create
        partner = PartnerFactory(
            long_description='<p>Bonjour <img src="x" onerror="alert(1)"><script>alert(2)</script></p>'
        )
        partner.refresh_from_db()
        self.assertEqual(partner.long_description, '<p>Bonjour <img src="x"></p>')
        # on update
        partner.long_description = '<a href="javascript:alert(1)">lien</a>'
        partner.save()
        partner.refresh_from_db()
        self.assertEqual(partner.long_description, '<a rel="noopener noreferrer">lien</a>')
