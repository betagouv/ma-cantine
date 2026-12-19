import functools
import io

import pikepdf
from django.core.files.uploadedfile import SimpleUploadedFile

from data.factories import AccessTokenFactory, UserFactory


def authenticate(func):
    @functools.wraps(func)
    def authenticate_and_func(*args, **kwargs):
        authenticate.user = UserFactory()
        args[0].client.force_login(user=authenticate.user)
        return func(*args, **kwargs)

    return authenticate_and_func


def get_oauth2_token(scope):
    user = UserFactory()
    access_token = AccessTokenFactory(user=user, application__user=user, scope=scope)
    return (user, access_token)


def assert_almost_equal(self, value, expected_value):
    # self.assertAlmostEqual(float(value), float(expected_value), places=2)
    # self.assertEqual(int(value), int(expected_value))  # avoid rounding errors
    self.assertAlmostEqual(float(value), float(expected_value), places=0)  # check that the difference is less than 1


def create_pdf_file(name="facture.pdf"):
    pdf = pikepdf.new()
    pdf.add_blank_page()
    content = io.BytesIO()
    pdf.save(content)
    return SimpleUploadedFile(name, content.getvalue(), content_type="application/pdf")
