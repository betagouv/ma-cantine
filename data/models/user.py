from dirtyfields import DirtyFieldsMixin
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.core.validators import ValidationError
from django.db import models
from django.db.models import Count, F, Q, Value, Case, When, BooleanField
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver
from django_otp.plugins.otp_totp.models import TOTPDevice

from common.utils import utils as utils_utils
from common.utils.images import optimize_image
from data.fields import ChoiceArrayField
from data.validators import user as user_validators
from macantine import brevo


def canteen_not_deleted_query():
    return Q(canteens__deletion_date=None)


class UserQuerySet(models.QuerySet):
    # deactivated users (is_active=False) are not synced to Brevo
    def brevo_to_create(self):
        return self.filter(is_active=True, brevo_last_update_date__isnull=True)

    def brevo_to_update(self):
        threshold = timezone.now() - timezone.timedelta(hours=brevo.CONTACT_BULK_UPDATE_LAST_UPDATED_THRESHOLD_HOURS)
        return self.exclude(brevo_is_deleted=True).filter(is_active=True, brevo_last_update_date__lte=threshold)

    def annotate_with_totp_device(self):
        return (
            self.prefetch_related("totpdevice_set")
            .annotate(totp_device_count=Count("totpdevice", distinct=True))
            .annotate(
                has_totp_device=Case(
                    When(totp_device_count__gt=0, then=Value(True)),
                    default=Value(False),
                    output_field=BooleanField(),
                )
            )
        )

    def with_canteen_stats(self):
        from data.models import Canteen

        return self.annotate(
            nb_cantines=Count("canteens", filter=canteen_not_deleted_query(), distinct=True),
            nb_cantines_groupe=Count(
                "canteens",
                filter=canteen_not_deleted_query()
                & Q(
                    canteens__production_type__in=[
                        Canteen.ProductionType.GROUPE,
                        Canteen.ProductionType.CENTRAL,
                        Canteen.ProductionType.CENTRAL_SERVING,
                    ]
                ),
                distinct=True,
            ),
            nb_cantines_site=Count(
                "canteens",
                filter=canteen_not_deleted_query() & Q(canteens__production_type=Canteen.ProductionType.ON_SITE),
                distinct=True,
            ),
            nb_cantines_satellite=Count(
                "canteens",
                filter=canteen_not_deleted_query()
                & Q(canteens__production_type=Canteen.ProductionType.ON_SITE_CENTRAL),
                distinct=True,
            ),
            nb_cantines_gestion_concedee=Count(
                "canteens",
                filter=canteen_not_deleted_query() & Q(canteens__management_type=Canteen.ManagementType.CONCEDED),
                distinct=True,
            ),
        )

    def with_canteen_diagnostic_stats(self):
        # TODO teledeclaration_campaign: add new year
        return self.annotate(
            # bilans
            nb_cantines_bilan_2025=Count(
                "canteens__diagnostics",
                filter=canteen_not_deleted_query() & Q(canteens__diagnostics__year=2025),
                distinct=True,
            ),
            nb_cantines_bilan_todo_2025=Count("canteens", filter=canteen_not_deleted_query(), distinct=True)
            - F("nb_cantines_bilan_2025"),
            # TDs
            nb_cantines_td_2025=Count(
                "canteens",
                filter=canteen_not_deleted_query() & Q(canteens__declaration_donnees_2025=True),
                distinct=True,
            ),
            nb_cantines_td_todo_2025=Count("canteens", filter=canteen_not_deleted_query(), distinct=True)
            - F("nb_cantines_td_2025"),
        )


class UserManager(BaseUserManager):
    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("L'email est obligatoire")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        if extra_fields.get("is_staff") is not True:
            raise ValueError("Un superuser doit avoir is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Un superuser doit avoir is_superuser=True.")
        return self._create_user(email, password, **extra_fields)


class User(DirtyFieldsMixin, AbstractUser):
    username = None
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class LawAwareness(models.TextChoices):
        NONE = (
            "NONE",
            "Je n’ai pas une connaissance détaillée de l’article 24 de la loi EGalim",
        )
        AIMS_DEADLINES = "AIMS_DEADLINES", "Je connais les objectifs et les échéances"
        ELIGIBLE_LABELS = "ELIGIBLE_LABELS", "Je connais la liste des labels éligibles et mentions valorisantes"
        MY_LABELS = (
            "MY_LABELS",
            "J’ai accès aux informations ou mon prestataire me fournit les informations sur les labels éligibles et mentions valorisantes concernant mes achats",
        )
        SYSTEM = (
            "SYSTEM",
            "J’ai un système de saisie formalisé (SI, Excel, papier) permettant de calculer et reporter le montant annuel de mes achats répondants aux exigences de l’article 24 de la loi EGalim (Non applicable en gestion concédée)",
        )
        TAKEN_STOCK = (
            "TAKEN_STOCK",
            "J’ai réalisé un état des lieux précis de mes approvisionnements",
        )
        OPTION_DIAGNOSTIC = (
            "OPTION_DIAGNOSTIC",
            "J’ai réalisé un diagnostic de l’offre (disponibilité et caractéristiques de l’offre des différents fournisseurs sur l’ensemble des catégories d’achats)",
        )
        ACTION_PLAN = (
            "ACTION_PLAN",
            "J’ai établi un plan d’actions pour tendre vers les objectifs de la loi EGalim, définissant notamment : le niveau d’ambition global et par catégories d’achats ; les échéances de renouvellement de contrat avec clauses EGalim ; le phasage de la progression des indicateurs EGalim",
        )
        QUALITY_ACHIEVED = (
            "QUALITY_ACHIEVED",
            "J'ai atteint les objectifs - 50% et 20%, de l’article 24 de la loi EGalim",
        )

    class JobRoles(models.TextChoices):
        ESTABLISHMENT_MANAGER = "ESTABLISHMENT_MANAGER", "Gestionnaire d'établissement"
        CATERING_PURCHASES_MANAGER = "CATERING_PURCHASES_MANAGER", "Direction Achat Société de restauration"
        DIRECT_PURCHASES_MANAGER = "DIRECT_PURCHASES_MANAGER", "Responsable d'achats en gestion directe"
        CENTRAL_MANAGER = "CENTRAL_MANAGER", "Responsable de plusieurs établissements (type cuisine centrale)"
        MANY_ESTABLISHMENTS_MANAGER = "MANY_ESTABLISHMENTS_MANAGER", "Responsable de plusieurs établissements (SRC)"
        TECHNICAL = "TECHNICAL", "Développement logiciel, analyse de données ou autre rôle technique"
        OTHER = "OTHER", "Autre"

    class Sources(models.TextChoices):
        WEBINAIRE = "WEBINAIRE", "Webinaire"
        WEB_SEARCH = "WEB_SEARCH", "Recherche web"
        INSTITUTION = "INSTITUTION", "Communication institutionnelle (DRAAF, association régionale)"
        WORD_OF_MOUTH = "WORD_OF_MOUTH", "Bouche à oreille"
        SOCIAL_MEDIA = "SOCIAL_MEDIA", "Réseaux sociaux"
        OTHER = "OTHER", "Autre (spécifiez)"

    MATOMO_FIELDS = [
        "creation_mtm_source",
        "creation_mtm_campaign",
        "creation_mtm_medium",
    ]

    BREVO_FIELDS = [
        "brevo_last_update_date",
        "brevo_is_deleted",
    ]

    DATA_CANTEEN_FIELDS = [
        "nb_cantines",
        "nb_cantines_site",
        "nb_cantines_satellite",
        "nb_cantines_groupe",
        "nb_cantines_gestion_concedee",
    ]
    DATA_CANTEEN_DIAGNOSTIC_FIELDS = [
        "nb_cantines_bilan_2025",
        "nb_cantines_bilan_todo_2025",
        "nb_cantines_td_2025",
        "nb_cantines_td_todo_2025",
    ]

    avatar = models.ImageField("Photo de profil", null=True, blank=True)
    email = models.EmailField(_("email address"), unique=True)
    email_confirmed = models.BooleanField(default=False, verbose_name="adresse email confirmée")

    law_awareness = ChoiceArrayField(
        base_field=models.CharField(max_length=255, choices=LawAwareness.choices),
        blank=True,
        null=True,
        size=None,
        verbose_name="Les affirmations suivantes concernent l'article 24 de la loi EGalim, encadrant les objectifs d'approvisionnements (50% de produits durables et de qualité dont 20% de bio). Parmi ces affirmations, plusieurs choix sont possibles. Choisissez celles qui correspondent à votre situation :",
    )

    is_dev = models.BooleanField(default=False, verbose_name="Compte développeur / technique")

    # MonComptePro
    created_with_mcp = models.BooleanField(default=False, verbose_name="Compte créé avec MonComptePro")
    mcp_id = models.TextField(blank=True, null=True, verbose_name="ID MonComptePro")
    mcp_organizations = models.JSONField(blank=True, null=True, verbose_name="Organisations sous MonComptePro")

    phone_number = models.CharField("Numéro téléphone", max_length=50, null=True, blank=True)

    job = models.CharField(
        max_length=255,
        choices=JobRoles.choices,
        blank=True,
        null=True,
        verbose_name="Fonction",
    )
    other_job_description = models.TextField(
        null=True,
        blank=True,
        verbose_name="autre fonction détail",
    )

    source = models.CharField(
        max_length=255,
        choices=Sources.choices,
        blank=True,
        null=True,
        verbose_name="Comment est-ce que la personne a connu ma cantine ?",
    )
    other_source_description = models.TextField(
        null=True,
        blank=True,
        verbose_name="autre source détail",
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

    # Emails
    opt_out_reminder_emails = models.BooleanField(default=False, verbose_name="Désactiver les emails de rappel")
    brevo_last_update_date = models.DateTimeField(
        null=True, blank=True, verbose_name="Date de la dernière mise à jour Brevo"
    )
    brevo_is_deleted = models.BooleanField(default=False, verbose_name="Indique si le contact a été supprimé de Brevo")
    brevo_snapshot = models.JSONField(null=True, blank=True, verbose_name="Dernières données envoyées à Brevo")

    data = models.JSONField(blank=True, null=True, verbose_name="Données calculées")

    # Activity (see macantine/middleware/last_seen_middleware.py)
    last_seen = models.DateTimeField(
        null=True, blank=True, verbose_name="dernière activité (mise à jour au plus une fois par jour)"
    )

    # Django fields
    # last_login, date_joined, is_active, is_staff, is_superuser

    objects = UserManager.from_queryset(UserQuerySet)()

    def __str__(self):
        return f"{self.get_full_name()} ({self.email})"

    def normalize_fields(self):
        if "email" in self.get_dirty_fields():
            self.email = utils_utils.normalize_string(self.email)

    def lowercase_fields(self):
        if "email" in self.get_dirty_fields():
            if self.email:
                self.email = self.email.lower()

    def optimize_avatar(self):
        max_avatar_size = 640
        if self.avatar:
            self.avatar = optimize_image(self.avatar, self.avatar.name, max_avatar_size)

    def reset_brevo_fields_if_email_changed(self):
        """
        Cases where we need to reset Brevo fields:
        - if email has changed: reset all Brevo fields (to recreate contact)
        """
        if self.id and self.is_dirty():
            if "email" in self.get_dirty_fields():
                self.reset_brevo_fields(with_save=False)

    def save(self, skip_validations=False, **kwargs):
        self.normalize_fields()
        self.lowercase_fields()
        self.optimize_avatar()
        self.reset_brevo_fields_if_email_changed()
        if not skip_validations:
            self.full_clean(exclude=["password"])
        super().save(**kwargs)

    def clean(self, *args, **kwargs):
        validation_errors = utils_utils.merge_validation_errors(
            user_validators.validate_user_non_staff(self),
            user_validators.validate_user_superuser(self),
        )
        if validation_errors:
            raise ValidationError(validation_errors)

    @property
    def must_confirm_email(self):
        """
        If EMAIL_CONFIRMATION_REQUIRED_FROM is set, the email confirmation is only required
        for the accounts created from this date. Otherwise it is required for all accounts.
        """
        if self.email_confirmed:
            return False
        if settings.EMAIL_CONFIRMATION_REQUIRED_FROM is None:
            return True
        return self.date_joined.date() >= settings.EMAIL_CONFIRMATION_REQUIRED_FROM

    @property
    def has_mtm_data(self):
        return self.creation_mtm_source or self.creation_mtm_campaign or self.creation_mtm_medium

    def canteens_count(self):
        return self.canteens.count()

    def has_canteens(self):
        return self.canteens.exists()

    def has_missing_diagnostic_for_year(self, year):
        return self.canteens.exists() and any(not x.has_diagnostic_for_year(year) for x in self.canteens.all())

    def has_missing_teledeclaration_for_year(self, year):
        return self.canteens.exists() and any(
            not x.has_diagnostic_teledeclared_for_year(year) for x in self.canteens.all()
        )

    def reset_brevo_fields(self, with_save=True):
        self.brevo_last_update_date = None
        self.brevo_is_deleted = False
        self.brevo_snapshot = None
        if with_save:
            self.save()

    def update_data(self, with_save=True):
        """
        Only if the stats changed (modification_date is then the date of the last change)
        Return True if the data was updated
        """
        # need to have called the user with 'with_canteen_stats' & 'with_canteen_diagnostic_stats' queryset method
        stats = {
            field: getattr(self, field) for field in self.DATA_CANTEEN_FIELDS + self.DATA_CANTEEN_DIAGNOSTIC_FIELDS
        }
        current_stats = {key: value for key, value in (self.data or {}).items() if key != "modification_date"}
        if stats == current_stats:
            return False
        self.data = {**stats, "modification_date": timezone.now().isoformat()}
        if with_save:
            self.save(update_fields=["data"])
        return True

    def get_brevo_data(self):
        """
        See macantine/brevo.py for usage.
        """
        data_canteen_fields_dict = {
            f"MA_CANTINE_{field.upper()}": self.data.get(field, 0) if self.data else 0
            for field in self.DATA_CANTEEN_FIELDS
        }
        data_canteen_diagnostic_fields_dict = {
            f"MA_CANTINE_{field.upper()}": self.data.get(field, 0) if self.data else 0
            for field in self.DATA_CANTEEN_DIAGNOSTIC_FIELDS
        }
        return {
            # user info
            "NOM": self.last_name,
            "PRENOM": self.first_name,
            "NOM_COMPLET": self.get_full_name(),
            "MA_CANTINE_DATE_INSCRIPTION": self.date_joined.strftime("%Y-%m-%d"),
            "MA_CANTINE_DERNIERE_CONNEXION": self.last_login.strftime("%Y-%m-%d") if self.last_login else "",
            "MA_CANTINE_DERNIERE_ACTIVITE": self.last_seen.strftime("%Y-%m-%d") if self.last_seen else "",
            "MA_CANTINE_COMPTE_DEV": self.is_dev,
            # user canteen & diagnostic info
            **data_canteen_fields_dict,
            **data_canteen_diagnostic_fields_dict,
        }

    def has_brevo_data_changed(self):
        """
        Compare with the last data sent to Brevo (brevo_snapshot)
        """
        return self.get_brevo_data() != self.brevo_snapshot


@receiver(pre_save, sender=TOTPDevice)
def validate_totp_device_user_is_staff(sender, instance, **kwargs):
    if instance.user and not instance.user.is_staff:
        raise ValidationError("Seul les utilisateurs staff sont autorisés à configurer un appareil 2FA (TOTP).")


@receiver(post_save, sender=User)
def update_canteen_managers(sender, instance, created, **kwargs):
    from data.models import ManagerInvitation

    if created:
        canteen_links = ManagerInvitation.objects.filter(email__iexact=instance.email)
        for link in canteen_links:
            link.canteen.managers.add(instance)
            link.delete()


@receiver(post_save, sender=User)
def create_brevo_contact_on_creation(sender, instance, created, raw, **kwargs):
    """
    Create the Brevo contact right away (for the Brevo automations), instead of waiting for the nightly sync
    - prod only (like the user_update_brevo_contacts cron)
    - errors are only logged: the user creation is never blocked (the nightly sync retries)
    """
    if created and not raw and settings.ENVIRONMENT == "prod":
        brevo.create_new_brevo_contact(instance, timezone.now())


@receiver(post_delete, sender=User)
def delete_brevo_contact_on_deletion(sender, instance, **kwargs):
    """
    Delete the Brevo contact of a deleted user (RGPD: no data kept after the deletion)
    - prod only (like the user_update_brevo_contacts cron)
    - only if the user was synced to Brevo (otherwise there is no contact)
    - errors are only logged: the user deletion is never blocked
    """
    was_synced = instance.brevo_last_update_date is not None or instance.brevo_is_deleted
    if was_synced and settings.ENVIRONMENT == "prod":
        brevo.delete_brevo_contact(instance.email)
