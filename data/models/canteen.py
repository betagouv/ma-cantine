from urllib.parse import quote

from django.conf import settings
from dirtyfields import DirtyFieldsMixin
from django.contrib.auth import get_user_model
from django.contrib.postgres.fields import ArrayField
from django.core.validators import ValidationError
from django.core.exceptions import NON_FIELD_ERRORS
from django.db import models
from django.db.models import BooleanField, Case, Count, Exists, F, Func, OuterRef, Q, Subquery, Value, When
from django.db.models.functions import Coalesce, Length
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from django.utils.functional import cached_property
from simple_history.models import HistoricalRecords
from simple_history.utils import update_change_reason

from common.utils import siret as utils_siret
from common.utils import utils as utils_utils
from common.utils.images import optimize_image
from data.fields import ChoiceArrayField
from data.models import AuthenticationMethodHistoricalRecords
from data.models.creation_source import CreationSource
from data.models.geo import Department, Region, get_region_from_department
from data.models.sector import (
    ADMINISTRATION_SECTOR_LIST,
    SECTOR_HAS_LINE_MINISTRY_LIST,
    Sector,
    annotate_with_sector_category_list,
)
from data.models.canteen_petite_structure import compute_is_petite_structure
from data.utils import has_charfield_missing_query
from data.validators import canteen as canteen_validators
from data.models.diagnostic_teledeclaration_dates import (
    CAMPAIGN_DATES,
    get_current_campaign_year,
    get_year_campaign_end_date_or_today_date,
    is_in_correction,
    is_in_teledeclaration,
    is_in_teledeclaration_or_correction,
)

from .softdeletionmodel import SoftDeletionManager, SoftDeletionModel, SoftDeletionQuerySet


def get_diagnostic_year_choices():
    return [(y, str(y)) for y in CAMPAIGN_DATES.keys()]


def list_properties(queryset, property):
    return list(queryset.values_list(property, flat=True))


def get_is_administration(sector_list: list[str], economic_model: str | None, line_ministry: str | None) -> bool:
    """
    A public canteen, in an administration sector, with a line ministry
    """
    return bool(
        set(sector_list or []).intersection(ADMINISTRATION_SECTOR_LIST)
        and economic_model == Canteen.EconomicModel.PUBLIC
        and line_ministry
    )


def has_siret_or_siren_unite_legale_query():
    has_siret_query = ~has_charfield_missing_query("siret")
    has_siren_unite_legale_query = ~has_charfield_missing_query("siren_unite_legale")
    return has_siret_query | has_siren_unite_legale_query


def is_groupe_query():
    return Q(production_type=Canteen.ProductionType.GROUPE)


def is_central_query():
    return Q(production_type=Canteen.ProductionType.CENTRAL)


def is_serving_query():
    return Q(
        production_type__in=[
            Canteen.ProductionType.CENTRAL_SERVING,
            Canteen.ProductionType.ON_SITE,
            Canteen.ProductionType.ON_SITE_CENTRAL,
        ]
    )


def is_satellite_query():
    return Q(production_type=Canteen.ProductionType.ON_SITE_CENTRAL)


def is_public_query():
    return Q(economic_model=Canteen.EconomicModel.PUBLIC)


def is_filled_query():
    return Q(is_filled=True)


def is_clean_query():
    return Q(is_clean=True)


def is_petite_structure_query():
    return Q(is_petite_structure=True)


class CanteenQuerySet(SoftDeletionQuerySet):
    def publicly_visible(self):
        return self.exclude(production_type=Canteen.ProductionType.GROUPE).exclude(
            line_ministry=Canteen.Ministries.ARMEE
        )

    def publicly_hidden(self):
        return self.filter(
            Q(production_type=Canteen.ProductionType.GROUPE) | Q(line_ministry=Canteen.Ministries.ARMEE)
        )

    def created_before_year_campaign_end_date(self, year):
        canteen_created_before_date = get_year_campaign_end_date_or_today_date(year)
        if canteen_created_before_date:
            return self.filter(creation_date__lt=canteen_created_before_date)
        return self.none()

    def not_deleted_before_year_campaign_end_date(self, year):
        canteen_deleted_after_date = get_year_campaign_end_date_or_today_date(year)
        if canteen_deleted_after_date:
            return self.filter(Q(deletion_date__isnull=True) | Q(deletion_date__gt=canteen_deleted_after_date))
        return self.none()

    def is_groupe(self):
        return self.filter(is_groupe_query())

    def is_central(self):
        return self.filter(is_central_query())

    def is_serving(self):
        return self.filter(is_serving_query())

    def is_satellite(self):
        return self.filter(is_satellite_query())

    def get_satellites_old(self, central_producer_siret):
        return self.filter(is_satellite_query(), central_producer_siret=central_producer_siret)

    def is_public(self):
        return self.filter(is_public_query())

    def has_geo_data_missing(self):
        """
        Why is pat_list missing? Not all city_insee_code are linked to a PAT
        """
        return self.filter(
            has_charfield_missing_query("city")
            | has_charfield_missing_query("postal_code")
            | has_charfield_missing_query("epci")
            | has_charfield_missing_query("epci_lib")
            | has_charfield_missing_query("department")
            | has_charfield_missing_query("department_lib")
            | has_charfield_missing_query("region")
            | has_charfield_missing_query("region_lib")
        )

    def annotate_with_satellites_in_db_count(self):
        # # https://docs.djangoproject.com/en/4.1/ref/models/expressions/#using-aggregates-within-a-subquery-expression
        # TODO: improve with a related_name on the groupe FK
        satellites = Canteen.objects.filter(groupe_id=OuterRef("pk")).order_by().values("groupe_id")
        satellites_count = satellites.annotate(count=Count("id")).values("count")
        satellites_missing_data = satellites.has_missing_data()
        satellites_missing_data_count = satellites_missing_data.annotate(count=Count("id")).values("count")
        return self.annotate(
            satellites_in_db_count=Case(
                When(is_groupe_query(), then=Coalesce(Subquery(satellites_count), 0)), default=0
            ),
            satellites_in_db_missing_data_count=Case(
                When(is_groupe_query(), then=Coalesce(Subquery(satellites_missing_data_count), 0)), default=0
            ),
        )

    def annotate_with_is_managed_by_user(self, user):
        if not user or user.is_anonymous:
            return self.annotate(is_managed_by_user=Value(False, output_field=BooleanField()))
        return self.prefetch_related("managers").annotate(
            is_managed_by_user=Exists(
                self.exclude(managers=None).filter(managers__id=user.id, pk=OuterRef("pk")),
            )
        )

    def annotate_with_purchases_for_year(self, year):
        from data.models import Purchase

        purchases_for_year = Purchase.objects.filter(canteen=OuterRef("pk")).for_year(year)
        return self.annotate(has_purchases_for_year=Exists(purchases_for_year))

    def annotate_with_diagnostic_for_year(self, year):
        from data.models import Diagnostic

        diagnostics = Diagnostic.objects.filter(
            Q(canteen=OuterRef("groupe_id")) | Q(canteen=OuterRef("pk")), year=year
        )
        groupe_diagnostics = diagnostics.filter(canteen=OuterRef("groupe_id"))
        # filled & clean (see Diagnostic.compute_is_clean: only the rules that depend on the diagnostic itself)
        diagnostics_filled = diagnostics.filled_and_clean()
        groupe_diagnostics_with_cc_mode = groupe_diagnostics.filter(
            central_kitchen_diagnostic_mode__isnull=False
        ).exclude(central_kitchen_diagnostic_mode="")
        diagnostics_teledeclared = diagnostics.teledeclared()
        # the canteen's diagnostic (without its groupe's)
        canteen_diagnostics = Diagnostic.objects.filter(canteen=OuterRef("pk"), year=year)
        return self.annotate(
            diagnostic_for_year=Subquery(diagnostics.values("id")[:1]),
            diagnostic_for_year_status=Subquery(diagnostics.values("status")[:1]),
            groupe_diagnostic_for_year=Subquery(groupe_diagnostics.values("id")[:1]),
            groupe_diagnostic_for_year_status=Subquery(groupe_diagnostics.values("status")[:1]),
            has_diagnostic_filled_for_year=Exists(diagnostics_filled),
            diagnostic_for_year_cc_mode=Subquery(
                groupe_diagnostics_with_cc_mode.values("central_kitchen_diagnostic_mode")[:1]
            ),
            has_diagnostic_teledeclared_for_year=Exists(diagnostics_teledeclared),
            has_groupe_diagnostic_teledeclared_for_year=Exists(groupe_diagnostics.teledeclared()),
            has_canteen_diagnostic_fill_clean_for_year=Exists(canteen_diagnostics.filled_and_clean()),
            has_canteen_diagnostic_teledeclared_for_year=Exists(canteen_diagnostics.teledeclared()),
        )

    def annotate_with_requires_line_ministry(self):
        """
        requires_line_ministry is True if the canteen has at least one sector requiring line ministry
        sectors requiring line_ministry: {SECTOR_HAS_LINE_MINISTRY_LIST}
        """
        return self.annotate(
            requires_line_ministry=Case(
                When(is_public_query() & Q(sector_list__overlap=SECTOR_HAS_LINE_MINISTRY_LIST), then=Value(True)),
                default=Value(False),
                output_field=BooleanField(),
            )
        )

    def annotate_with_sector_list_count(self):
        return self.annotate(sector_list_count=F("sector_list__len"))

    def annotate_with_sector_category_list(self):
        return annotate_with_sector_category_list(self)

    def annotate_with_image_count(self):
        return self.prefetch_related("images").annotate(image_count=Count("images", distinct=True))

    def has_siret(self):
        return self.exclude(has_charfield_missing_query("siret"))

    def has_siret_or_siren_unite_legale(self):
        return self.filter(has_siret_or_siren_unite_legale_query())

    def has_city_insee_code(self):
        return self.exclude(has_charfield_missing_query("city_insee_code"))

    def has_city_insee_code_missing(self):
        return self.filter(has_charfield_missing_query("city_insee_code"))

    def has_city_insee_code_and_length_5(self):
        return (
            self.has_city_insee_code()
            .annotate(city_insee_code_len=Length("city_insee_code"))
            .filter(city_insee_code_len=5)
        )

    def has_missing_data(self):
        """
        Canteens not filled, or not clean (not valid)
        """
        return self.exclude(is_filled_query() & is_clean_query())

    def is_filled(self):
        return self.filter(is_filled_query())

    def is_petite_structure(self):
        return self.filter(is_petite_structure_query())

    def group_and_count_by_field(self, field):
        """
        https://docs.djangoproject.com/en/5.2/topics/db/aggregation/#values
        Example:
        - Input: 4 canteens: 3 with management_type 'direct', 1 with 'conceded'
        - Usage: group_and_count_by_field('management_type')
        - Output: [{'management_type': 'direct', 'count': 3}, {'management_type': 'conceded', 'count': 1}]
        """
        if field == "sector_category":
            self = self.annotate_with_sector_category_list().annotate(
                sector_category=Func(F("sector_category_list"), function="unnest")
            )
        return self.values(field).annotate(count=Count("id", distinct=True)).order_by("-count")

    def annotate_with_action_for_year(self, year):
        from data.models import Diagnostic

        # prep groupe rules
        self = self.annotate_with_satellites_in_db_count()
        # prep add diag & TD actions
        self = self.annotate_with_purchases_for_year(year)
        self = self.annotate_with_diagnostic_for_year(year)
        # annotate with action
        conditions = []
        # outside the campaign without a teledeclared diagnostic
        if not is_in_teledeclaration_or_correction():
            conditions.append(
                When(has_diagnostic_teledeclared_for_year=False, then=Value(Canteen.Actions.DID_NOT_TELEDECLARE))
            )
        # in correction but without a teledeclared diagnostic
        if is_in_correction():
            conditions.append(
                When(
                    Q(groupe_id__isnull=False)
                    & Q(
                        has_diagnostic_teledeclared_for_year=False,
                        diagnostic_for_year_cc_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
                        groupe_diagnostic_for_year_status=Diagnostic.DiagnosticStatus.DRAFT,
                    ),
                    then=Value(Canteen.Actions.DID_NOT_TELEDECLARE),
                )
            )
            conditions.append(
                When(
                    Q(
                        has_diagnostic_teledeclared_for_year=False,
                        diagnostic_for_year_status=Diagnostic.DiagnosticStatus.DRAFT,
                    ),
                    then=Value(Canteen.Actions.DID_NOT_TELEDECLARE),
                )
            )
        # anytime of the year
        if int(year) <= 2025:
            # until 2025: the groupe declares for its satellites only in central_kitchen_diagnostic_mode ALL
            conditions.append(
                When(
                    Q(groupe_id__isnull=False)
                    & is_filled_query()
                    & is_clean_query()
                    & Q(
                        diagnostic_for_year_cc_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
                        has_diagnostic_teledeclared_for_year=False,
                    ),
                    then=Value(Canteen.Actions.NOTHING_SATELLITE),
                )
            )
            conditions.append(
                When(
                    Q(groupe_id__isnull=False)
                    & Q(
                        diagnostic_for_year_cc_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
                        has_diagnostic_teledeclared_for_year=True,
                    ),
                    then=Value(Canteen.Actions.NOTHING_SATELLITE_TELEDECLARED),
                )
            )
        else:
            # from 2026: the groupe always declares for its satellites
            if is_in_teledeclaration():
                # the canteen can also teledeclare its additional purchases (its own diagnostic)
                satellite_can_teledeclare = (
                    Q(
                        groupe_id__isnull=False,
                        has_canteen_diagnostic_fill_clean_for_year=True,
                        has_canteen_diagnostic_teledeclared_for_year=False,
                    )
                    & is_filled_query()
                    & is_clean_query()
                )
                conditions.append(
                    When(
                        satellite_can_teledeclare & Q(has_groupe_diagnostic_teledeclared_for_year=True),
                        then=Value(Canteen.Actions.SATELLITE_TELEDECLARE_GROUPE_TELEDECLARED),
                    )
                )
                conditions.append(
                    When(satellite_can_teledeclare, then=Value(Canteen.Actions.SATELLITE_TELEDECLARE_WAITING))
                )
            conditions.append(
                When(
                    Q(groupe_id__isnull=False, has_groupe_diagnostic_teledeclared_for_year=True),
                    then=Value(Canteen.Actions.NOTHING_SATELLITE_TELEDECLARED),
                )
            )
            conditions.append(
                When(Q(groupe_id__isnull=False), then=Value(Canteen.Actions.NOTHING_SATELLITE)),
            )
        conditions.append(
            When(
                has_diagnostic_teledeclared_for_year=True,
                then=Value(Canteen.Actions.NOTHING),
            )
        )
        conditions.append(
            When(
                is_groupe_query() & Q(satellites_in_db_count=0),
                then=Value(Canteen.Actions.ADD_SATELLITES),
            )
        )
        conditions.append(
            When(
                Q(diagnostic_for_year=None) & Q(has_purchases_for_year=True),
                then=Value(Canteen.Actions.PREFILL_DIAGNOSTIC),
            )
        )
        conditions.append(When(diagnostic_for_year=None, then=Value(Canteen.Actions.CREATE_DIAGNOSTIC)))
        conditions.append(When(has_diagnostic_filled_for_year=False, then=Value(Canteen.Actions.FILL_DIAGNOSTIC)))
        conditions.append(When(~is_filled_query() | ~is_clean_query(), then=Value(Canteen.Actions.FILL_CANTEEN_DATA)))
        conditions.append(
            When(
                is_groupe_query() & Q(satellites_in_db_missing_data_count__gt=0),
                then=Value(Canteen.Actions.FILL_SATELLITE_CANTEEN_DATA),
            )
        )
        if is_in_correction():
            conditions.append(
                When(
                    Q(
                        has_diagnostic_teledeclared_for_year=False,
                        diagnostic_for_year_status=Diagnostic.DiagnosticStatus.CORRECTION,
                    ),
                    then=Value(Canteen.Actions.TELEDECLARE),
                )
            )
        if is_in_teledeclaration():
            conditions.append(
                When(has_diagnostic_teledeclared_for_year=False, then=Value(Canteen.Actions.TELEDECLARE))
            )
        return self.annotate(action=Case(*conditions, default=Value(Canteen.Actions.NOTHING)))


class CanteenManager(SoftDeletionManager):
    queryset_model = CanteenQuerySet


class Canteen(DirtyFieldsMixin, SoftDeletionModel):
    class ManagementType(models.TextChoices):
        DIRECT = "direct", "Directe"
        CONCEDED = "conceded", "Concédée"

    class ProductionType(models.TextChoices):
        GROUPE = "groupe", "Groupe"
        CENTRAL = "central", "Cuisine centrale"  # legacy
        CENTRAL_SERVING = "central_serving", "Cuisine centrale et site"  # legacy
        ON_SITE = "site", "Restaurant avec cuisine sur place"
        ON_SITE_CENTRAL = (
            "site_cooked_elsewhere",
            "Restaurant satellite",
        )

    class EconomicModel(models.TextChoices):
        PUBLIC = "public", "Public"
        PRIVATE = "private", "Privé"

    class PublicationStatus(models.TextChoices):
        DRAFT = "draft", "🔒 Non publié"
        PUBLISHED = "published", "✅ Publié"

    class Actions(models.TextChoices):
        ADD_SATELLITES = "10_add_satellites", "Ajouter des restaurants satellites"
        PREFILL_DIAGNOSTIC = "18_prefill_diagnostic", "Créer et pré-remplir le diagnostic"
        CREATE_DIAGNOSTIC = "20_create_diagnostic", "Créer le diagnostic"
        FILL_DIAGNOSTIC = "30_fill_diagnostic", "Compléter le diagnostic"
        FILL_CANTEEN_DATA = "35_fill_canteen_data", "Compléter les infos de la cantine"
        FILL_SATELLITE_CANTEEN_DATA = "36_fill_satellite_canteen_data", "Compléter les infos des cantines satellites"
        TELEDECLARE = "40_teledeclare", "Télédéclarer"
        DID_NOT_TELEDECLARE = "45_did_not_teledeclare", "Non télédéclaré"
        NOTHING_SATELLITE = "90_nothing_satellite", "En attente de la télédéclaration de votre groupe"
        NOTHING_SATELLITE_TELEDECLARED = (
            "91_nothing_satellite_teledeclared",
            "Rien à faire (télédéclaré par votre groupe)",
        )
        SATELLITE_TELEDECLARE_WAITING = (
            "92_satellite_teledeclare_waiting",
            "Télédéclarer vos approvisionnements additionnels (en attente de votre groupe)",
        )
        SATELLITE_TELEDECLARE_GROUPE_TELEDECLARED = (
            "93_satellite_teledeclare_groupe_teledeclared",
            "Télédéclarer vos approvisionnements additionnels (télédéclaré par votre groupe)",
        )
        NOTHING = "95_nothing", "Rien à faire !"

    class Ministries(models.TextChoices):
        AFFAIRES_ETRANGERES = "affaires_etrangeres", "Affaires étrangères"
        AGRICULTURE = "agriculture", "Agriculture, Alimentation et Forêts"
        ARMEE = "armee", "Armées"
        TERRITOIRES = "territoires", "Cohésion des territoires - Relations avec les collectivités territoriales"
        CULTURE = "culture", "Culture"
        ECONOMIE = "economie", "Économie et finances"
        JEUNESSE = "jeunesse", "Éducation et Jeunesse"
        ENSEIGNEMENT_SUPERIEUR = "enseignement_superieur", "Enseignement supérieur et Recherche"
        ECOLOGIE = "ecologie", "Environnement"
        TRANSFORMATION = "transformation", "Fonction Publiques"
        INTERIEUR = "interieur", "Intérieur et Outre-mer"
        JUSTICE = "justice", "Justice"
        MER = "mer", "Mer"
        ADMINISTRATION_TERRITORIALE = (
            "administration_territoriale",
            "Préfecture - Administration Territoriale de l'État (ATE)",
        )
        AUTORITES_INDEPENDANTES = (
            "autorites_independantes",
            "Présidence de la république - Autorités indépendantes (AAI, API)",
        )
        PREMIER_MINISTRE = "premier_ministre", "Services du Premier Ministre"
        SANTE = "sante", "Santé et Solidarités"
        SPORT = "sport", "Sport"
        TRAVAIL = "travail", "Travail"

    GEO_PAT_FIELDS = ["pat_list", "pat_lib_list"]
    GEO_FIELDS = [
        "city_insee_code",
        "city",
        "postal_code",
        "epci",
        "epci_lib",
        *GEO_PAT_FIELDS,
        "department",
        "department_lib",
        "region",
        "region_lib",
    ]
    # not all city_insee_code are linked to a PAT
    GEO_FIELDS_WITHOUT_PAT = list(set(GEO_FIELDS) - set(GEO_PAT_FIELDS))

    TD_FIELDS = [
        "declaration_donnees_2021",
        "declaration_donnees_2022",
        "declaration_donnees_2023",
        "declaration_donnees_2024",
        "declaration_donnees_2025",
        "declaration_donnees_2026",
    ]

    MATOMO_FIELDS = [
        "creation_mtm_source",
        "creation_mtm_campaign",
        "creation_mtm_medium",
    ]

    CREATION_META_FIELDS = [
        "creation_date",
        "modification_date",
        "creation_user",
        "creation_source",
        "creation_source_api_oauth2_application",
        "import_source",
    ]

    name = models.CharField(max_length=255, verbose_name="nom")

    siret = models.CharField(max_length=14, null=True, blank=True, validators=[utils_siret.validate_siret])
    siren_unite_legale = models.CharField(
        max_length=9,
        null=True,
        blank=True,
        verbose_name="siren de l'unité légale",
        validators=[utils_siret.validate_siren],
    )

    city_insee_code = models.CharField(
        max_length=5, null=True, blank=True, verbose_name="Code INSEE"
    )  # nécessaire pour remplir les autres champs geo
    city = models.CharField(max_length=255, null=True, blank=True, verbose_name="ville")
    postal_code = models.CharField(max_length=20, null=True, blank=True, verbose_name="code postal")
    epci = models.CharField(
        max_length=9, null=True, blank=True, verbose_name="Code EPCI", validators=[utils_siret.validate_siren]
    )
    epci_lib = models.CharField(max_length=255, null=True, blank=True, verbose_name="nom EPCI")
    pat_list = ArrayField(
        base_field=models.CharField(max_length=255), blank=True, default=list, verbose_name="codes PAT"
    )
    pat_lib_list = ArrayField(
        base_field=models.CharField(max_length=255), blank=True, default=list, verbose_name="noms PAT"
    )
    department = models.CharField(
        max_length=3, null=True, blank=True, choices=Department.choices, verbose_name="département"
    )
    department_lib = models.CharField(max_length=255, null=True, blank=True, verbose_name="nom du département")
    region = models.CharField(max_length=3, null=True, blank=True, choices=Region.choices, verbose_name="région")
    region_lib = models.CharField(max_length=255, null=True, blank=True, verbose_name="nom de la région")

    sector_list = ChoiceArrayField(
        base_field=models.CharField(max_length=255, choices=Sector.choices),
        default=list,
        blank=True,
        verbose_name="secteurs d'activité",
    )
    line_ministry = models.CharField(
        max_length=255, null=True, blank=True, choices=Ministries.choices, verbose_name="Ministère de tutelle"
    )
    managers = models.ManyToManyField(
        get_user_model(),
        blank=True,
        related_name="canteens",
        verbose_name="gestionnaires",
    )
    claimed_by = models.ForeignKey(
        get_user_model(),
        blank=True,
        null=True,
        verbose_name="Personne qui a revendiqué la cantine",
        on_delete=models.SET_NULL,
    )
    has_been_claimed = models.BooleanField(default=False, verbose_name="cette cantine a été revendiquée")

    daily_meal_count = models.PositiveIntegerField(null=True, blank=True, verbose_name="repas par jour")
    yearly_meal_count = models.PositiveIntegerField(
        null=True, blank=True, verbose_name="repas par an (y compris livrés)"
    )

    groupe = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        verbose_name="Groupe",
        on_delete=models.SET_NULL,
    )
    central_producer_siret = models.CharField(
        max_length=14,
        null=True,
        blank=True,
        verbose_name="siret de la cuisine centrale",
        validators=[utils_siret.validate_siret],
    )
    management_type = models.CharField(
        max_length=255,
        choices=ManagementType.choices,
        null=True,
        blank=True,
        verbose_name="mode de gestion",
    )
    production_type = models.CharField(
        max_length=255,
        choices=ProductionType.choices,
        null=True,
        blank=True,
        verbose_name="mode de production",
    )
    economic_model = models.CharField(
        max_length=50,
        choices=EconomicModel.choices,
        null=True,
        blank=True,
        verbose_name="Modèle économique",
    )

    is_filled = models.BooleanField(default=False, verbose_name="cantine complétée ? (champ calculé)")
    is_clean = models.BooleanField(default=False, verbose_name="cantine valide ? (champ calculé)")
    is_petite_structure = models.BooleanField(
        default=False, verbose_name="petite structure (expérimentation) ? (champ calculé)"
    )

    # TDs (rempli grâce à teledeclare & canteen_fill_declaration_donnees_year_field)
    declaration_donnees_2021 = models.BooleanField(default=False, verbose_name="a télédéclaré ses données de 2021")
    declaration_donnees_2022 = models.BooleanField(default=False, verbose_name="a télédéclaré ses données de 2022")
    declaration_donnees_2023 = models.BooleanField(default=False, verbose_name="a télédéclaré ses données de 2023")
    declaration_donnees_2024 = models.BooleanField(default=False, verbose_name="a télédéclaré ses données de 2024")
    declaration_donnees_2025 = models.BooleanField(default=False, verbose_name="a télédéclaré ses données de 2025")
    declaration_donnees_2026 = models.BooleanField(default=False, verbose_name="a télédéclaré ses données de 2026")

    logo = models.ImageField(null=True, blank=True, verbose_name="Logo")

    # Publication things
    redacted_appro_years = ChoiceArrayField(
        base_field=models.IntegerField(choices=get_diagnostic_year_choices),
        default=list,
        blank=True,
        verbose_name="les années pour lesquelles les données d'appro sont masquées",
    )
    publication_comments = models.TextField(
        null=True,
        blank=True,
        verbose_name="commentaires de publication",
    )
    quality_comments = models.TextField(
        null=True,
        blank=True,
        verbose_name="commentaires de mesure appro",
    )
    waste_comments = models.TextField(
        null=True,
        blank=True,
        verbose_name="commentaires de mesure gaspillage",
    )
    diversification_comments = models.TextField(
        null=True,
        blank=True,
        verbose_name="commentaires de mesure diversification",
    )
    plastics_comments = models.TextField(
        null=True,
        blank=True,
        verbose_name="commentaires de mesure plastiques",
    )
    information_comments = models.TextField(
        null=True,
        blank=True,
        verbose_name="commentaires de mesure information",
    )

    # experiments
    reservation_expe_participant = models.BooleanField(
        null=True, blank=True, verbose_name="participante à l'expérimentation réservation"
    )

    vegetarian_expe_participant = models.BooleanField(
        null=True, blank=True, verbose_name="participante à l'expérimentation repas végétariens"
    )

    # Automatic tasks
    siret_inconnu = models.BooleanField(
        default=False, verbose_name="le siret de cette cantine est inconnu (obtenu via API Recherche Entreprises)"
    )
    siret_etat_administratif = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        verbose_name="état administratif du siret (obtenu via API Recherche Entreprises)",
    )
    recherche_entreprises_data = models.JSONField(
        # not null: simple_history's update_change_reason filters on every field, and JSONField=None matches JSON null
        default=dict,
        blank=True,
        verbose_name="données de l'unité légale & de l'établissement (obtenues via API Recherche Entreprises)",
    )

    # Campaign tracking
    creation_mtm_source = models.TextField(
        null=True, blank=True, verbose_name="mtm_source du lien tracké lors de la création"
    )
    creation_mtm_campaign = models.TextField(
        null=True, blank=True, verbose_name="mtm_campaign du lien tracké lors de la création"
    )
    creation_mtm_medium = models.TextField(
        null=True, blank=True, verbose_name="mtm_medium du lien tracké lors de la création"
    )

    import_source = models.CharField(
        max_length=255, null=True, blank=True, verbose_name="Source de l'import de la cantine"
    )

    creation_user = models.ForeignKey(
        get_user_model(),
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="canteens_created",
        verbose_name="utilisateur qui a créé la cantine",
    )
    creation_source = models.CharField(
        max_length=255,
        choices=CreationSource.choices,
        blank=True,
        null=True,
        verbose_name="Source de création de la cantine",
    )
    creation_source_api_oauth2_application = models.ForeignKey(
        settings.OAUTH2_PROVIDER_APPLICATION_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="canteens_created",
        verbose_name="app OAuth2 (API) qui a créé la cantine",
    )

    creation_date = models.DateTimeField(auto_now_add=True)
    modification_date = models.DateTimeField(auto_now=True)
    history = HistoricalRecords(bases=[AuthenticationMethodHistoricalRecords])

    objects = CanteenManager.from_queryset(CanteenQuerySet)()
    all_objects = CanteenManager.from_queryset(CanteenQuerySet)(alive_only=False)

    class Meta:
        verbose_name = "cantine"
        verbose_name_plural = "cantines"
        ordering = ["-creation_date"]
        indexes = [
            models.Index(fields=["siret"]),
            models.Index(fields=["central_producer_siret"]),
        ]

    def __str__(self):
        return self.name

    def normalize_fields(self):
        for field_name in ["siret", "siren_unite_legale", "epci", "central_producer_siret"]:
            setattr(self, field_name, utils_utils.normalize_string(getattr(self, field_name)))

    def optimize_logo(self):
        max_image_size = 1024
        if self.logo:
            self.logo = optimize_image(self.logo, self.logo.name, max_image_size)

    def reset_geo_fields_if_siret_or_city_insee_code_changed(self):
        """
        Cases where we need to reset geo fields:
        - the canteen already exists in the database
        - AND the siret has changed (city_insee_code will also be reset)
        # - OR the siren_unite_legale has changed (TODO. for now the city_insee_code should change as well for geo_fields to be reset)
        - OR the city_insee_code has changed (and previous city_insee_code must not be have been empty)
        """
        if self.id and self.is_dirty():
            if "siret" in self.get_dirty_fields() and self.siret:
                self.reset_geo_fields(with_city_insee_code=True, with_save=False)
            # elif "siren_unite_legale" in self.get_dirty_fields() and self.siren_unite_legale:
            elif (
                "city_insee_code" in self.get_dirty_fields()
                and self.city_insee_code
                and self.get_dirty_fields()["city_insee_code"]
            ):
                self.reset_geo_fields(with_city_insee_code=False, with_save=False)

    def set_should_fill_geo_fields(self):
        """
        Used by the post_save signal (fill_geo_fields_from_siret), because dirty fields are reset after save.
        Cases where we need to fill geo fields:
        - the canteen is being created
        - OR the siret has changed (and is not empty)
        - OR the city_insee_code has changed (and is not empty)
        - OR the geo fields have been reset (see reset_geo_fields())
        """
        dirty_fields = self.get_dirty_fields()
        self._should_fill_geo_fields = (
            self._state.adding
            or ("siret" in dirty_fields and bool(self.siret))
            or ("city_insee_code" in dirty_fields and bool(self.city_insee_code))
            or getattr(self, "_geo_fields_reset", False)
        )
        self._geo_fields_reset = False

    def set_groupe_id_list_to_sync(self):
        """
        Used by the post_save signal (sync_groupe_diagnostics_satellites), because dirty fields are reset after save.
        The diagnostics of a groupe need to be synced (see Diagnostic.sync_satellites_nombre_repas_an_list) when:
        - a canteen is linked to the groupe (on creation or update)
        - a canteen is unlinked from the groupe (the old groupe)
        - a satellite of the groupe is deleted
        """
        dirty_fields = self.get_dirty_fields(check_relationship=True)
        groupe_id_set = set()
        if self._state.adding or "groupe" in dirty_fields:
            groupe_id_set.update([dirty_fields.get("groupe"), self.groupe_id])
        if "deletion_date" in dirty_fields:
            groupe_id_set.add(self.groupe_id)
        self._groupe_id_list_to_sync = [groupe_id for groupe_id in groupe_id_set if groupe_id]

    def set_is_filled(self):
        self.is_filled = self._is_filled()

    def set_is_clean(self):
        self.is_clean, _ = self._is_clean(raise_errors=False)

    def set_is_petite_structure(self):
        self.is_petite_structure = self._is_petite_structure()

    def clean(self, *args, **kwargs):
        validation_errors = utils_utils.merge_validation_errors(
            canteen_validators.validate_canteen_siret_or_siren_unite_legale(self),
            canteen_validators.validate_canteen_management_type_field(self),
            canteen_validators.validate_canteen_production_type_field(self),
            canteen_validators.validate_canteen_production_type_change(self),
            canteen_validators.validate_canteen_economic_model_field(self),
            canteen_validators.validate_canteen_meal_count_fields(self),
            canteen_validators.validate_canteen_sector_list_field(self),
            canteen_validators.validate_canteen_line_ministry_field(self),
            canteen_validators.validate_canteen_groupe_field(self),
            canteen_validators.validate_canteen_groupe_change(self),
            canteen_validators.validate_canteen_central_producer_siret_field(self),
        )
        if validation_errors:
            raise ValidationError(validation_errors)

    def save(self, skip_validations=False, **kwargs):
        """
        - cleanup some fields (siret, siren_unite_legale, epci, central_producer_siret, logo)
        - set region from department
        - full_clean(): run validations (with extra validations in clean())
            - this can be skipped with skip_validations=True (USE WITH CAUTION)
            - except the groupe change validation (always run)
        - set is_clean & is_filled (always, even with skip_validations=True)
        """
        self.normalize_fields()
        self.optimize_logo()
        self.reset_geo_fields_if_siret_or_city_insee_code_changed()
        self.set_should_fill_geo_fields()
        self.set_groupe_id_list_to_sync()
        if skip_validations:
            groupe_change_errors = canteen_validators.validate_canteen_groupe_change(self)
            if groupe_change_errors:
                raise ValidationError(groupe_change_errors)
            self.set_is_clean()
        else:
            self._is_clean(raise_errors=True)
            self.is_clean = True
        self.set_is_filled()
        self.set_is_petite_structure()
        super().save(**kwargs)
        # see also: post_save signal

    def delete(self, skip_validations=False, **kwargs):
        """
        Override the SoftDeletionModel delete method
        - add the skip_validations parameter to skip validations (USE WITH CAUTION)
        - if groupe: make sure no satellite cantines are linked to it (see validate_canteen_groupe_delete)
            - always run, even with skip_validations=True
        """
        groupe_delete_errors = canteen_validators.validate_canteen_groupe_delete(self)
        if groupe_delete_errors:
            raise ValidationError(groupe_delete_errors[NON_FIELD_ERRORS])
        super().delete(skip_validations=skip_validations, **kwargs)

    @property
    def url_slug(self):
        return f"{self.id}--{quote(self.name)}"

    @property
    def url_path(self):
        return f"/nos-cantines/{self.url_slug}"

    @property
    def siret_or_siren_unite_legale(self) -> str:
        return self.siret or self.siren_unite_legale or ""

    @property
    def is_public(self) -> bool:
        return self.economic_model and self.economic_model == Canteen.EconomicModel.PUBLIC

    @property
    def is_groupe(self) -> bool:
        return self.production_type and self.production_type == Canteen.ProductionType.GROUPE

    @property
    def is_central(self) -> bool:
        return self.production_type and self.production_type in [
            Canteen.ProductionType.CENTRAL,
        ]

    @property
    def is_central_cuisine(self) -> bool:
        return self.production_type and self.production_type in [
            Canteen.ProductionType.CENTRAL,
            Canteen.ProductionType.CENTRAL_SERVING,
        ]

    @property
    def is_groupe_or_central_cuisine(self) -> bool:
        return self.is_groupe or self.is_central_cuisine

    @property
    def is_serving(self):
        return self.production_type and self.production_type in [
            Canteen.ProductionType.CENTRAL_SERVING,
            Canteen.ProductionType.ON_SITE,
            Canteen.ProductionType.ON_SITE_CENTRAL,
        ]

    @property
    def satellites(self):
        if self.is_groupe:
            return self.canteen_set.all()
        elif self.is_central_cuisine:
            if self.siret:
                return Canteen.objects.get_satellites_old(self.siret)
        return Canteen.objects.none()

    @property
    def satellites_count(self):
        return self.satellites.count()

    @property
    def satellites_missing_data_count(self):
        return self.satellites.has_missing_data().count()

    @property
    def satellites_already_teledeclared_count(self):
        if self.is_groupe:
            year = get_current_campaign_year()
            # same as filtering annotate_with_action_for_year on NOTHING_SATELLITE_TELEDECLARED & NOTHING
            return (
                self.satellites.annotate_with_diagnostic_for_year(year)
                .filter(has_diagnostic_teledeclared_for_year=True)
                .count()
            )

    @property
    def is_satellite(self) -> bool:
        return self.production_type and self.production_type == Canteen.ProductionType.ON_SITE_CENTRAL

    @property
    def can_be_in_groupe(self) -> bool:
        """
        A groupe can contain satellites and sites
        """
        return self.production_type in [Canteen.ProductionType.ON_SITE_CENTRAL, Canteen.ProductionType.ON_SITE]

    @property
    def central_kitchen(self):
        if self.groupe_id:
            return self.groupe

    @property
    def central_kitchen_diagnostics(self):
        if self.groupe_id:
            return self.groupe.diagnostics.filter(central_kitchen_diagnostic_mode__isnull=False)

    @property
    def sector_lib_list(self):
        from data.models.sector import get_sector_lib_list_from_sector_list

        return get_sector_lib_list_from_sector_list(self.sector_list)

    @property
    def category_lib_list_from_sector_list(self):
        from data.models.sector import get_category_lib_list_from_sector_list

        return get_category_lib_list_from_sector_list(self.sector_list)

    @property
    def is_spe(self) -> bool:
        return bool(self.line_ministry)

    @property
    def can_be_claimed(self):
        return not self.managers.exists()

    @property
    def has_missing_geo_data(self) -> bool:
        """
        returns True if at least one geo field is missing
        Note: not all city_insee_code belong to a PAT. So we don't check these fields.
        """
        for field_name in self.GEO_FIELDS_WITHOUT_PAT:
            if not getattr(self, field_name):
                return True
        return False

    @property
    def logo_full_url(self) -> str | None:
        if self.logo:
            return self.logo.url
        return None

    def _is_filled(self) -> bool:
        # basic rules
        is_filled = (
            bool(self.name)
            and bool(self.daily_meal_count)
            and bool(self.siret or self.siren_unite_legale)
            and bool(self.management_type)
            and bool(self.production_type)
        )
        # groupe-specific rules
        # - the check on satellites_count is only done in teledeclare()
        # serving-specific rules: basics
        if is_filled and self.is_serving:
            is_filled = (
                bool(self.city_insee_code)
                and bool(self.economic_model)
                and bool(self.sector_list)
                and len(self.sector_list) <= 3
            )
        # serving-specific rules: line_ministry
        if (
            is_filled
            and self.is_serving
            and self.is_public
            and set(self.sector_list).intersection(SECTOR_HAS_LINE_MINISTRY_LIST)
        ):
            is_filled = bool(self.line_ministry)
        return is_filled

    def _is_clean(self, raise_errors=False) -> tuple[bool, dict]:
        """
        Run the validations (full_clean()). Used in save() to set the is_clean field.

        Edge cases not covered (yet): the stored is_clean can be stale, until the canteen is saved again
        (or canteen_fill_computed_fields is run):
        - some validations depend on other canteens, and are not recomputed when these change:
            - siret uniqueness: another canteen takes (or releases) the same siret
              (only possible with skip_validations, or when a canteen is deleted / restored)
            - satellite: its groupe is no longer a groupe (production_type change)
        - the validation rules change (new or stricter validators)
        - the canteen is updated without save() (e.g. queryset update(), bulk_create())
        """
        try:
            self.full_clean()
            return True, {}
        except ValidationError as e:
            if raise_errors:
                raise
            return False, e.message_dict

    def _is_petite_structure(self) -> bool:
        return compute_is_petite_structure(self)

    def has_diagnostic_for_year(self, year):
        has_diagnostic = self.diagnostics.filter(year=year).exists()
        has_central_kitchen_diagnostic = (
            self.central_kitchen_diagnostics and self.central_kitchen_diagnostics.filter(year=year).exists()
        )
        return has_diagnostic or has_central_kitchen_diagnostic

    def has_diagnostic_teledeclared_for_year(self, year):
        has_diagnostics_teledeclared = self.diagnostics.filter(year=year).teledeclared().exists()
        has_central_kitchen_diagnostic_teledeclared = (
            self.central_kitchen_diagnostics
            and self.central_kitchen_diagnostics.filter(year=year).teledeclared().exists()
        )
        return has_diagnostics_teledeclared or has_central_kitchen_diagnostic_teledeclared

    def get_declaration_donnees_year_display(self, year):
        from data.models.teledeclaration import Teledeclaration

        if getattr(self, f"declaration_donnees_{year}"):
            if self.teledeclaration_set.filter(
                year=year, status=Teledeclaration.TeledeclarationStatus.SUBMITTED
            ).exists():
                return "📩 Télédéclarée"
            else:
                return "📩 Télédéclarée (par CC)"
        return ""

    @property
    def publication_status_display_to_public(self):
        if self.is_groupe or self.line_ministry == Canteen.Ministries.ARMEE:
            return Canteen.PublicationStatus.DRAFT
        return Canteen.PublicationStatus.PUBLISHED

    def _get_region(self):
        return get_region_from_department(self.department)

    def reset_geo_fields(self, with_city_insee_code=False, with_save=True):
        """
        Helper to reset geo fields
        The geolocation bot will then fill them again (using the siret) (post_save signal)
        """
        if with_city_insee_code:
            self.city_insee_code = None
        self.city = None
        self.postal_code = None
        self.epci = None
        self.epci_lib = None
        self.pat_list = []
        self.pat_lib_list = []
        self.department = None
        self.department_lib = None
        self.region = None
        self.region_lib = None
        self.siret_inconnu = False
        self.siret_etat_administratif = None
        self._geo_fields_reset = True  # the post_save signal will fill them again
        if with_save:
            self.save(skip_validations=True)
            update_change_reason(self, "Reset geo fields")

    @cached_property
    def appro_diagnostics(self):
        diag_ids = list_properties(self.diagnostics, "id")

        if self.central_kitchen_diagnostics:
            # for any given year, could have own diag or CC diag
            # CC diag always takes precedent TODO: do we consistently assume this?
            # if don't have own diag, include CC diag in set
            cc_diag_years = list_properties(self.central_kitchen_diagnostics, "year")
            own_diagnostics = self.diagnostics.exclude(year__in=cc_diag_years)

            diag_ids = list_properties(self.central_kitchen_diagnostics, "id")
            diag_ids += list_properties(own_diagnostics, "id")

        from data.models import Diagnostic

        this_year = timezone.now().date().year
        return Diagnostic.objects.filter(id__in=diag_ids, year__lt=this_year).order_by("-year")

    @cached_property
    def service_diagnostics(self):
        diag_ids = list_properties(self.diagnostics, "id")

        if self.central_kitchen_diagnostics:
            cc_service_diagnostics = self.central_kitchen_diagnostics.filter(central_kitchen_diagnostic_mode="ALL")
            # for any given year, could have own diag or CC diag
            # CC diag always takes precedent, if ALL TODO: do we consistently assume this?
            # if don't have own diag, include CC diag in set
            cc_diag_years = list_properties(cc_service_diagnostics, "year")
            own_diagnostics = self.diagnostics.exclude(year__in=cc_diag_years)

            diag_ids = list_properties(cc_service_diagnostics, "id")
            diag_ids += list_properties(own_diagnostics, "id")

        from data.models import Diagnostic

        this_year = timezone.now().date().year
        return Diagnostic.objects.filter(id__in=diag_ids, year__lt=this_year).order_by("-year")

    @cached_property
    def published_appro_diagnostics(self):
        diagnostics_to_redact_id_list = []
        for year in self.redacted_appro_years:
            diag = self.appro_diagnostics.filter(year=year).first()
            if diag and not diag.is_teledeclared:
                diagnostics_to_redact_id_list.append(diag.id)
        return self.appro_diagnostics.exclude(id__in=diagnostics_to_redact_id_list)

    @cached_property
    def published_service_diagnostics(self):
        # a wrapper to have consistent naming conventions
        return self.service_diagnostics

    @cached_property
    def latest_published_year(self):
        if not self.published_appro_diagnostics and not self.published_service_diagnostics:
            return

        latest_appro = self.published_appro_diagnostics.only("year").first()
        latest_service = self.published_service_diagnostics.only("year").first()

        appro_year = latest_appro.year if latest_appro else 0
        service_year = latest_service.year if latest_service else 0

        max_year = max(appro_year, service_year)
        return max_year if max_year > 0 else None

    @cached_property
    def latest_published_appro_diagnostic(self):
        return self.published_appro_diagnostics.filter(year=self.latest_published_year).first()

    @cached_property
    def latest_published_service_diagnostic(self):
        return self.published_service_diagnostics.filter(year=self.latest_published_year).first()

    @property
    def is_administration(self):
        return get_is_administration(self.sector_list, self.economic_model, self.line_ministry)

    @property
    def lead_image(self):
        return self.images.first()


@receiver(post_save, sender=Canteen)
def fill_geo_fields_from_siret(sender, instance, created, **kwargs):
    """
    On canteen creation (or when its siret or city_insee_code changes), we need to fill its geo fields

    Notes:
    - not triggered on other saves (nor on fixture loading), see set_should_fill_geo_fields()
    - SIRET without city_insee_code: we fetch it (API Recherche Entreprises), then fill the other geo fields
    - SIRET or SIREN with city_insee_code: we don't override it, we fill the other (missing) geo fields
    - SIREN: if city_insee_code is not set, we can't fill geo fields (we don't know which city to use), so we don't do anything
    - GROUPE canteens: they don't have siret, so it won't be triggered for them
    """
    from macantine import tasks

    if not getattr(instance, "_should_fill_geo_fields", False):
        return
    if instance.siret and not instance.city_insee_code:
        tasks.update_canteen_geo_fields_from_siret(instance)
    elif instance.city_insee_code:
        tasks.update_canteen_geo_data_from_insee_code(instance)


@receiver(post_save, sender=Canteen)
def sync_groupe_diagnostics_satellites(sender, instance, created, **kwargs):
    """
    [NEW in 2026] When a satellite is linked to (or unlinked from) a groupe, or deleted:
    sync the satellites_nombre_repas_an_list of the groupe's diagnostics (2026+, not teledeclared)
    - see set_groupe_id_list_to_sync() & Diagnostic.sync_satellites_nombre_repas_an_list()
    - the history user is set by simple_history's HistoryRequestMiddleware (if in a request)
    """
    from data.models import Diagnostic

    groupe_id_list = getattr(instance, "_groupe_id_list_to_sync", [])
    if not groupe_id_list:
        return
    instance._groupe_id_list_to_sync = []
    diagnostic_qs = Diagnostic.objects.not_teledeclared().filter(
        canteen_id__in=groupe_id_list,
        canteen__production_type=Canteen.ProductionType.GROUPE,
        year__gte=2026,
    )
    for diagnostic in diagnostic_qs:
        diagnostic._change_reason = f"Groupe satellites sync (canteen {instance.id})"
        diagnostic.save()  # syncs satellites_nombre_repas_an_list


class CanteenImage(models.Model):
    canteen = models.ForeignKey(Canteen, related_name="images", on_delete=models.CASCADE, null=True)
    image = models.ImageField()
    alt_text = models.TextField(
        null=True,
        blank=True,
        verbose_name="texte alternatif (pour les utilisateurs qui ne peuvent pas voir l'image)",
    )

    creation_date = models.DateTimeField(auto_now_add=True)
    modification_date = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id"]

    def save(self, **kwargs):
        self.image = optimize_image(self.image, self.image.name)
        super().save(**kwargs)
