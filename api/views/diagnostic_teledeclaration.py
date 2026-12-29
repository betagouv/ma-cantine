import logging
import os

from django.conf import settings
from django.contrib.staticfiles import finders
from django.http import HttpResponse
from django.db import models
from django.template.defaultfilters import floatformat
from django.template.loader import get_template
from django.utils.text import slugify
from django_filters import rest_framework as django_filters
from drf_spectacular.openapi import OpenApiTypes
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.exceptions import ValidationError
from rest_framework.generics import ListAPIView, get_object_or_404
from rest_framework.views import APIView
from xhtml2pdf import pisa

from api.permissions import (
    IsAuthenticated,
    IsAuthenticatedOrTokenHasResourceScope,
    IsCanteenManagerUrlParam,
)
from api.serializers import DiagnosticTeledeclaredOpenDataSerializer, DiagnosticTeledeclaredSiteOpenDataSerializer
from data.models import Canteen, Diagnostic, Teledeclaration
from data.fields import ChoiceArrayField
from data.models.diagnostic_teledeclaration_dates import (
    CAMPAIGN_DATES,
    get_year_correction_end_date_or_campaign_end_date_or_today_date,
    is_in_teledeclaration_or_correction,
)
from data.models.diagnostic_teledeclaration_fields import (
    get_teledeclaration_config,
    get_teledeclaration_fields_all,
    get_teledeclaration_verbose_name,
)

logger = logging.getLogger(__name__)


class DiagnosticTeledeclarationCreateView(APIView):
    permission_classes = [IsAuthenticated, IsCanteenManagerUrlParam]
    required_scopes = ["canteen"]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get_object(self):
        canteen = self._get_canteen()
        return get_object_or_404(Diagnostic, pk=self.kwargs["pk"], canteen=canteen)

    def post(self, request, *args, **kwargs):
        diagnostic = self.get_object()

        # if ValidationError, it will be raised (and handled by custom_exception_handler)
        diagnostic.teledeclare(request.user)

        return HttpResponse(status=200)


class DiagnosticTeledeclarationCancelView(APIView):
    permission_classes = [IsAuthenticated, IsCanteenManagerUrlParam]
    required_scopes = ["canteen"]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get_object(self):
        canteen = self._get_canteen()
        return get_object_or_404(Diagnostic, pk=self.kwargs["pk"], canteen=canteen)

    def post(self, request, *args, **kwargs):
        diagnostic = self.get_object()

        # if ValidationError, it will be raised (and handled by custom_exception_handler)
        diagnostic.cancel()

        return HttpResponse(status=200)


@extend_schema_view(
    get=extend_schema(
        summary="Obtenir une représentation PDF de la télédéclaration.",
        tags=["Télédéclaration"],
        responses={(200, "application/pdf"): OpenApiTypes.BINARY},
    ),
)
class DiagnosticTeledeclarationPdfView(APIView):
    """
    This view returns a PDF for proof of teledeclaration
    Also works with diagnostics generated (1TD1Site)
    """

    permission_classes = [IsAuthenticatedOrTokenHasResourceScope, IsCanteenManagerUrlParam]
    required_scopes = ["canteen"]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get_object(self):
        canteen = self._get_canteen()
        return get_object_or_404(Diagnostic.all_objects, pk=self.kwargs["pk"], canteen=canteen)

    def get(self, request, *args, **kwargs):
        diagnostic = self.get_object()

        if not diagnostic.is_teledeclared:
            raise ValidationError("Le diagnostic n'a pas été télédéclaré.")

        # if diagnostic.has_invalid_reason:
        #     raise ValidationError(f"Le diagnostic est télédéclaré mais invalide : {diagnostic.invalid_reason_list}")

        template_version = CAMPAIGN_DATES[diagnostic.year]["teledeclaration_pdf_version"]
        template = get_template(f"teledeclaration_pdf/{template_version}/index.html")
        context = DiagnosticTeledeclarationPdfView.get_context(diagnostic)
        html = template.render(context)

        response = HttpResponse(content_type="application/pdf")
        filename = DiagnosticTeledeclarationPdfView.get_filename(diagnostic)
        response["Content-Disposition"] = f'attachment; filename="{filename}"'
        pisa_status = pisa.CreatePDF(html, dest=response, link_callback=DiagnosticTeledeclarationPdfView.link_callback)

        if pisa_status.err:
            logger.error(f"Error while generating PDF for diagnostic {diagnostic.id}:\n{pisa_status.err}")
            return HttpResponse("An error ocurred", status=500)

        return response

    @staticmethod
    def get_context(diagnostic):
        central_kitchen_siret = diagnostic.canteen_snapshot.get("central_kitchen_siret", None)
        central_kitchen_name = None
        if diagnostic.teledeclaration_mode == Teledeclaration.TeledeclarationMode.SATELLITE_WITHOUT_APPRO:
            try:
                central_kitchen_name = Canteen.objects.get(siret=central_kitchen_siret).name
            except (Canteen.DoesNotExist, Canteen.MultipleObjectsReturned):
                pass

        canteen = {
            **diagnostic.canteen_snapshot,
            **DiagnosticTeledeclarationPdfView._get_canteen_override_data(diagnostic),
        }
        processed_diagnostic_data = DiagnosticTeledeclarationPdfView._get_teledeclaration_override_data(diagnostic)
        additional_questions = DiagnosticTeledeclarationPdfView._get_applicable_diagnostic_rules(
            diagnostic.canteen_snapshot
        )
        volets = {
            "CANTEEN": DiagnosticTeledeclarationPdfView._get_canteen_fields(canteen),
            "MEAL_COUNT": (
                DiagnosticTeledeclarationPdfView._get_meal_count_fields(diagnostic)
                if "nombre_repas_an" in get_teledeclaration_config(diagnostic.year)["APPROVISIONNEMENT"]
                else []
            ),
            "SAISIE": DiagnosticTeledeclarationPdfView._get_saisie_fields(diagnostic),
            "APPROVISIONNEMENT": (
                DiagnosticTeledeclarationPdfView._get_volet_fields(
                    diagnostic, "APPROVISIONNEMENT", excluded_fields=["nombre_repas_an"]
                )
                if diagnostic.diagnostic_type
                else []
            ),
            "GASPILLAGE": (
                DiagnosticTeledeclarationPdfView._get_volet_fields(diagnostic, "GASPILLAGE")
                if diagnostic.is_filled_gaspillage
                else []
            ),
            "DIVERSIFICATION": (
                DiagnosticTeledeclarationPdfView._get_volet_fields(diagnostic, "DIVERSIFICATION")
                if diagnostic.is_filled_diversification
                else []
            ),
            "PLASTIQUE": (
                DiagnosticTeledeclarationPdfView._get_volet_fields(diagnostic, "PLASTIQUE")
                if diagnostic.is_filled_plastique
                else []
            ),
            "INFORMATION": (
                DiagnosticTeledeclarationPdfView._get_volet_fields(diagnostic, "INFORMATION")
                if diagnostic.is_filled_information
                else []
            ),
        }

        structure_complete_appro_data = {}
        if diagnostic.is_diagnostic_type_complete:
            structure_complete_appro_data = DiagnosticTeledeclarationPdfView._structure_complete_appro_data(diagnostic)

        return {
            **diagnostic.__dict__,
            **processed_diagnostic_data,
            **{
                "diagnostic_type": "détaillée" if diagnostic.is_diagnostic_type_complete else "simplifiée",
                "year": diagnostic.year,
                "date": diagnostic.teledeclaration_date,
                "teledeclaration_id": diagnostic.teledeclaration_id,
                "applicant": diagnostic.applicant_snapshot["name"],
                "yearly_meal_count": diagnostic.canteen_yearly_meal_count,
                "teledeclaration_mode": diagnostic.teledeclaration_mode,
                "central_kitchen_siret": central_kitchen_siret,
                "central_kitchen_name": central_kitchen_name,
                "satellites": diagnostic.satellites_snapshot or [],
                "canteen": canteen,
                "additional_questions": additional_questions,
                "complete_appro": structure_complete_appro_data,
                "volets": volets,
                "is_provisional": is_in_teledeclaration_or_correction(diagnostic.year),
                "end_campaign_date": get_year_correction_end_date_or_campaign_end_date_or_today_date(diagnostic.year),
            },
        }

    @staticmethod
    def get_filename(diagnostic):
        year = diagnostic.year
        canteen_name = slugify(diagnostic.canteen_snapshot["name"])
        teledeclaration_date = diagnostic.teledeclaration_date.strftime("%Y-%m-%d")
        return f"teledeclaration-{year}--{canteen_name}--{teledeclaration_date}.pdf"

    @staticmethod
    def link_callback(uri, rel):
        """
        Convert HTML URIs to absolute system paths so xhtml2pdf can access those
        resources
        https://xhtml2pdf.readthedocs.io/en/latest/usage.html#using-xhtml2pdf-in-django
        """
        result = finders.find(uri)
        if result:
            if not isinstance(result, (list, tuple)):
                result = [result]
            result = list(os.path.realpath(path) for path in result)
            path = result[0]
        else:
            sUrl = settings.STATIC_URL
            sRoot = settings.STATIC_ROOT
            mUrl = settings.MEDIA_URL
            mRoot = settings.MEDIA_ROOT

            if uri.startswith(mUrl):
                path = os.path.join(mRoot, uri.replace(mUrl, ""))
            elif uri.startswith(sUrl):
                path = os.path.join(sRoot, uri.replace(sUrl, ""))
            else:
                return uri

        # make sure that file exists
        if not os.path.isfile(path):
            raise Exception("media URI must start with {} or {}".format(sUrl, mUrl))
        return path

    @staticmethod
    def _get_canteen_fields(canteen):
        """
        Returns the fields of the canteen (the canteen snapshot, with human-readable values),
        in the same format as the volets fields. Empty fields are skipped
        """
        fields = [
            ("Nom", canteen.get("name")),
            ("Identifiant / ID", canteen.get("id")),
            ("Numéro SIRET", canteen.get("siret"))
            if canteen.get("siret")
            else ("Numéro SIREN", canteen.get("siren_unite_legale")),
            ("Nombre de couverts / jour", canteen.get("daily_meal_count")),
            ("Modèle économique", canteen.get("economic_model")),
            ("Mode de gestion", canteen.get("management_type")),
            ("Mode de production", canteen.get("production_type")),
            ("SIRET de la cuisine centrale", canteen.get("central_producer_siret")),
            ("Secteurs d'activité", canteen.get("sectors")),
            ("Administration générale de tutelle (ministère ou ATE)", canteen.get("line_ministry")),
        ]
        # production_type is already replaced by its label
        if canteen.get("production_type") != Canteen.ProductionType.GROUPE.label:
            fields.append(("Description", canteen.get("publication_comments")))
        return [{"label": label, "value": value} for label, value in fields if value]

    @staticmethod
    def _get_meal_count_fields(diagnostic):
        """
        Returns the yearly meal count, in the same format as the volets fields
        Groupe: also returns the yearly meal count declared for each satellite
        """
        is_groupe = diagnostic.canteen_snapshot.get("production_type") == Canteen.ProductionType.GROUPE
        label_field_name = "satellites_nombre_repas_an_sum" if is_groupe else "nombre_repas_an"
        label = get_teledeclaration_verbose_name(diagnostic.year, "APPROVISIONNEMENT", label_field_name)
        fields = [{"label": label, "value": diagnostic.canteen_yearly_meal_count}]
        if is_groupe and diagnostic.satellites_nombre_repas_an_list and diagnostic.satellites_snapshot:
            satellites_nombre_repas_an = {
                item["id"]: item.get("nombre_repas_an") for item in diagnostic.satellites_nombre_repas_an_list
            }
            for satellite in diagnostic.satellites_snapshot:
                siret_or_siren = satellite.get("siret") or satellite.get("siren_unite_legale")
                fields.append(
                    {
                        "label": f"{satellite.get('name')} {siret_or_siren} (ID : {satellite.get('id')})",
                        "value": satellites_nombre_repas_an.get(satellite.get("id")),
                    }
                )
        return fields

    @staticmethod
    def _get_canteen_override_data(diagnostic):
        """
        Returns the JSON data of the canteen parameters that need to be overridden in order for
        them to be human-readable (e.g., replacing keys with labels)
        """
        return {
            "sectors": ", ".join(diagnostic.canteen_snapshot_sector_lib_list or []),
            "production_type": (
                Canteen.ProductionType(diagnostic.canteen_snapshot["production_type"]).label
                if diagnostic.canteen_snapshot.get("production_type")
                else None
            ),
            "management_type": (
                Canteen.ManagementType(diagnostic.canteen_snapshot["management_type"]).label
                if diagnostic.canteen_snapshot.get("management_type")
                else None
            ),
            "line_ministry": (
                Canteen.Ministries(diagnostic.canteen_snapshot["line_ministry"]).label
                if diagnostic.canteen_snapshot.get("line_ministry")
                else None
            ),
            "economic_model": (
                Canteen.EconomicModel(diagnostic.canteen_snapshot["economic_model"]).label
                if diagnostic.canteen_snapshot.get("economic_model")
                else None
            ),
        }

    @staticmethod
    def _get_teledeclaration_override_data(diagnostic):
        """
        Returns the JSON data of the teledeclaration parameters that need to be overridden in order for
        them to be human-readable (e.g., replacing keys with labels and merging multiple choice with
        "other" editable choices)
        """
        processed_waste_actions = [
            Diagnostic.ActionsGaspillage(x).label for x in (diagnostic.actions_gaspillage_realisees or [])
        ]
        combined_waste_actions = processed_waste_actions + (
            [diagnostic.actions_gaspillage_autre] if diagnostic.actions_gaspillage_autre else []
        )
        processed_communication_supports = [
            Diagnostic.InformationSupport(x).label for x in (diagnostic.information_supports or [])
        ]
        combined_communication_supports = processed_communication_supports + (
            [diagnostic.information_supports_autre] if diagnostic.information_supports_autre else []
        )

        return {
            "actions_gaspillage_realisees": combined_waste_actions,
            "plan_diversification_actions": [
                Diagnostic.PlanDiversificationActions(x).label for x in (diagnostic.plan_diversification_actions or [])
            ],
            "menu_vegetarien_frequence": (
                Diagnostic.MenuVegetarienFrequence(diagnostic.menu_vegetarien_frequence).label
                if diagnostic.menu_vegetarien_frequence
                else None
            ),
            "service_type": (
                Diagnostic.ServiceType(diagnostic.service_type).label if diagnostic.service_type else None
            ),
            "menu_vegetarien_type": (
                Diagnostic.MenuVegetarienType(diagnostic.menu_vegetarien_type).label
                if diagnostic.menu_vegetarien_type
                else None
            ),
            "menu_vegetarien_bases": [
                Diagnostic.MenuVegetarienBase(x).label for x in (diagnostic.menu_vegetarien_bases or [])
            ],
            "information_frequence": (
                Diagnostic.InformationFrequence(diagnostic.information_frequence).label
                if diagnostic.information_frequence
                else None
            ),
            "information_supports": combined_communication_supports,
        }

    # this method should correspond to the rules in frontend utils : applicableDiagnosticRules
    @staticmethod
    def _get_applicable_diagnostic_rules(canteen_snapshot):
        donation_agreement = diversification_plan = False
        if "daily_meal_count" in canteen_snapshot and canteen_snapshot["daily_meal_count"]:
            donation_agreement = canteen_snapshot["daily_meal_count"] >= 3000
            diversification_plan = canteen_snapshot["daily_meal_count"] >= 200
        return {
            "donation_agreement": donation_agreement,
            "diversification_plan": diversification_plan,
        }

    @staticmethod
    def _structure_complete_appro_data(diagnostic):
        """
        This function restructures appro data to reduce template code
        """
        labels_variable_to_display = {
            "bio": "Bio",
            "bio_dont_commerce_equitable": "Bio et Commerce équitable",
            "label_rouge": "Label Rouge",
            "aocaop_igp_stg": "AOC/AOP, IGP ou STG",
            "hve": "Certification Environnementale de Niveau 2 ou HVE",
            "peche_durable": "Écolabel pêche durable",
            "rup": "RUP",
            "commerce_equitable": "Commerce équitable (hors bio)",
            "fermier": "Fermier",
            "externalites": "Externalités environnementales",
            "performance": "Performance environnementale",
            "non_egalim": "Non-EGalim",
            "france": "Origine France",
            "circuit_court": "Origine France (dont circuit-court)",
            "local": "Origine France (dont local)",
        }
        family_variable_to_display = {
            "viandes_volailles": "Viandes et volailles",
            "produits_de_la_mer": "Poissons, produits de la mer et de l'aquaculture",
            "fruits_et_legumes": "Fruits et légumes",
            "charcuterie": "Charcuterie",
            "produits_laitiers": "Produits laitiers",
            "boulangerie": "Boulangerie",
            "boissons": "Boissons",
            "autres": "Autres produits",
        }
        structured_data = {}
        for label, display_label in labels_variable_to_display.items():
            structured_data[display_label] = {}
            for family, display_family in family_variable_to_display.items():
                structured_data[display_label][display_family] = getattr(diagnostic, f"valeur_{family}_{label}")
        return structured_data

    @staticmethod
    def _get_saisie_fields(diagnostic):
        """
        Returns the fields of the "Mode de saisie" block (not in the config file: labels defined here)
        """
        fields = [
            ("diagnostic_type", "Vous avez choisi"),
            ("generated_from_purchases", "A été automatiquement généré depuis l'Outil Suivi des Achats"),
        ]
        return [
            {
                "label": label,
                "value": DiagnosticTeledeclarationPdfView._get_prettify_value(
                    Diagnostic._meta.get_field(field_name), getattr(diagnostic, field_name)
                ),
            }
            for field_name, label in fields
        ]

    @staticmethod
    def _get_volet_fields(diagnostic, volet, excluded_fields=()):
        """
        Returns the fields of the volet from the config file of the diagnostic year,
        with the verbose name from the config file and the formatted value
        """
        fields = []
        for field_name in get_teledeclaration_fields_all(diagnostic.year, volet, diagnostic.diagnostic_type):
            if field_name in excluded_fields:
                continue
            field = Diagnostic._meta.get_field(field_name)
            fields.append(
                {
                    "label": get_teledeclaration_verbose_name(diagnostic.year, volet, field_name),
                    "value": DiagnosticTeledeclarationPdfView._get_prettify_value(
                        field, getattr(diagnostic, field_name)
                    ),
                }
            )
        return fields

    @staticmethod
    def _get_prettify_value(field, value):
        """
        Returns the human-readable value of the field
        """
        if value is None or value == [] or value == "":
            return None
        if isinstance(field, ChoiceArrayField):
            choices = dict(field.base_field.flatchoices)
            return ", ".join(str(choices.get(item, item)) for item in value)
        if field.choices:
            return str(dict(field.flatchoices).get(value, value))
        if isinstance(field, models.BooleanField):
            return "Oui" if value else "Non"
        if isinstance(field, models.DecimalField) and field.name.startswith("valeur_"):
            return f"{floatformat(value, 2)} €"
        return value


class DiagnosticTeledeclaredOpenDataListView(ListAPIView):
    serializer_class = DiagnosticTeledeclaredOpenDataSerializer
    filter_backends = [django_filters.DjangoFilterBackend]
    ordering_fields = ["creation_date"]

    def get_queryset(self, year):
        return Diagnostic.objects.publicly_visible().valid_td_by_year(year).order_by("teledeclaration_date")


class DiagnosticTeledeclaredSiteOpenDataListView(DiagnosticTeledeclaredOpenDataListView):
    """
    1TD1Site: 1 diagnostic per site (same queryset as the stats of the Observatoire)
    - the diagnostics generated for the satellites of a groupe are included
    - the diagnostics of the groupes are excluded
    """

    serializer_class = DiagnosticTeledeclaredSiteOpenDataSerializer

    def get_queryset(self, year):
        return (
            Diagnostic.all_objects.publicly_visible()
            .valid_td_site_by_year(year)
            .order_by("teledeclaration_date", "id")
        )
