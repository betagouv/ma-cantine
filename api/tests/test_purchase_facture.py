import io
from unittest.mock import patch

import pikepdf
from django.conf import settings
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from api.serializers.utils import INVOICE_PDF_UNREADABLE_ERROR
from api.tests.utils import authenticate, create_pdf_file
from common.utils.antivirus import FileInfected
from data.models import Purchase
from data.factories import CanteenFactory, PurchaseFactory


class PurchaseFactureUploadApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen = CanteenFactory()
        cls.purchase = PurchaseFactory(canteen=cls.canteen)
        cls.url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": cls.canteen.id, "pk": cls.purchase.id},
        )

    def test_cannot_upload_facture_if_unauthenticated(self):
        file = create_pdf_file()
        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_upload_facture_if_canteen_does_not_exist(self):
        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": 9999, "pk": self.purchase.id},
        )
        file = create_pdf_file()
        response = self.client.post(url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_upload_facture_if_not_canteen_manager(self):
        file = create_pdf_file()
        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_upload_facture_if_purchase_does_not_exist(self):
        self.canteen.managers.add(authenticate.user)
        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": self.canteen.id, "pk": 9999},
        )
        file = create_pdf_file()

        response = self.client.post(url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_upload_facture_if_file_missing(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.post(self.url, {}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @authenticate
    def test_cannot_upload_facture_if_purchase_not_in_corresponding_canteen(self):
        canteen_other = CanteenFactory()
        purchase_other = PurchaseFactory(canteen=canteen_other)
        self.canteen.managers.add(authenticate.user)
        file = create_pdf_file()

        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": self.canteen.id, "pk": purchase_other.id},
        )
        response = self.client.post(url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_can_upload_facture(self):
        self.canteen.managers.add(authenticate.user)
        file = create_pdf_file()

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data["id"], self.purchase.id)
        self.assertIsNotNone(data["facture"])

        # Verify file was saved
        self.purchase.refresh_from_db()
        self.assertTrue(self.purchase.facture)
        self.assertIn("facture", self.purchase.facture.name)

    @authenticate
    def test_can_upload_facture_even_if_canteen_not_valid(self):
        self.canteen.managers.add(authenticate.user)
        self.canteen.siret = None
        self.canteen.save(skip_validations=True)
        self.assertIsNone(self.canteen.siret)
        self.assertFalse(self.canteen.is_filled)
        file = create_pdf_file()

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data["id"], self.purchase.id)
        self.assertIsNotNone(data["facture"])

        # Verify file was saved
        self.purchase.refresh_from_db()
        self.assertTrue(self.purchase.facture)
        self.assertIn("facture", self.purchase.facture.name)

    @authenticate
    def test_can_upload_facture_even_if_purchase_not_valid(self):
        self.canteen.managers.add(authenticate.user)
        self.purchase.caracteristiques = [Purchase.Characteristic.EUROPE, Purchase.Characteristic.FRANCE]
        self.purchase.save(skip_validations=True)
        file = create_pdf_file()

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data["id"], self.purchase.id)
        self.assertIsNotNone(data["facture"])

        # Verify file was saved
        self.purchase.refresh_from_db()
        self.assertTrue(self.purchase.facture)
        self.assertIn("facture", self.purchase.facture.name)

    @authenticate
    def test_can_replace_existing_facture(self):
        self.canteen.managers.add(authenticate.user)
        old_file = create_pdf_file("old.pdf")
        self.purchase.facture = old_file
        self.purchase.save()
        old_file_name = self.purchase.facture.name

        new_file = create_pdf_file("new.pdf")
        response = self.client.post(self.url, {"facture": new_file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.purchase.refresh_from_db()
        self.assertNotEqual(self.purchase.facture.name, old_file_name)

    @authenticate
    @patch("api.serializers.utils.scan")
    def test_facture_is_scanned_before_being_stored(self, mocked_scan):
        self.canteen.managers.add(authenticate.user)
        file = create_pdf_file()

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        mocked_scan.assert_called_once()
        self.assertEqual(mocked_scan.call_args.args[0].name, "facture.pdf")

    @authenticate
    @patch("api.serializers.utils.scan", side_effect=FileInfected("Eicar-Test-Signature"))
    def test_cannot_upload_facture_if_infected(self, mocked_scan):
        self.canteen.managers.add(authenticate.user)
        file = create_pdf_file()

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("malveillant", response.json()["facture"][0])
        mocked_scan.assert_called_once()
        self.purchase.refresh_from_db()
        self.assertFalse(self.purchase.facture)

    @authenticate
    def test_facture_javascript_is_removed_before_being_stored(self):
        self.canteen.managers.add(authenticate.user)
        pdf = pikepdf.new()
        pdf.add_blank_page()
        content = io.BytesIO()
        action = pdf.make_indirect(pikepdf.Dictionary(S=pikepdf.Name.JavaScript, JS=pikepdf.String("app.alert(1)")))
        pdf.Root[pikepdf.Name.OpenAction] = action
        pdf.Root[pikepdf.Name.Names] = pdf.make_indirect(
            pikepdf.Dictionary(JavaScript=pikepdf.Dictionary(Names=pikepdf.Array([pikepdf.String("script"), action])))
        )
        pdf.save(content)
        file = SimpleUploadedFile("facture.pdf", content.getvalue(), content_type="application/pdf")
        file.seek(0)

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.purchase.refresh_from_db()
        stored_content = self.purchase.facture.read()
        self.assertNotIn(b"app.alert(1)", stored_content)

    @authenticate
    def test_cannot_upload_facture_if_pdf_cannot_be_read(self):
        self.canteen.managers.add(authenticate.user)
        file = SimpleUploadedFile("facture.pdf", b"%PDF-1.7 pdf content")

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.json()["facture"][0], INVOICE_PDF_UNREADABLE_ERROR)
        self.purchase.refresh_from_db()
        self.assertFalse(self.purchase.facture)

    @authenticate
    def test_can_upload_facture_as_image(self):
        self.canteen.managers.add(authenticate.user)
        for file in [
            SimpleUploadedFile("facture.png", b"\x89PNG\r\n\x1a\n png content"),
            SimpleUploadedFile("facture.JPG", b"\xff\xd8\xff jpeg content"),
            SimpleUploadedFile("facture.jpeg", b"\xff\xd8\xff jpeg content"),
        ]:
            with self.subTest(file=file.name):
                response = self.client.post(self.url, {"facture": file}, format="multipart")
                self.assertEqual(response.status_code, status.HTTP_200_OK)

    @authenticate
    def test_cannot_upload_facture_with_other_format(self):
        self.canteen.managers.add(authenticate.user)
        for file in [
            SimpleUploadedFile("facture.html", b"<html><script>alert(1)</script></html>"),
            SimpleUploadedFile(
                "facture.svg", b'<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>'
            ),
            SimpleUploadedFile("facture", b"%PDF-1.7 pdf content"),  # no extension
            SimpleUploadedFile("facture.pdf", b"<html><script>alert(1)</script></html>"),  # disguised as a PDF
            SimpleUploadedFile("facture.png", b"%PDF-1.7 pdf content"),  # extension & content don't match
        ]:
            with self.subTest(file=file.name):
                response = self.client.post(self.url, {"facture": file}, format="multipart")
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn("Format de fichier non accepté", response.json()["facture"][0])
        self.purchase.refresh_from_db()
        self.assertFalse(self.purchase.facture)

    @authenticate
    def test_cannot_upload_facture_with_other_format_in_base64(self):
        """The extension of a base64 file comes from the declared content type (data:text/html;base64,...)"""
        self.canteen.managers.add(authenticate.user)
        payload = {"facture": "data:text/html;base64,PHNjcmlwdD5hbGVydCgxKTwvc2NyaXB0Pg=="}

        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Format de fichier non accepté", response.json()["facture"][0])

    @authenticate
    def test_cannot_upload_facture_too_big(self):
        self.canteen.managers.add(authenticate.user)
        file = SimpleUploadedFile("facture.pdf", b"%PDF-1.7" + b"0" * settings.UPLOAD_MAX_SIZE)

        response = self.client.post(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("10 Mo", response.json()["facture"][0])


class PurchaseFactureRetrieveApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen = CanteenFactory()
        cls.purchase = PurchaseFactory(canteen=cls.canteen, facture=create_pdf_file())
        cls.url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": cls.canteen.id, "pk": cls.purchase.id},
        )

    def test_cannot_retrieve_facture_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_retrieve_facture_if_canteen_does_not_exist(self):
        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": 9999, "pk": self.purchase.id},
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_retrieve_facture_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_retrieve_facture_if_purchase_does_not_exist(self):
        self.canteen.managers.add(authenticate.user)
        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": self.canteen.id, "pk": 9999},
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_retrieve_facture_if_purchase_not_in_corresponding_canteen(self):
        canteen_other = CanteenFactory()
        purchase_other = PurchaseFactory(canteen=canteen_other)
        self.canteen.managers.add(authenticate.user)

        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": self.canteen.id, "pk": purchase_other.id},
        )
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_can_retrieve_facture(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data["id"], self.purchase.id)
        self.assertIsNotNone(data["facture"])

    @authenticate
    def test_return_404_if_purchase_has_no_facture(self):
        self.canteen.managers.add(authenticate.user)
        self.purchase.facture = None
        self.purchase.save()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


class PurchaseFactureUpdateApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen = CanteenFactory()
        cls.purchase = PurchaseFactory(canteen=cls.canteen, facture=create_pdf_file())
        cls.url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": cls.canteen.id, "pk": cls.purchase.id},
        )

    @authenticate
    def test_cannot_update_facture_with_patch(self):
        self.canteen.managers.add(authenticate.user)
        file = create_pdf_file()

        response = self.client.patch(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    @authenticate
    def test_cannot_update_facture_with_put(self):
        self.canteen.managers.add(authenticate.user)
        file = create_pdf_file()

        response = self.client.put(self.url, {"facture": file}, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)


class PurchaseFactureDeleteApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen = CanteenFactory()
        cls.purchase = PurchaseFactory(canteen=cls.canteen, facture=create_pdf_file())
        cls.url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": cls.canteen.id, "pk": cls.purchase.id},
        )

    def test_cannot_delete_facture_if_unauthenticated(self):
        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_delete_facture_if_canteen_does_not_exist(self):
        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": 9999, "pk": self.purchase.id},
        )
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_delete_facture_if_not_canteen_manager(self):
        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_delete_facture_if_purchase_does_not_exist(self):
        self.canteen.managers.add(authenticate.user)

        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": self.canteen.id, "pk": 9999},
        )
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_delete_facture_if_purchase_not_in_corresponding_canteen(self):
        canteen_other = CanteenFactory()
        purchase_other = PurchaseFactory(canteen=canteen_other)
        self.canteen.managers.add(authenticate.user)

        url = reverse(
            "purchase_facture",
            kwargs={"canteen_pk": self.canteen.id, "pk": purchase_other.id},
        )
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_can_delete_facture(self):
        self.canteen.managers.add(authenticate.user)
        self.assertTrue(self.purchase.facture)

        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.purchase.refresh_from_db()
        self.assertFalse(self.purchase.facture)

    @authenticate
    def test_can_delete_facture_even_if_canteen_not_valid(self):
        self.canteen.managers.add(authenticate.user)
        self.canteen.siret = None
        self.canteen.save(skip_validations=True)
        self.assertIsNone(self.canteen.siret)
        self.assertFalse(self.canteen.is_filled)
        self.assertTrue(self.purchase.facture)

        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.purchase.refresh_from_db()
        self.assertFalse(self.purchase.facture)

    @authenticate
    def test_can_delete_facture_even_if_purchase_not_valid(self):
        self.canteen.managers.add(authenticate.user)
        self.purchase.caracteristiques = [Purchase.Characteristic.EUROPE, Purchase.Characteristic.FRANCE]
        self.purchase.save(skip_validations=True)
        self.assertTrue(self.purchase.facture)

        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.purchase.refresh_from_db()
        self.assertFalse(self.purchase.facture)

    @authenticate
    def test_return_404_if_purchase_has_no_facture(self):
        self.canteen.managers.add(authenticate.user)
        self.purchase.facture = None
        self.purchase.save()
        self.assertFalse(self.purchase.facture)

        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
