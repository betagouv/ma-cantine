import io
import logging

import pikepdf
from django.conf import settings
from django.core.files.uploadedfile import SimpleUploadedFile
from drf_base64.fields import Base64FileField
from pikepdf.sanitize import remove_javascript
from rest_framework import serializers

from common.utils.antivirus import AntivirusUnavailable, FileInfected, scan
from data.models import Diagnostic
from data.models.diagnostic_teledeclaration_fields import get_teledeclaration_latest_verbose_names

logger = logging.getLogger(__name__)


class PurchaseField(serializers.DecimalField):
    def __init__(self):
        super().__init__(max_digits=20, decimal_places=2, required=False)


# allowed extensions, with the signature ("magic bytes") the file content must start with
INVOICE_ALLOWED_FORMATS = {
    "pdf": b"%PDF-",
    "png": b"\x89PNG\r\n\x1a\n",
    "jpg": b"\xff\xd8\xff",
    "jpeg": b"\xff\xd8\xff",
}
INVOICE_FORMAT_ERROR = "Format de fichier non accepté : merci d'envoyer un PDF ou une image (JPEG, PNG)."
INVOICE_PDF_UNREADABLE_ERROR = "Ce PDF n'a pas pu être lu (fichier corrompu ou protégé par un mot de passe) : merci d'envoyer un autre PDF ou une image (JPEG, PNG)."


def get_invoice_extension(file):
    return file.name.rsplit(".", 1)[-1].lower() if "." in file.name else ""


def validate_invoice_file(file):
    """
    Only accept PDF & images (JPEG, PNG) of max UPLOAD_MAX_SIZE: the frontend restricts it, but the API could be called directly.
    The content is checked (not only the extension or the content type, both declared by the client):
    otherwise any file (HTML, SVG with scripts...) could be stored & served from the bucket.
    """
    if file.size > settings.UPLOAD_MAX_SIZE:
        raise serializers.ValidationError(
            f"Le fichier dépasse la taille maximale de {settings.UPLOAD_MAX_SIZE_PRETTY}."
        )
    extension = get_invoice_extension(file)
    if extension not in INVOICE_ALLOWED_FORMATS:
        raise serializers.ValidationError(INVOICE_FORMAT_ERROR)
    signature = INVOICE_ALLOWED_FORMATS[extension]
    file.seek(0)
    header = file.read(len(signature))
    file.seek(0)
    if header != signature:
        raise serializers.ValidationError(INVOICE_FORMAT_ERROR)


def remove_javascript_from_invoice_file(file):
    if get_invoice_extension(file) != "pdf":
        return file
    try:
        file.seek(0)
        with pikepdf.open(file) as pdf:
            remove_javascript(pdf)
            # we could also neutralize the actions that reach the network or filesystem (/Launch, /SubmitForm, /URI…)
            # with pikepdf.sanitize.remove_external_access(pdf): not done for now (it would also disable the links)
            sanitized_file = io.BytesIO()
            pdf.save(sanitized_file)
    except pikepdf.PikepdfError:
        raise serializers.ValidationError(INVOICE_PDF_UNREADABLE_ERROR)
    return SimpleUploadedFile(file.name, sanitized_file.getvalue(), content_type="application/pdf")


class InvoiceFileField(Base64FileField):
    def to_internal_value(self, data):
        file = super().to_internal_value(data)
        validate_invoice_file(file)
        try:
            scan(file)
        except FileInfected:
            raise serializers.ValidationError("Ce fichier a été identifié comme malveillant.")
        except AntivirusUnavailable as e:
            logger.error("Facture refusée, analyse antivirus impossible : %s", e)
            raise serializers.ValidationError("Le fichier n'a pas pu être vérifié, merci de réessayer.") from e
        return remove_javascript_from_invoice_file(file)


# Set all the serializer fields as read_only (declared fields & ModelSerializer generated fields)
# Usage: class MySerializer(ReadOnlySerializerMixin, serializers.ModelSerializer)
# (comment instead of docstring: drf-spectacular would use it as the description of every serializer)
class ReadOnlySerializerMixin:
    def get_extra_kwargs(self):
        # ModelSerializer only: build the generated fields as read_only (like Meta.read_only_fields)
        extra_kwargs = super().get_extra_kwargs()
        fields = getattr(self.Meta, "fields", None)
        if isinstance(fields, (list, tuple)):
            for field_name in fields:
                extra_kwargs.setdefault(field_name, {})["read_only"] = True
        return extra_kwargs

    def get_fields(self):
        # declared fields (& ModelSerializer generated fields if Meta.fields = "__all__")
        fields = super().get_fields()
        for field in fields.values():
            field.read_only = True
            field.required = False  # read_only fields can't be required
        return fields


def choice_list_to_choices(choice_list):
    return [(choice.value, choice.label) for choice in choice_list]


def set_help_text_from_verbose_name(serializer_class):
    """
    Set help_text for serializer fields based on model field verbose_name
    Diagnostic: the teledeclaration configuration's verbose_name comes first (the most recent one, see
    teledeclaration/<year>/champs.json)
    """
    if hasattr(serializer_class, "Meta") and hasattr(serializer_class.Meta, "model"):
        model = serializer_class.Meta.model

        # Override get_fields to set help_text
        original_get_fields = getattr(serializer_class, "get_fields")

        def get_fields(self):
            fields = original_get_fields(self)  # Call original method
            teledeclaration_verbose_names = get_teledeclaration_latest_verbose_names() if model is Diagnostic else {}

            # Set help_text for model fields
            for field_name, field in fields.items():
                try:
                    # field.source: for fields exposed under another name (ex: v1 English names)
                    model_field_name = field.source or field_name
                    model_field = model._meta.get_field(model_field_name)
                    verbose_name = teledeclaration_verbose_names.get(model_field_name) or getattr(
                        model_field, "verbose_name", None
                    )
                    if verbose_name:
                        field.help_text = verbose_name
                except Exception:
                    # Field might not exist in model (computed properties, etc.)
                    pass

            return fields

        # Replace the method
        setattr(serializer_class, "get_fields", get_fields)

        return serializer_class

    return serializer_class
