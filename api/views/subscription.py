import logging

import sib_api_v3_sdk
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import JsonResponse
from rest_framework import status
from rest_framework.views import APIView

from macantine.brevo import create_newsletter_contact

logger = logging.getLogger(__name__)


class SubscribeNewsletter(APIView):
    def post(self, request):
        try:
            email = request.data.get("email", "")
            if not email:
                raise ValidationError("No email given")
            email = email.strip()
            validate_email(email)
            if settings.ENVIRONMENT != "prod":
                # don't add test contacts to the real newsletter list (the form is hidden outside prod)
                logger.info(f"Newsletter subscription skipped (ENVIRONMENT is {settings.ENVIRONMENT}): {email}")
                return JsonResponse({}, status=status.HTTP_200_OK)
            create_newsletter_contact(email)
            return JsonResponse({}, status=status.HTTP_200_OK)
        except sib_api_v3_sdk.rest.ApiException as e:
            # an already existing contact isn't an error: Brevo answers 204 (update_enabled=True)
            logger.exception(f"Brevo API error in newsletter subscription:\n{e}")
            return JsonResponse(
                {"error": "Error calling SendInBlue API"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except ValidationError as e:
            logger.warning(f"Invalid email on newsletter subscription: {email}:\n{e}")
            return JsonResponse({"error": "Invalid email"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            logger.exception(f"Error on newsletter subscription:\n{e}")
            return JsonResponse(
                {"error": "An error has ocurred"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
