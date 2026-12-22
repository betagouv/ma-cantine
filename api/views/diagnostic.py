import logging

from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.db.models import Exists, OuterRef
from django.http import Http404
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveUpdateAPIView, get_object_or_404
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.response import Response
from rest_framework.views import APIView

from api.exceptions import DuplicateException
from api.permissions import (
    IsAuthenticated,
    IsAuthenticatedOrTokenHasResourceScope,
    IsCanteenManagerUrlParam,
)
from api.serializers import (
    DiagnosticAndCanteenSerializer,
    ManagerDiagnosticSerializer,
    DiagnosticCheckSerializer,
    DiagnosticRecapSerializer,
    DiagnosticSatelliteNombreRepasAnSerializer,
    DiagnosticSatelliteNombreRepasAnUpdateSerializer,
)
from api.views.utils import get_oauth_application, update_change_reason_with_auth
from data.models import Canteen, Teledeclaration
from data.models.creation_source import CreationSource
from data.models.diagnostic import Diagnostic
from data.models.diagnostic_teledeclaration_dates import CAMPAIGN_DATES, is_in_correction
from data.models.diagnostic_teledeclaration_egalim_objectives import get_egalim_group, get_egalim_objectives_notes
from macantine.utils import get_satellite_nombre_repas_an_from_groupe_diagnostic

logger = logging.getLogger(__name__)


class LongPagination(LimitOffsetPagination):
    default_limit = 100
    max_limit = 100


@extend_schema_view(
    get=extend_schema(
        summary="Lister les bilans d'une cantine.",
        description="Retourne la liste des bilans d'une cantine.",
        tags=["Bilans"],
    ),
    post=extend_schema(
        summary="Créer un nouveau bilan.",
        description="Un bilan doit être rattaché à une cantine.",
        tags=["Bilans"],
    ),
)
class DiagnosticListCreateView(ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrTokenHasResourceScope, IsCanteenManagerUrlParam]
    required_scopes = ["canteen"]
    model = Diagnostic
    serializer_class = ManagerDiagnosticSerializer
    pagination_class = LongPagination

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get_queryset(self):
        canteen = self._get_canteen()
        return canteen.diagnostics.all().order_by("year")

    def perform_create(self, serializer):
        try:
            canteen = self._get_canteen()
            serializer.is_valid(raise_exception=True)
            creation_user = self.request.user
            creation_source = serializer.validated_data.get("creation_source") or CreationSource.API
            creation_source_api_oauth2_application = get_oauth_application(self.request)
            diagnostic = serializer.save(
                canteen=canteen,
                creation_user=creation_user,
                creation_source=creation_source,
                creation_source_api_oauth2_application=creation_source_api_oauth2_application,
            )
            update_change_reason_with_auth(self, diagnostic)
        except IntegrityError as e:
            logger.warning(
                f"Attempt to create an existing diagnostic for canteen ID {self.kwargs['canteen_pk']}:\n{e}"
            )
            raise DuplicateException()


@extend_schema_view(
    get=extend_schema(
        summary="Récupérer un bilan existant.",
        description="",
        tags=["Bilans"],
    ),
    patch=extend_schema(
        summary="Modifier un bilan existant.",
        description="À noter qu'une fois un bilan télédéclaré, seuls les champs des volets additionnels (hors approvisionnement) restent modifiables, et uniquement pendant la campagne. Pour modifier les autres champs, il faut d'abord annuler la télédéclaration.",
        tags=["Bilans"],
    ),
)
class DiagnosticRetrieveUpdateView(RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticatedOrTokenHasResourceScope, IsCanteenManagerUrlParam]
    required_scopes = ["canteen"]
    http_method_names = ["get", "patch"]  # disable "put"
    model = Diagnostic
    serializer_class = ManagerDiagnosticSerializer

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get_object(self):
        canteen = self._get_canteen()
        return get_object_or_404(Diagnostic, pk=self.kwargs["pk"], canteen=canteen)

    def perform_update(self, serializer):
        # if the diagnostic is already teledeclared: only some volets can be edited (see Diagnostic.save)
        # to edit the other fields, the user must first cancel (see DiagnosticTeledeclarationCancelView)
        serializer.is_valid(raise_exception=True)
        diagnostic = serializer.save()
        update_change_reason_with_auth(self, diagnostic)


@extend_schema_view(
    get=extend_schema(
        summary="Récupérer le récapitulatif par année des bilans d'une cantine.",
        description="",
        tags=["Bilans"],
        responses=DiagnosticRecapSerializer(many=True),
    ),
)
class DiagnosticListRecapView(APIView):
    permission_classes = [IsAuthenticated, IsCanteenManagerUrlParam]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get(self, request, canteen_pk):
        canteen = self._get_canteen()
        canteen_diagnostics = Diagnostic.all_objects.filter(canteen=canteen)
        groupe_diagnostics = _get_groupe_diagnostics(canteen)
        result = []
        for year in CAMPAIGN_DATES.keys():
            # skip years where the canteen was not yet created
            if canteen.creation_date > CAMPAIGN_DATES[year]["teledeclaration_end_date"]:
                continue
            result.append(_get_diagnostic_recap_for_year(canteen, canteen_diagnostics, groupe_diagnostics, year))
        return Response(DiagnosticRecapSerializer(result, many=True).data)


@extend_schema_view(
    get=extend_schema(
        summary="Récupérer le récapitulatif d'un bilan.",
        description="Retourne le récapitulatif de l'année du bilan (même format qu'un élément de l'endpoint /recap).",
        tags=["Bilans"],
        responses=DiagnosticRecapSerializer,
    ),
)
class DiagnosticRecapView(APIView):
    permission_classes = [IsAuthenticated, IsCanteenManagerUrlParam]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get(self, request, canteen_pk, pk):
        canteen = self._get_canteen()
        diagnostic = get_object_or_404(Diagnostic, pk=pk, canteen=canteen)
        canteen_diagnostics = Diagnostic.all_objects.filter(canteen=canteen, year=diagnostic.year)
        groupe_diagnostics = _get_groupe_diagnostics(canteen).filter(year=diagnostic.year)
        result = _get_diagnostic_recap_for_year(canteen, canteen_diagnostics, groupe_diagnostics, diagnostic.year)
        return Response(DiagnosticRecapSerializer(result).data)


@extend_schema_view(
    get=extend_schema(
        summary="Récupérer le récapitulatif d'une année des bilans d'une cantine.",
        description="Retourne le récapitulatif de l'année, même si la cantine n'a pas de bilan (même format qu'un élément de l'endpoint /recap).",
        tags=["Bilans"],
        responses=DiagnosticRecapSerializer,
    ),
)
class DiagnosticYearRecapView(APIView):
    permission_classes = [IsAuthenticated, IsCanteenManagerUrlParam]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get(self, request, canteen_pk, year):
        canteen = self._get_canteen()
        # same years as the /recap endpoint (see DiagnosticListRecapView)
        if year not in CAMPAIGN_DATES or canteen.creation_date > CAMPAIGN_DATES[year]["teledeclaration_end_date"]:
            raise Http404
        canteen_diagnostics = Diagnostic.all_objects.filter(canteen=canteen, year=year)
        groupe_diagnostics = _get_groupe_diagnostics(canteen).filter(year=year)
        result = _get_diagnostic_recap_for_year(canteen, canteen_diagnostics, groupe_diagnostics, year)
        return Response(DiagnosticRecapSerializer(result).data)


def _get_groupe_diagnostics(canteen):
    """
    [NEW in 2026] Canteen in a groupe: the teledeclared diagnostics of its (current) groupe
    - only since 2026 (before: the canteen may not have been in this groupe, and 1TD1Site was already run)
    - only teledeclared (a draft can still change)
    """
    if not canteen.groupe_id:
        return Diagnostic.objects.none()
    return Diagnostic.objects.filter(canteen_id=canteen.groupe_id, year__gte=2026).teledeclared()


def _get_diagnostic_recap_for_year(canteen, canteen_diagnostics, groupe_diagnostics, year):
    # is_teledeclared: if at least 1 of the canteen's diagnostics is SUBMITTED
    is_teledeclared = any(d.year == year and d.is_teledeclared for d in canteen_diagnostics)
    # declaration_donnees: copy the canteeen's field value
    declaration_donnees = getattr(canteen, f"declaration_donnees_{year}", None)
    # canteen_diagnostic: the canteen's own diagnostic (if it exists)
    canteen_diagnostic = next(
        (d for d in canteen_diagnostics if d.year == year and not d.generated_from_groupe_diagnostic), None
    )
    # generated_from_groupe_diagnostic: the canteen's generated diagnostic (from its groupe) (if it exists)
    generated_from_groupe_diagnostic = next(
        (d for d in canteen_diagnostics if d.year == year and d.generated_from_groupe_diagnostic), None
    )
    # [NEW in 2026] groupe_diagnostic: the teledeclared diagnostic of the canteen's groupe (if it exists)
    # (available before 1TD1Site: same appro stats as the generated diagnostic, see teledeclaration_generate_1td1site)
    groupe_diagnostic = next((d for d in groupe_diagnostics if d.year == year), None)
    groupe_diagnostic_nombre_repas_an = (
        get_satellite_nombre_repas_an_from_groupe_diagnostic(groupe_diagnostic, {"id": canteen.id})
        if groupe_diagnostic
        else None
    )
    return {
        "year": year,
        "is_teledeclared": is_teledeclared,
        "declaration_donnees": declaration_donnees,
        "canteen_diagnostic": canteen_diagnostic,
        "generated_from_groupe_diagnostic": generated_from_groupe_diagnostic,
        "groupe_diagnostic": groupe_diagnostic,
        "groupe_diagnostic_nombre_repas_an": groupe_diagnostic_nombre_repas_an,
        "notes": get_egalim_objectives_notes(year, get_egalim_group([canteen.region])),
    }


@extend_schema_view(
    get=extend_schema(
        summary="Vérifier les erreurs de validation pour un bilan.",
        description="Retourne toutes les erreurs de validation potentielles pour un bilan (champs manquants, valeurs invalides, etc.).",
        tags=["Bilans"],
        responses=DiagnosticCheckSerializer,
    )
)
class DiagnosticCheckView(APIView):
    permission_classes = [IsAuthenticatedOrTokenHasResourceScope, IsCanteenManagerUrlParam]
    required_scopes = ["canteen"]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def get(self, request, canteen_pk, pk):
        canteen = self._get_canteen()
        diagnostic = get_object_or_404(Diagnostic, pk=self.kwargs["pk"], canteen=canteen)

        is_empty = diagnostic.is_empty  # property
        is_filled = diagnostic.is_filled
        is_clean, errors = diagnostic._is_clean(raise_errors=False)
        is_teledeclared = diagnostic.is_teledeclared  # property

        response = {
            "is_empty": is_empty,
            "is_filled": is_filled,
            **{field: getattr(diagnostic, field) for field in Diagnostic.IS_FILLED_VOLET_FIELDS},
            "is_clean": is_clean,
            **{field: getattr(diagnostic, field) for field in Diagnostic.IS_CLEAN_VOLET_FIELDS},
            "errors": errors,
            "is_teledeclared": is_teledeclared,
        }
        return Response(DiagnosticCheckSerializer(response).data)


@extend_schema_view(
    get=extend_schema(
        summary="Lister les restaurants satellites d'un bilan de groupe, avec leur nombre de repas par an.",
        description="Seulement pour les bilans des groupes, à partir de 2026.",
        tags=["Bilans"],
        responses=DiagnosticSatelliteNombreRepasAnSerializer(many=True),
    ),
    patch=extend_schema(
        summary="Modifier le nombre de repas par an d'un restaurant satellite d'un bilan de groupe.",
        description="Seulement pour les bilans des groupes non télédéclarés, à partir de 2026. "
        "Retourne la liste complète des satellites.",
        tags=["Bilans"],
        request=DiagnosticSatelliteNombreRepasAnUpdateSerializer,
        responses=DiagnosticSatelliteNombreRepasAnSerializer(many=True),
    ),
)
class DiagnosticSatellitesNombreRepasAnView(APIView):
    """
    [NEW in 2026] Groupe: the nombre_repas_an of each satellite (see Diagnostic.satellites_nombre_repas_an_list)
    - not available via OAuth2 (yet)
    """

    permission_classes = [IsAuthenticated, IsCanteenManagerUrlParam]

    def _get_canteen(self):
        # IsCanteenManagerUrlParam will raise a 404 if the canteen doesn't exist
        return Canteen.objects.get(pk=self.kwargs["canteen_pk"])

    def _get_diagnostic(self):
        canteen = self._get_canteen()
        diagnostic = get_object_or_404(Diagnostic, pk=self.kwargs["pk"], canteen=canteen)
        if not canteen.is_groupe:
            raise ValidationError("Seuls les bilans des groupes ont des satellites.")
        if diagnostic.year < 2026:
            raise ValidationError("Le nombre de repas par an des satellites n'existe qu'à partir de 2026.")
        return diagnostic

    def _get_response(self, diagnostic):
        # all_objects: the satellite may have been deleted since the last save of the diagnostic
        satellite_dict = Canteen.all_objects.in_bulk(
            [item["id"] for item in diagnostic.satellites_nombre_repas_an_list]
        )
        data = []
        for item in diagnostic.satellites_nombre_repas_an_list:
            satellite = satellite_dict.get(item["id"])
            data.append(
                {
                    "id": item["id"],
                    "name": getattr(satellite, "name", None),
                    "siret": getattr(satellite, "siret", None),
                    "siren_unite_legale": getattr(satellite, "siren_unite_legale", None),
                    "nombre_repas_an": item["nombre_repas_an"],
                }
            )
        return Response(DiagnosticSatelliteNombreRepasAnSerializer(data, many=True).data)

    def get(self, request, canteen_pk, pk):
        diagnostic = self._get_diagnostic()
        return self._get_response(diagnostic)

    def patch(self, request, canteen_pk, pk):
        diagnostic = self._get_diagnostic()
        if diagnostic.is_teledeclared_already:
            raise ValidationError("Le bilan est déjà télédéclaré : il faut d'abord annuler la télédéclaration.")

        serializer = DiagnosticSatelliteNombreRepasAnUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        satellite_id = serializer.validated_data["id"]
        nombre_repas_an = serializer.validated_data["nombre_repas_an"]

        if satellite_id not in [item["id"] for item in diagnostic.satellites_nombre_repas_an_list]:
            raise ValidationError("Cette cantine n'est pas un satellite du groupe.")

        diagnostic.satellites_nombre_repas_an_list = [
            {**item, "nombre_repas_an": nombre_repas_an} if item["id"] == satellite_id else item
            for item in diagnostic.satellites_nombre_repas_an_list
        ]
        diagnostic.save()  # also syncs the list with the satellites of the groupe
        update_change_reason_with_auth(self, diagnostic)
        return self._get_response(diagnostic)


class DiagnosticsToTeledeclareListView(ListAPIView):
    permission_classes = [IsAuthenticated]
    model = Diagnostic
    serializer_class = DiagnosticAndCanteenSerializer
    pagination_class = LongPagination
    ordering = "modification_date"

    def get_queryset(self):
        year = self.request.parser_context.get("kwargs").get("year")
        canteens = DiagnosticsToTeledeclareListView._get_canteens_filled(self.request.user.canteens.all())
        has_teledeclaration_submitted = (
            Teledeclaration.objects.filter(diagnostic=OuterRef("pk")).in_year(year).submitted()
        )
        has_teledeclaration_cancelled = (
            Teledeclaration.objects.filter(diagnostic=OuterRef("pk")).in_year(year).cancelled()
        )
        diagnostics_to_teledeclare = (
            Diagnostic.objects.filled()
            .filter(year=year, canteen__in=canteens, diagnostic_type__isnull=False)
            .annotate(has_teledeclaration_submitted=Exists(has_teledeclaration_submitted))
            .annotate(has_teledeclaration_cancelled=Exists(has_teledeclaration_cancelled))
        )

        diagnostics_to_teledeclare = diagnostics_to_teledeclare.exclude(has_teledeclaration_submitted=True)

        if is_in_correction():
            diagnostics_to_teledeclare = diagnostics_to_teledeclare.filter(has_teledeclaration_cancelled=True)

        return diagnostics_to_teledeclare

    @staticmethod
    def _get_canteens_filled(canteens):
        # We use this method instead of the SQL based one in the views/canteen.py file because we
        # don't need all the actions. By doing this on Python we can return early without running
        # all SQL requests when not needed. We are also not interested exactly in the kind of
        # completeness, just wether or not the canteen can teledeclare.
        # Possible to have this method in the model
        canteens_filled = [canteen for canteen in canteens if canteen.is_filled]
        return canteens_filled
