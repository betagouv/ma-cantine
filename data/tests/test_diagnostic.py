from copy import deepcopy
from unittest import mock
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.test import TestCase, TransactionTestCase, override_settings
from freezegun import freeze_time

from common.tests.utils import date_after_campaign, date_in_campaign, date_in_campaign_correction
from data.factories import CanteenFactory, DiagnosticFactory, UserFactory
from data.models.definitionlocal import DefinitionLocal
from data.models import Canteen, Sector
from data.models.diagnostic import (
    Diagnostic,
    aberrant_values_query,
    canteen_has_siret_or_siren_unite_legale_query,
    canteen_soft_deleted_during_campaign_query,
    circuit_court_sup_france_query,
    commerce_equitable_sup_bio_query,
    local_sup_france_query,
)
from data.models.diagnostic_teledeclaration_fields import (
    get_teledeclaration_fields_all,
    get_teledeclaration_fields_required,
)
from data.validators import diagnostic as diagnostic_validators
from data.validators import diagnostic_volet_diversification as diagnostic_volet_diversification_validators
from data.validators import diagnostic_volet_gaspillage as diagnostic_volet_gaspillage_validators
from data.validators import diagnostic_volet_information as diagnostic_volet_information_validators
from data.validators import diagnostic_volet_plastique as diagnostic_volet_plastique_validators

year_data = 2024

VALID_DIAGNOSTIC_SIMPLE_2024 = {
    "year": 2024,
    "diagnostic_type": Diagnostic.DiagnosticType.SIMPLE,
    "valeur_totale": 1000,
    "valeur_bio": None,
    "valeur_siqo": None,
    "valeur_externalites_performance": None,
    "valeur_egalim_autres": None,
    "valeur_viandes_volailles": None,
    "valeur_viandes_volailles_egalim": None,
    "valeur_viandes_volailles_france": None,
    "valeur_produits_de_la_mer": None,
    "valeur_produits_de_la_mer_egalim": None,
}

VALID_DIAGNOSTIC_SIMPLE_2025 = {
    "year": 2025,
    "diagnostic_type": Diagnostic.DiagnosticType.SIMPLE,
    "valeur_totale": 1000,
    "valeur_bio": 200,
    "valeur_siqo": 100,
    "valeur_externalites_performance": 100,
    "valeur_egalim_autres": 100,
    "valeur_viandes_volailles": 100,
    "valeur_viandes_volailles_egalim": 50,
    "valeur_viandes_volailles_france": 20,
    "valeur_produits_de_la_mer": 80,
    "valeur_produits_de_la_mer_egalim": 40,
}

VALID_DIAGNOSTIC_SIMPLE_2026 = {
    "year": 2026,
    "diagnostic_type": Diagnostic.DiagnosticType.SIMPLE,
    "nombre_repas_an": 1000,
    "valeur_totale": 1000,
    "valeur_bio": 200,
    "valeur_siqo": 100,
    "valeur_externalites_performance": 100,
    "valeur_egalim_autres": 100,
    "valeur_viandes_volailles": 100,
    "valeur_viandes_volailles_bio": 30,
    "valeur_viandes_volailles_egalim": 50,
    "valeur_viandes_volailles_france": 20,
    "valeur_france": 20,
    "valeur_produits_de_la_mer": 80,
    "valeur_produits_de_la_mer_bio": 30,
    "valeur_produits_de_la_mer_egalim": 40,
}


class DiagnosticModelSaveTest(TransactionTestCase):
    @freeze_time(date_in_campaign(2025))  # TODO: change to 2026
    def test_year_validation(self):
        VALID_DIAGNOSTIC_WITHOUT_YEAR = VALID_DIAGNOSTIC_SIMPLE_2026.copy()
        VALID_DIAGNOSTIC_WITHOUT_YEAR.pop("year")
        # on save
        for VALUE_OK_ON_SAVE in [None, -2000, 0, 1991, "2023", 2024, 2100]:
            with self.subTest(year=VALUE_OK_ON_SAVE):
                diagnostic = DiagnosticFactory(year=VALUE_OK_ON_SAVE, **VALID_DIAGNOSTIC_WITHOUT_YEAR)
                self.assertEqual(diagnostic.year, VALUE_OK_ON_SAVE)
        for VALUE_NOT_OK_ON_SAVE in ["", "  ", "invalid"]:
            with self.subTest(year=VALUE_NOT_OK_ON_SAVE):
                self.assertRaises(
                    ValueError, Diagnostic.objects.create, year=VALUE_NOT_OK_ON_SAVE, **VALID_DIAGNOSTIC_WITHOUT_YEAR
                )
        # on full_clean
        for TUPLE_OK_ON_FULL_CLEAN in [(2025, 2025), ("2026", 2026)]:
            with self.subTest(year=TUPLE_OK_ON_FULL_CLEAN[0]):
                diagnostic = DiagnosticFactory(year=TUPLE_OK_ON_FULL_CLEAN[0], **VALID_DIAGNOSTIC_WITHOUT_YEAR)
                diagnostic.full_clean()
                self.assertEqual(diagnostic.year, TUPLE_OK_ON_FULL_CLEAN[1])
        for VALUE_NOT_OK_ON_FULL_CLEAN in [2024]:
            with self.subTest(year=VALUE_NOT_OK_ON_FULL_CLEAN):
                diagnostic = DiagnosticFactory(year=VALUE_NOT_OK_ON_FULL_CLEAN, **VALID_DIAGNOSTIC_WITHOUT_YEAR)
                self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_after_campaign(2025))
    @override_settings(TELEDECLARATION_YEAR_OVERRIDE=2026)
    def test_year_validation_with_year_override(self):
        """
        The allowed years follow the overridden campaign year (2026 & 2027) instead of the current date (2025 & 2026)
        """
        VALID_DIAGNOSTIC_WITHOUT_YEAR = VALID_DIAGNOSTIC_SIMPLE_2026.copy()
        VALID_DIAGNOSTIC_WITHOUT_YEAR.pop("year")
        diagnostic = DiagnosticFactory(year=2026, **VALID_DIAGNOSTIC_WITHOUT_YEAR)
        diagnostic.full_clean()  # should not raise
        diagnostic = DiagnosticFactory(year=2025, **VALID_DIAGNOSTIC_WITHOUT_YEAR)
        with self.assertRaises(ValidationError) as context:
            diagnostic.full_clean()
        self.assertEqual(
            context.exception.message_dict["year"],
            ["L'année doit être dans l'année de campagne en cours (2026, 2027)."],
        )

    def test_can_edit_status_draft_validation(self):
        # DRAFT diagnostic cannot be edited during the campaign but not after
        with freeze_time(date_in_campaign(2024)):
            diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024)
            self.assertEqual(diagnostic.status, Diagnostic.DiagnosticStatus.DRAFT)
            diagnostic.full_clean()  # should not raise
        with freeze_time(date_in_campaign_correction(2024)):
            self.assertRaises(ValidationError, diagnostic.full_clean)
        with freeze_time(date_after_campaign(2024)):
            self.assertRaises(ValidationError, diagnostic.full_clean)

    def test_can_edit_status_correction_validation(self):
        # CORRECTION diagnostic can be edited during the campaign & correction but not after correction
        with freeze_time(date_in_campaign(2024)):
            diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024)
            diagnostic.teledeclare(applicant=diagnostic.canteen.managers.first(), skip_validations=True)
        with freeze_time(date_in_campaign_correction(2024)):
            diagnostic.cancel()
            self.assertEqual(diagnostic.status, Diagnostic.DiagnosticStatus.CORRECTION)
            diagnostic.full_clean()  # should not raise
        with freeze_time(date_after_campaign(2024)):
            self.assertRaises(ValidationError, diagnostic.full_clean)

    def test_can_edit_status_submitted_validation(self):
        # SUBMITTED diagnostic can be edited during the campaign & correction but not after campaign
        with freeze_time(date_in_campaign(2024)):
            diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024)
            diagnostic.teledeclare(applicant=diagnostic.canteen.managers.first(), skip_validations=True)
            self.assertEqual(diagnostic.status, Diagnostic.DiagnosticStatus.SUBMITTED)
            diagnostic.full_clean()  # should not raise
        with freeze_time(date_in_campaign_correction(2024)):
            diagnostic.full_clean()  # should not raise
        with freeze_time(date_after_campaign(2024)):
            self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_type_validation(self):
        VALID_DIAGNOSTIC_WITHOUT_TYPE = VALID_DIAGNOSTIC_SIMPLE_2025.copy()
        VALID_DIAGNOSTIC_WITHOUT_TYPE.pop("diagnostic_type")
        # on save
        for VALUE_OK_ON_SAVE in [None, "", "  ", "invalid", 123, *Diagnostic.DiagnosticType.values]:
            with self.subTest(diagnostic_type=VALUE_OK_ON_SAVE):
                diagnostic = DiagnosticFactory(diagnostic_type=VALUE_OK_ON_SAVE, **VALID_DIAGNOSTIC_WITHOUT_TYPE)
                self.assertEqual(diagnostic.diagnostic_type, VALUE_OK_ON_SAVE)
        for VALUE_NOT_OK_ON_SAVE in []:
            with self.subTest(diagnostic_type=VALUE_NOT_OK_ON_SAVE):
                self.assertRaises(
                    (ValueError, ValidationError),
                    DiagnosticFactory,
                    diagnostic_type=VALUE_NOT_OK_ON_SAVE,
                    **VALID_DIAGNOSTIC_WITHOUT_TYPE,
                )
        # on full_clean
        for VALUE_OK_ON_FULL_CLEAN in [*Diagnostic.DiagnosticType.values]:
            with self.subTest(diagnostic_type=VALUE_OK_ON_FULL_CLEAN):
                diagnostic = DiagnosticFactory(diagnostic_type=VALUE_OK_ON_FULL_CLEAN, **VALID_DIAGNOSTIC_WITHOUT_TYPE)
                diagnostic.full_clean()
                self.assertEqual(diagnostic.diagnostic_type, VALUE_OK_ON_FULL_CLEAN)
        for VALUE_NOT_OK_ON_FULL_CLEAN in [None, "", 123, "invalid"]:
            with self.subTest(diagnostic_type=VALUE_NOT_OK_ON_FULL_CLEAN):
                diagnostic = DiagnosticFactory(
                    diagnostic_type=VALUE_NOT_OK_ON_FULL_CLEAN, **VALID_DIAGNOSTIC_WITHOUT_TYPE
                )
                self.assertRaises((ValueError, ValidationError), diagnostic.full_clean)

    @freeze_time(date_in_campaign(2023))
    def test_diagnostic_appro_fields_required_before_2024_validation(self):
        # without
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024)
        diagnostic.valeur_totale = None
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # with
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024)
        diagnostic.full_clean()

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_simple_appro_fields_required_after_2025_validation(self):
        # without
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025)
        diagnostic.valeur_totale = None
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # with
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025)
        diagnostic.full_clean()

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_complete_appro_fields_required_after_2025_validation(self):
        VALID_DIAGNOSTIC_COMPLETE_2025 = VALID_DIAGNOSTIC_SIMPLE_2025.copy()
        VALID_DIAGNOSTIC_COMPLETE_2025["diagnostic_type"] = Diagnostic.DiagnosticType.COMPLETE
        # without
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025)
        diagnostic.valeur_totale = None
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # with
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025)
        diagnostic.full_clean()

    @freeze_time(date_in_campaign(2026))
    def test_diagnostic_nombre_repas_an_required_only_once(self):
        # nombre_repas_an is checked both by validate_canteen_fields (CANTEEN_FIELDS) and
        # validate_appro_fields_required (it's also in the TD registry's fields_required) - it
        # should only be flagged once, not twice with the same message
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        diagnostic.nombre_repas_an = None
        diagnostic.save()
        with self.assertRaises(ValidationError) as cm:
            diagnostic.full_clean()
        self.assertEqual(len(cm.exception.message_dict["nombre_repas_an"]), 1)

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_valeur_totale_validation(self):
        # TODO: add tests against each simple field / sum of each label / sum of egalim fields
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE = VALID_DIAGNOSTIC_SIMPLE_2025.copy()
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE.pop("valeur_totale")
        # on save
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE)
        diagnostic.valeur_totale = None
        diagnostic.save()
        for VALEUR_TOTALE_VALUE_OK_ON_SAVE in [-1000, 0, 1000, Decimal("1234.56")]:
            with self.subTest(valeur_totale=VALEUR_TOTALE_VALUE_OK_ON_SAVE):
                diagnostic = DiagnosticFactory(
                    valeur_totale=VALEUR_TOTALE_VALUE_OK_ON_SAVE, **VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE
                )
                self.assertEqual(diagnostic.valeur_totale, VALEUR_TOTALE_VALUE_OK_ON_SAVE)
        for VALEUR_TOTALE_VALUE_NOT_OK_ON_SAVE_VALUEERROR in [""]:
            with self.subTest(valeur_totale=VALEUR_TOTALE_VALUE_NOT_OK_ON_SAVE_VALUEERROR):
                self.assertRaises(
                    (ValueError, ValidationError),
                    DiagnosticFactory,
                    valeur_totale=VALEUR_TOTALE_VALUE_NOT_OK_ON_SAVE_VALUEERROR,
                    **VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE,
                )
        for VALEUR_TOTALE_VALUE_NOT_OK_ON_SAVE_TYPEERROR in ["  ", "invalid"]:
            with self.subTest(valeur_totale=VALEUR_TOTALE_VALUE_NOT_OK_ON_SAVE_TYPEERROR):
                self.assertRaises(
                    (TypeError, ValidationError),
                    DiagnosticFactory,
                    valeur_totale=VALEUR_TOTALE_VALUE_NOT_OK_ON_SAVE_TYPEERROR,
                    **VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE,
                )
        # on full_clean
        for VALEUR_TOTALE_VALUE_OK_ON_FULL_CLEAN in [1000, Decimal("1234.56")]:
            diagnostic = DiagnosticFactory(
                valeur_totale=VALEUR_TOTALE_VALUE_OK_ON_FULL_CLEAN, **VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE
            )
            diagnostic.full_clean()
        for VALEUR_TOTALE_VALUE_NOT_OK_ON_FULL_CLEAN in [None, -1000, 0]:
            with self.subTest(valeur_totale=VALEUR_TOTALE_VALUE_NOT_OK_ON_FULL_CLEAN):
                diagnostic = DiagnosticFactory(
                    valeur_totale=VALEUR_TOTALE_VALUE_NOT_OK_ON_FULL_CLEAN, **VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTALE
                )
                self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_valeur_totale_extra_validation(self):
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTAL_HT = VALID_DIAGNOSTIC_SIMPLE_2025.copy()
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTAL_HT.pop("valeur_totale")
        # should be > the sum of other fields
        self.assertEqual(
            sum(
                VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTAL_HT[k]
                for k in [
                    "valeur_bio",
                    "valeur_siqo",
                    "valeur_externalites_performance",
                    "valeur_egalim_autres",
                ]
            ),
            500,
        )
        for VALUE_NOT_OK in [-100, 0, 100]:
            with self.subTest(valeur_totale=VALUE_NOT_OK):
                diagnostic = DiagnosticFactory(valeur_totale=VALUE_NOT_OK, **VALID_DIAGNOSTIC_WITHOUT_VALEUR_TOTAL_HT)
                self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_valeur_famille(self):
        VALID_DIAGNOSTIC_COMPLETE_2025 = VALID_DIAGNOSTIC_SIMPLE_2025.copy()
        # default: ok
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025)
        self.assertEqual(diagnostic.valeur_viandes_volailles, 100)
        self.assertEqual(diagnostic.family_sum("viandes_volailles"), 0)  # only APPRO_LABELS
        diagnostic.full_clean()  # should not raise
        # 1 valeur_famille_label cannot be > valeur_famille
        diagnostic.valeur_viandes_volailles_bio = 200
        diagnostic.valeur_viandes_volailles_fermier = 50
        diagnostic.save()
        self.assertEqual(diagnostic.valeur_viandes_volailles, 100)
        self.assertEqual(diagnostic.family_sum("viandes_volailles"), 250)  # only APPRO_LABELS
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # even for non-egalim labels
        diagnostic.valeur_viandes_volailles_bio = 10
        diagnostic.valeur_viandes_volailles_fermier = 10
        diagnostic.valeur_viandes_volailles_circuit_court = 200
        diagnostic.save()
        self.assertEqual(diagnostic.valeur_viandes_volailles, 100)
        self.assertEqual(diagnostic.family_sum("viandes_volailles"), 20)  # only APPRO_LABELS
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # sum of valeur_famille_label cannot be > valeur_famille
        diagnostic.valeur_viandes_volailles_bio = 10
        diagnostic.valeur_viandes_volailles_label_rouge = 10
        diagnostic.valeur_viandes_volailles_aocaop_igp_stg = 10
        diagnostic.valeur_viandes_volailles_hve = 10
        diagnostic.valeur_viandes_volailles_peche_durable = 10
        diagnostic.valeur_viandes_volailles_rup = 10
        diagnostic.valeur_viandes_volailles_commerce_equitable = 10
        diagnostic.valeur_viandes_volailles_fermier = 10
        diagnostic.valeur_viandes_volailles_externalites = 10
        diagnostic.valeur_viandes_volailles_performance = 10
        diagnostic.valeur_viandes_volailles_non_egalim = 10
        diagnostic.valeur_viandes_volailles_europe = 10
        diagnostic.valeur_viandes_volailles_france = 10
        diagnostic.valeur_viandes_volailles_circuit_court = 10
        diagnostic.valeur_viandes_volailles_local = 10
        diagnostic.save()
        self.assertEqual(diagnostic.valeur_viandes_volailles, 100)
        self.assertEqual(diagnostic.family_sum("viandes_volailles"), 110)  # only APPRO_LABELS
        self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_valeur_famille_bio(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025)
        # default (None): ok
        self.assertEqual(diagnostic.valeur_viandes_volailles_bio, None)
        self.assertEqual(diagnostic.valeur_viandes_volailles_bio_dont_commerce_equitable, None)
        diagnostic.full_clean()  # should not raise
        # filled: ok
        diagnostic.valeur_viandes_volailles_bio = 50
        diagnostic.valeur_viandes_volailles_bio_dont_commerce_equitable = 10
        diagnostic.save()
        diagnostic.full_clean()  # should not raise
        # bio_dont_commerce_equitable cannot be > bio
        diagnostic.valeur_viandes_volailles_bio_dont_commerce_equitable = 60
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2026))
    def test_diagnostic_valeur_label(self):
        VALID_DIAGNOSTIC_COMPLETE_2026 = VALID_DIAGNOSTIC_SIMPLE_2026.copy()
        # default: ok
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2026)
        self.assertEqual(diagnostic.valeur_bio, 200)
        self.assertEqual(diagnostic.label_sum("bio"), 60)
        # 1 valeur_famille_label cannot be > valeur_label
        diagnostic.valeur_viandes_volailles_bio = 200
        diagnostic.save()
        self.assertEqual(diagnostic.valeur_bio, 200)
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # sum of valeur_famille_label cannot be > valeur_label
        diagnostic.valeur_viandes_volailles_bio = 30
        diagnostic.valeur_fruits_et_legumes = 150
        diagnostic.valeur_fruits_et_legumes_bio = 150
        diagnostic.save()
        self.assertEqual(diagnostic.valeur_bio, 200)
        self.assertEqual(diagnostic.label_sum("bio"), 210)
        self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2026))
    def test_diagnostic_valeur_origine_europe(self):
        """
        Same rules as test_diagnostic_valeur_label, but for an origine label (europe) instead of
        an APPRO_LABELS_EGALIM one — both are validated by validate_valeur_label, via APPRO_LABELS_ALL.
        """
        VALID_DIAGNOSTIC_COMPLETE_2026 = VALID_DIAGNOSTIC_SIMPLE_2026.copy()
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2026, valeur_europe=100)
        diagnostic.full_clean()  # should not raise
        # 1 valeur_famille_europe cannot be > valeur_europe
        diagnostic.valeur_viandes_volailles_europe = 200
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # sum of valeur_famille_europe cannot be > valeur_europe
        diagnostic.valeur_viandes_volailles_europe = 30
        diagnostic.valeur_fruits_et_legumes = 150
        diagnostic.valeur_fruits_et_legumes_europe = 150
        diagnostic.save()
        self.assertEqual(diagnostic.label_sum("europe"), 180)
        self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2026))
    def test_diagnostic_valeur_origine_required_if_family_filled(self):
        # since 2026, valeur_europe (& france/circuit_court/local) becomes mandatory as soon as a
        # valeur_famille_europe is filled (unlike valeur_bio, it isn't auto-populated from the
        # family breakdown, so it can't just default to 0)
        diagnostic = DiagnosticFactory(
            **VALID_DIAGNOSTIC_SIMPLE_2026, valeur_viandes_volailles_europe=30, valeur_europe=None
        )
        self.assertRaises(ValidationError, diagnostic.full_clean)
        diagnostic.valeur_europe = 30
        diagnostic.full_clean()  # should not raise anymore
        # no valeur_famille_europe filled: valeur_europe stays optional
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026, valeur_europe=None)
        diagnostic.full_clean()  # should not raise

    @freeze_time(date_in_campaign(2026))
    def test_diagnostic_valeur_famille_required_if_sub_filled(self):
        # since 2026, valeur_<famille> becomes mandatory as soon as an origin sub-field is filled
        # for that family, even when valeur_<famille> itself is optional (true for every family
        # except valeur_viandes_volailles, which is already required)
        diagnostic = DiagnosticFactory(
            **VALID_DIAGNOSTIC_SIMPLE_2026,
            valeur_charcuterie_europe=10,
            valeur_charcuterie=None,
            valeur_europe=10,  # also required by validate_valeur_label_origine_circuit_court_local
        )
        self.assertRaises(ValidationError, diagnostic.full_clean)
        diagnostic.valeur_charcuterie = 10
        diagnostic.full_clean()  # should not raise anymore
        # same rule, triggered by the egalim sub-field this time
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        diagnostic.valeur_produits_de_la_mer = None
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)
        diagnostic.valeur_produits_de_la_mer = 80
        diagnostic.full_clean()  # should not raise anymore
        # no sub-field filled: valeur_charcuterie stays optional
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026, valeur_charcuterie=None)
        diagnostic.full_clean()  # should not raise
        # same rule, triggered by bio_dont_commerce_equitable, excluded from family_sum since it's
        # a subset of bio rather than its own category
        diagnostic = DiagnosticFactory(
            **VALID_DIAGNOSTIC_SIMPLE_2026,
            valeur_charcuterie_bio_dont_commerce_equitable=10,
            valeur_charcuterie=None,
        )
        self.assertRaises(ValidationError, diagnostic.full_clean)
        diagnostic.valeur_charcuterie = 10
        diagnostic.full_clean()  # should not raise anymore

    @freeze_time(date_in_campaign(2026))
    def test_teledeclare_clears_appro_fields_not_matching_diagnostic_type(self):
        # since 2026, fields that don't belong to this diagnostic's type must be cleared before
        # teledeclaring (not before, so a manager can freely switch type while filling it out)
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        # COMPLETE-only fields, stray on a SIMPLE diagnostic
        self.assertEqual(diagnostic.valeur_viandes_volailles_bio, 30)
        self.assertEqual(diagnostic.valeur_produits_de_la_mer_bio, 30)
        diagnostic.teledeclare(applicant=diagnostic.canteen.managers.first(), skip_validations=True)
        self.assertIsNone(diagnostic.valeur_viandes_volailles_bio)
        self.assertIsNone(diagnostic.valeur_produits_de_la_mer_bio)
        # SIMPLIFIED_DIAGNOSTIC_FIELDS stay, regardless of type
        self.assertEqual(diagnostic.valeur_viandes_volailles_egalim, 50)
        # fields that do belong to SIMPLE stay too
        self.assertEqual(diagnostic.valeur_bio, 200)
        self.assertEqual(diagnostic.valeur_totale, 1000)

    @freeze_time(date_in_campaign(2026))
    def test_teledeclare_does_not_clear_appro_fields_if_an_earlier_check_raises(self):
        # clearing must happen after every check that can raise, otherwise a failed teledeclare()
        # call would still leave the instance mutated (with nothing actually saved)
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        diagnostic.teledeclare(applicant=diagnostic.canteen.managers.first(), skip_validations=True)
        diagnostic.valeur_viandes_volailles_bio = 30  # simulate a stray field again
        diagnostic.save(skip_validations=True)  # appro fields shouldn't be edited once teledeclared
        with self.assertRaises(ValidationError):
            # is_teledeclared check raises before reaching the clear() call
            diagnostic.teledeclare(applicant=diagnostic.canteen.managers.first())
        self.assertEqual(diagnostic.valeur_viandes_volailles_bio, 30)

    @freeze_time(date_in_campaign(2026))
    def test_clear_appro_fields_not_matching_diagnostic_type_noop_if_type_empty_or_invalid(self):
        # nothing to clear against if the type isn't a real, known value
        for diagnostic_type in [None, ""]:
            with self.subTest(diagnostic_type=diagnostic_type):
                diagnostic = DiagnosticFactory(**{**VALID_DIAGNOSTIC_SIMPLE_2026, "diagnostic_type": diagnostic_type})
                diagnostic.clear_appro_fields_not_matching_diagnostic_type()
                self.assertEqual(diagnostic.valeur_viandes_volailles_bio, 30)
                self.assertEqual(diagnostic.valeur_bio, 200)
        # defensive guard against a bogus value (shouldn't happen via normal use, since
        # diagnostic_type's choices are already enforced by the serializer & model field)
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        diagnostic.diagnostic_type = "NOT_A_REAL_TYPE"
        diagnostic.clear_appro_fields_not_matching_diagnostic_type()
        self.assertEqual(diagnostic.valeur_viandes_volailles_bio, 30)

    @freeze_time(date_in_campaign(2026))
    def test_diagnostic_valeur_bio_dont_commerce_equitable(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        # default (None): ok
        self.assertEqual(diagnostic.valeur_bio, 200)
        self.assertEqual(diagnostic.valeur_bio_dont_commerce_equitable, None)
        diagnostic.full_clean()  # should not raise
        # filled: ok
        diagnostic.valeur_bio_dont_commerce_equitable = 10
        diagnostic.save()
        diagnostic.full_clean()  # should not raise
        # bio_dont_commerce_equitable cannot be > bio
        diagnostic.valeur_bio_dont_commerce_equitable = 210
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2026))
    def test_diagnostic_valeur_egalim_autres_dont_commerce_equitable(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        # default (None): ok
        self.assertEqual(diagnostic.valeur_egalim_autres, 100)
        self.assertEqual(diagnostic.valeur_egalim_autres_dont_commerce_equitable, None)
        diagnostic.full_clean()  # should not raise
        # filled: ok
        diagnostic.valeur_egalim_autres_dont_commerce_equitable = 10
        diagnostic.save()
        diagnostic.full_clean()  # should not raise
        # egalim_autres_dont_commerce_equitable cannot be > egalim_autres
        diagnostic.valeur_egalim_autres_dont_commerce_equitable = 110
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_valeur_viandes_volailles_validation(self):
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_VIANDES_VOLAILLES = VALID_DIAGNOSTIC_SIMPLE_2025.copy()
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_VIANDES_VOLAILLES.pop("valeur_viandes_volailles")
        # should be >= valeur_viandes_volailles_egalim
        self.assertEqual(VALID_DIAGNOSTIC_WITHOUT_VALEUR_VIANDES_VOLAILLES["valeur_viandes_volailles_egalim"], 50)
        for VALUE_NOT_OK in [-100, 0, 49]:
            with self.subTest(valeur_viandes_volailles=VALUE_NOT_OK):
                diagnostic = DiagnosticFactory(
                    valeur_viandes_volailles=VALUE_NOT_OK, **VALID_DIAGNOSTIC_WITHOUT_VALEUR_VIANDES_VOLAILLES
                )
                self.assertRaises(ValidationError, diagnostic.full_clean)
        # should be >= valeur_viandes_volailles_france
        self.assertEqual(VALID_DIAGNOSTIC_WITHOUT_VALEUR_VIANDES_VOLAILLES["valeur_viandes_volailles_france"], 20)
        for VALUE_NOT_OK in [-100, 0, 19]:
            with self.subTest(valeur_viandes_volailles=VALUE_NOT_OK):
                diagnostic = DiagnosticFactory(
                    valeur_viandes_volailles=VALUE_NOT_OK, **VALID_DIAGNOSTIC_WITHOUT_VALEUR_VIANDES_VOLAILLES
                )
                self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2025))
    def test_diagnostic_valeur_produits_de_la_mer_validation(self):
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_PRODUITS_DE_LA_MER = VALID_DIAGNOSTIC_SIMPLE_2025.copy()
        VALID_DIAGNOSTIC_WITHOUT_VALEUR_PRODUITS_DE_LA_MER.pop("valeur_produits_de_la_mer")
        # should be >= valeur_produits_de_la_mer_egalim
        self.assertEqual(VALID_DIAGNOSTIC_WITHOUT_VALEUR_PRODUITS_DE_LA_MER["valeur_produits_de_la_mer_egalim"], 40)
        for VALUE_NOT_OK in [-100, 0, 39]:
            with self.subTest(valeur_produits_de_la_mer=VALUE_NOT_OK):
                diagnostic = DiagnosticFactory(
                    valeur_produits_de_la_mer=VALUE_NOT_OK, **VALID_DIAGNOSTIC_WITHOUT_VALEUR_PRODUITS_DE_LA_MER
                )
                self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2026))  # definition_local only matters since 2026
    def test_definition_local_validation(self):
        """
        - field is optional
        """
        for TUPLE_OK in [(None, None), ("", ""), *((key, key) for key in DefinitionLocal.values)]:
            with self.subTest(definition_local=TUPLE_OK[0]):
                diagnostic = DiagnosticFactory(year=2026, definition_local=TUPLE_OK[0])
                self.assertEqual(diagnostic.definition_local, TUPLE_OK[1])
        for VALUE_NOT_OK in ["  ", 123, "invalid", "123"]:
            with self.subTest(definition_local=VALUE_NOT_OK):
                diagnostic = DiagnosticFactory(year=2026, definition_local=VALUE_NOT_OK)
                self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2026))  # definition_local only matters since 2026
    def test_definition_local_km_validation(self):
        """
        - field is optional
        - field is only relevant when definition_local is "KM"
        """
        # definition_local is "KM": definition_local_km becomes mandatory
        diagnostic = DiagnosticFactory(year=2026, definition_local=DefinitionLocal.KM, definition_local_km=None)
        self.assertRaises(ValidationError, diagnostic.full_clean)
        for TUPLE_OK in [(0, 0), (1, 1), (100, 100), ("200", 200), (Decimal("123.45"), 123)]:
            with self.subTest(definition_local=DefinitionLocal.KM, definition_local_km=TUPLE_OK[0]):
                diagnostic = DiagnosticFactory(
                    year=2026,
                    definition_local=DefinitionLocal.KM,
                    definition_local_km=TUPLE_OK[0],
                )
                diagnostic.full_clean()
                self.assertEqual(diagnostic.definition_local_km, TUPLE_OK[1])
        for VALUE_NOT_OK in ["", "  ", "invalid", "123.45"]:
            with self.subTest(definition_local=DefinitionLocal.KM, definition_local_km=VALUE_NOT_OK):
                self.assertRaises(
                    (ValueError, ValidationError),
                    DiagnosticFactory,
                    year=2026,
                    definition_local=DefinitionLocal.KM,
                    definition_local_km=VALUE_NOT_OK,
                )
        for VALUE_NOT_OK in [-1, -100]:
            with self.subTest(definition_local=DefinitionLocal.KM, definition_local_km=VALUE_NOT_OK):
                self.assertRaises(
                    IntegrityError,
                    DiagnosticFactory,
                    year=2026,
                    definition_local=DefinitionLocal.KM,
                    definition_local_km=VALUE_NOT_OK,
                )
        # definition_local is not "KM"
        for VALUE_NOT_OK in [0, 1, 100, "200", Decimal("123.45")]:
            with self.subTest(
                definition_local=DefinitionLocal.PAT,
                definition_local_km=VALUE_NOT_OK,
            ):
                diagnostic = DiagnosticFactory(
                    year=2026,
                    definition_local=DefinitionLocal.PAT,
                    definition_local_km=VALUE_NOT_OK,
                )
                self.assertRaises(ValidationError, diagnostic.full_clean)

    @freeze_time(date_in_campaign(2025))
    def test_definition_local_required_before_2026_validation(self):
        # before 2026, definition_local is not required even if a "_local" appro field is filled
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025, valeur_local=100, definition_local=None)
        diagnostic.full_clean()  # should not raise

    @freeze_time(date_in_campaign(2026))
    def test_definition_local_required_after_2026_validation(self):
        # since 2026, definition_local is required as soon as a "_local" appro field is filled
        # NOTE: the "_local" value must stay <= the corresponding family value (see validate_valeur_famille),
        # so only families with an explicit value in VALID_DIAGNOSTIC_SIMPLE_2026 are used here
        for LOCAL_FIELD in ["valeur_local", "valeur_viandes_volailles_local", "valeur_produits_de_la_mer_local"]:
            with self.subTest(local_field=LOCAL_FIELD):
                # valeur_local is itself required as soon as a per-family "_local" field is filled
                # (see validate_valeur_label), so it must be set too when LOCAL_FIELD is per-family
                extra_fields = {LOCAL_FIELD: 50}
                if LOCAL_FIELD != "valeur_local":
                    extra_fields["valeur_local"] = 50
                diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026, **extra_fields, definition_local=None)
                self.assertRaises(ValidationError, diagnostic.full_clean)
                diagnostic.definition_local = DefinitionLocal.PAT
                diagnostic.full_clean()  # should not raise anymore
        # no "_local" appro field filled: definition_local stays optional
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026, definition_local=None)
        diagnostic.full_clean()  # should not raise


class DiagnosticModelSavePopulateTest(TransactionTestCase):
    def test_diagnostic_complete_populate_simplified_diagnostic_values(self):
        VALID_DIAGNOSTIC_COMPLETE_2025 = {
            **VALID_DIAGNOSTIC_SIMPLE_2025,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
            "valeur_viandes_volailles_label_rouge": 20,
            "valeur_viandes_volailles_aocaop_igp_stg": 30,
        }
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.label_sum("label_rouge"), 20)
        self.assertEqual(diagnostic.label_sum("aocaop_igp_stg"), 30)
        self.assertEqual(diagnostic.label_group_sum("siqo"), 50)
        self.assertEqual(diagnostic.valeur_siqo, 20 + 30)  # populated

    def test_diagnostic_complete_populate_aggregated_values(self):
        VALID_DIAGNOSTIC_COMPLETE_2025 = {
            **VALID_DIAGNOSTIC_SIMPLE_2025,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
            "valeur_viandes_volailles_label_rouge": 20,
            "valeur_viandes_volailles_aocaop_igp_stg": 30,
        }
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.label_group_sum("siqo"), 50)
        self.assertEqual(diagnostic.valeur_siqo_agg, 50)  # populated

    def test_diagnostic_simple_populate_stats_values(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025)
        diagnostic.refresh_from_db()
        # relative to valeur_totale (1000)
        self.assertEqual(diagnostic.pourcentage_bio, 20)
        self.assertEqual(diagnostic.pourcentage_siqo, 10)
        self.assertEqual(diagnostic.pourcentage_externalites_performance, 10)
        self.assertEqual(diagnostic.pourcentage_egalim_autres, 10)
        self.assertEqual(diagnostic.pourcentage_egalim, 20 + 30)
        self.assertEqual(diagnostic.pourcentage_egalim_hors_bio, 30)
        # relative to the family total
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_egalim, 50)  # 50 / 100
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_france, 20)  # 20 / 100
        self.assertEqual(diagnostic.pourcentage_produits_de_la_mer_egalim, 50)  # 40 / 80
        self.assertIsNone(diagnostic.pourcentage_produits_de_la_mer_france, 25)  # 20 / 80
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_produits_de_la_mer_egalim, 50)  # (50 + 40) / 180
        # origine (new in 2026)
        self.assertIsNone(diagnostic.pourcentage_europe)
        self.assertIsNone(diagnostic.pourcentage_france)
        self.assertIsNone(diagnostic.pourcentage_circuit_court)
        self.assertIsNone(diagnostic.pourcentage_local)
        # objectifs egalim
        self.assertTrue(diagnostic.objectifs_egalim_atteints)

        # if valeur_totale is emptied, then set some fields back to None
        diagnostic.valeur_totale = None
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertIsNone(diagnostic.pourcentage_bio)
        self.assertIsNone(diagnostic.pourcentage_siqo)
        self.assertIsNone(diagnostic.pourcentage_externalites_performance)
        self.assertIsNone(diagnostic.pourcentage_egalim_autres)
        self.assertIsNone(diagnostic.pourcentage_egalim)
        self.assertIsNone(diagnostic.pourcentage_egalim_hors_bio)
        self.assertIsNotNone(diagnostic.pourcentage_viandes_volailles_egalim)
        self.assertIsNotNone(diagnostic.pourcentage_viandes_volailles_france)
        self.assertIsNotNone(diagnostic.pourcentage_produits_de_la_mer_egalim)
        self.assertIsNone(diagnostic.pourcentage_produits_de_la_mer_france)
        self.assertIsNotNone(diagnostic.pourcentage_viandes_volailles_produits_de_la_mer_egalim)
        self.assertIsNone(diagnostic.objectifs_egalim_atteints)

    def test_diagnostic_populate_stats_values_with_family_total_zero(self):
        diagnostic = DiagnosticFactory(
            **{
                **VALID_DIAGNOSTIC_SIMPLE_2025,
                "valeur_viandes_volailles": 0,
                "valeur_viandes_volailles_egalim": 0,
                "valeur_viandes_volailles_france": 0,
                "valeur_produits_de_la_mer": 0,
                "valeur_produits_de_la_mer_egalim": 0,
            }
        )
        diagnostic.refresh_from_db()
        # 0 / 0: 0 (instead of None)
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_egalim, 0)
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_france, 0)
        self.assertEqual(diagnostic.pourcentage_produits_de_la_mer_egalim, 0)
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_produits_de_la_mer_egalim, 0)

        # if the family totals are emptied, then set the fields back to None
        for field_name in [
            "valeur_viandes_volailles",
            "valeur_viandes_volailles_egalim",
            "valeur_viandes_volailles_france",
            "valeur_produits_de_la_mer",
            "valeur_produits_de_la_mer_egalim",
        ]:
            setattr(diagnostic, field_name, None)
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertIsNone(diagnostic.pourcentage_viandes_volailles_egalim)
        self.assertIsNone(diagnostic.pourcentage_viandes_volailles_france)
        self.assertIsNone(diagnostic.pourcentage_produits_de_la_mer_egalim)
        self.assertIsNone(diagnostic.pourcentage_viandes_volailles_produits_de_la_mer_egalim)

    def test_diagnostic_complete_populate_stats_values(self):
        VALID_DIAGNOSTIC_COMPLETE_2025 = {
            **VALID_DIAGNOSTIC_SIMPLE_2025,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
            "valeur_viandes_volailles_bio": 20,
            "valeur_viandes_volailles_label_rouge": 20,
            "valeur_viandes_volailles_aocaop_igp_stg": 30,
            "valeur_produits_de_la_mer_france": 20,
        }
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.pourcentage_bio, 2)  # valeur_bio was recalculated
        self.assertEqual(diagnostic.pourcentage_siqo, 2 + 3)
        self.assertEqual(diagnostic.pourcentage_externalites_performance, 0)
        self.assertEqual(diagnostic.pourcentage_egalim_autres, 0)
        self.assertEqual(diagnostic.pourcentage_egalim, 2 + 5)
        self.assertEqual(diagnostic.pourcentage_egalim_hors_bio, 5)
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_egalim, 70)  # (20 + 20 + 30) / 100
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_france, 20)
        self.assertEqual(diagnostic.pourcentage_produits_de_la_mer_egalim, 0)
        self.assertEqual(diagnostic.pourcentage_produits_de_la_mer_france, 25)  # 20 / 80
        self.assertEqual(
            diagnostic.pourcentage_viandes_volailles_produits_de_la_mer_egalim, Decimal("38.89")
        )  # (70 + 0) / 180
        self.assertFalse(diagnostic.objectifs_egalim_atteints)


class DiagnosticModelSaveTeledeclaredTest(TransactionTestCase):
    def test_computed_fields_populated_on_teledeclared_diagnostic_creation(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025, status=Diagnostic.DiagnosticStatus.SUBMITTED)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.pourcentage_bio, 20)
        self.assertTrue(diagnostic.is_filled)

    def test_computed_fields_frozen_on_teledeclared_diagnostic_update(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025, status=Diagnostic.DiagnosticStatus.SUBMITTED)
        diagnostic.refresh_from_db()
        self.assertTrue(diagnostic.is_teledeclared_already)

        diagnostic.valeur_bio = 500
        diagnostic.valeur_totale = None
        diagnostic.save(skip_validations=True)  # appro fields shouldn't be edited once teledeclared
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_bio, 500)  # saved
        self.assertEqual(diagnostic.pourcentage_bio, 20)  # not recomputed
        self.assertTrue(diagnostic.objectifs_egalim_atteints)  # not recomputed
        self.assertTrue(diagnostic.is_filled)  # not recomputed

    def test_computed_fields_populated_on_teledeclare(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025, status=Diagnostic.DiagnosticStatus.DRAFT)
        diagnostic.refresh_from_db()
        self.assertFalse(diagnostic.is_teledeclared_already)

        diagnostic.valeur_bio = 500
        diagnostic.teledeclare(applicant=UserFactory(), skip_validations=True)
        diagnostic.refresh_from_db()
        self.assertTrue(diagnostic.is_teledeclared_already)
        self.assertEqual(diagnostic.pourcentage_bio, 50)  # recomputed

    def test_computed_fields_populated_when_status_changes_from_submitted(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025, status=Diagnostic.DiagnosticStatus.SUBMITTED)
        diagnostic.refresh_from_db()

        # e.g. cancel()
        diagnostic.status = Diagnostic.DiagnosticStatus.DRAFT
        diagnostic.valeur_bio = 500
        self.assertFalse(diagnostic.is_teledeclared_already)
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.pourcentage_bio, 50)  # recomputed

    def test_computed_fields_populated_on_teledeclared_diagnostic_copy(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025, status=Diagnostic.DiagnosticStatus.SUBMITTED)
        diagnostic.refresh_from_db()

        # e.g. teledeclaration_generate_1td1site
        diagnostic_copy = deepcopy(diagnostic)
        diagnostic_copy.pk = None
        diagnostic_copy.canteen = CanteenFactory()
        diagnostic_copy.valeur_bio = 500
        self.assertFalse(diagnostic_copy.is_teledeclared_already)
        diagnostic_copy.save()
        diagnostic_copy.refresh_from_db()
        self.assertEqual(diagnostic_copy.pourcentage_bio, 50)  # recomputed


class DiagnosticModelSaveSubmittedUpdateTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.diagnostic = DiagnosticFactory(
            **VALID_DIAGNOSTIC_SIMPLE_2024,
            plan_gaspillage_en_place=False,
            status=Diagnostic.DiagnosticStatus.SUBMITTED,
        )

    @freeze_time(date_in_campaign(2024))
    def test_editable_volet_fields_can_be_updated_during_the_teledeclaration_campaign(self):
        self.diagnostic.plan_gaspillage_en_place = True  # GASPILLAGE
        self.diagnostic.menu_vegetarien_frequence = Diagnostic.MenuVegetarienFrequence.QUOTIDIEN  # DIVERSIFICATION
        self.diagnostic.plastique_contenant_cuisson_remplace = True  # PLASTIQUE
        self.diagnostic.information_qualite_nutritionnelle = True  # INFORMATION
        self.diagnostic.tunnel_waste = "complet"
        self.diagnostic.save()
        self.diagnostic.refresh_from_db()
        self.assertTrue(self.diagnostic.plan_gaspillage_en_place)
        self.assertEqual(self.diagnostic.menu_vegetarien_frequence, Diagnostic.MenuVegetarienFrequence.QUOTIDIEN)
        self.assertTrue(self.diagnostic.plastique_contenant_cuisson_remplace)
        self.assertTrue(self.diagnostic.information_qualite_nutritionnelle)
        self.assertEqual(self.diagnostic.tunnel_waste, "complet")
        self.assertTrue(self.diagnostic.is_teledeclared)  # unchanged

    @freeze_time(date_in_campaign_correction(2024))
    def test_editable_volet_fields_can_be_updated_during_the_correction_campaign(self):
        self.diagnostic.plan_gaspillage_en_place = True
        self.diagnostic.save()
        self.diagnostic.refresh_from_db()
        self.assertTrue(self.diagnostic.plan_gaspillage_en_place)

    @freeze_time(date_in_campaign(2024))
    def test_locked_fields_cannot_be_updated(self):
        for field_name, value in [
            ("valeur_bio", 500),  # APPROVISIONNEMENT
            ("diagnostic_type", Diagnostic.DiagnosticType.COMPLETE),
            ("central_kitchen_diagnostic_mode", Diagnostic.CentralKitchenDiagnosticMode.APPRO),
            ("year", 2025),
            ("tunnel_appro", "complet"),
        ]:
            with self.subTest(field_name=field_name):
                diagnostic = Diagnostic.objects.get(pk=self.diagnostic.pk)
                setattr(diagnostic, field_name, value)
                diagnostic.plan_gaspillage_en_place = True  # editable field changed in the same save: rejected too
                with self.assertRaises(ValidationError) as context:
                    diagnostic.save()
                self.assertEqual(list(context.exception.message_dict.keys()), [field_name])
                diagnostic.refresh_from_db()
                self.assertNotEqual(getattr(diagnostic, field_name), value)
                self.assertFalse(diagnostic.plan_gaspillage_en_place)

    @freeze_time(date_after_campaign(2024))
    def test_editable_volet_fields_cannot_be_updated_outside_of_the_campaign(self):
        self.diagnostic.plan_gaspillage_en_place = True
        with self.assertRaisesMessage(ValidationError, "hors de la période de la campagne"):
            self.diagnostic.save()
        self.diagnostic.refresh_from_db()
        self.assertFalse(self.diagnostic.plan_gaspillage_en_place)

    @freeze_time(date_in_campaign(2023))  # campaign of another year
    def test_editable_volet_fields_cannot_be_updated_during_another_year_campaign(self):
        self.diagnostic.plan_gaspillage_en_place = True
        with self.assertRaisesMessage(ValidationError, "pas dans la bonne année de télédéclaration"):
            self.diagnostic.save()

    @freeze_time(date_after_campaign(2024))
    def test_save_without_changes_outside_of_the_campaign(self):
        self.diagnostic.save()  # no error

    @freeze_time(date_after_campaign(2024))
    def test_skip_validations(self):
        self.diagnostic.valeur_bio = 500
        self.diagnostic.plan_gaspillage_en_place = True
        self.diagnostic.save(skip_validations=True)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.valeur_bio, 500)
        self.assertTrue(self.diagnostic.plan_gaspillage_en_place)

    @freeze_time(date_in_campaign(2024))
    def test_cancel_is_not_impacted(self):
        self.diagnostic.cancel()  # status changes: not an update of a teledeclared diagnostic
        self.diagnostic.refresh_from_db()
        self.assertFalse(self.diagnostic.is_teledeclared)


@freeze_time(date_in_campaign(2023))
class Diagnostic2024ModelSaveTest(TransactionTestCase):
    def test_diagnostic_simple_2024_valid(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024)
        diagnostic.full_clean()

    def test_diagnostic_simple_2024_valid_without_valeur_bio(self):
        # valeur_bio is optional
        VALID_DIAGNOSTIC_SIMPLE_2024_WITHOUT_VALEUR_BIO = {**VALID_DIAGNOSTIC_SIMPLE_2024, "valeur_bio": None}
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024_WITHOUT_VALEUR_BIO)
        diagnostic.full_clean()

    def test_diagnostic_simple_2024_not_valid_without_valeur_totale(self):
        # valeur_totale is required
        VALID_DIAGNOSTIC_SIMPLE_2024_WITHOUT_VALEUR_TOTALE = {**VALID_DIAGNOSTIC_SIMPLE_2024, "valeur_totale": None}
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2024_WITHOUT_VALEUR_TOTALE)
        self.assertRaises(ValidationError, diagnostic.full_clean)

    def test_diagnostic_complete_2024_valid(self):
        VALID_DIAGNOSTIC_COMPLETE_2024 = {
            **VALID_DIAGNOSTIC_SIMPLE_2024,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
        }
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2024)
        diagnostic.full_clean()


@freeze_time(date_in_campaign(2025))
class Diagnostic2025ModelSaveTest(TransactionTestCase):
    def test_diagnostic_simple_2025_valid(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025)
        diagnostic.full_clean()

    def test_diagnostic_simple_2025_not_valid_without_appro_fields(self):
        # valeur_bio is required
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025)
        diagnostic.valeur_bio = None
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)
        # valeur_totale is required
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2025)
        diagnostic.valeur_totale = None
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)

    def test_diagnostic_complete_2025_valid(self):
        # valid because DiagnosticFactory sets default values
        VALID_DIAGNOSTIC_COMPLETE_2025 = {
            **VALID_DIAGNOSTIC_SIMPLE_2025,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
        }
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025)
        diagnostic.full_clean()

    def test_diagnostic_complete_2025_not_valid_without_appro_fields(self):
        # valeur_produits_de_la_mer is required
        VALID_DIAGNOSTIC_COMPLETE_2025_WITHOUT_VALEUR_PRODUITS_DE_LA_MER = {
            **VALID_DIAGNOSTIC_SIMPLE_2025,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
            "valeur_produits_de_la_mer": None,  # will be overridden by DiagnosticFactory
        }
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_COMPLETE_2025_WITHOUT_VALEUR_PRODUITS_DE_LA_MER)
        diagnostic.valeur_produits_de_la_mer = None
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)


class Diagnostic2026ModelSaveTest(TransactionTestCase):
    def test_diagnostic_2026_without_type_is_not_populated_with_zero(self):
        diagnostic = Diagnostic.objects.create(year=2026)  # DiagnosticFactory would fill the required fields
        self.assertIsNone(diagnostic.diagnostic_type)
        self.assertIsNone(diagnostic.valeur_totale)
        self.assertIsNone(diagnostic.valeur_bio)  # not populated
        self.assertIsNone(diagnostic.valeur_siqo)  # not populated

    def test_diagnostic_2026_simple_required_fields_are_populated_with_zero(self):
        diagnostic = Diagnostic.objects.create(
            year=2026, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE, valeur_siqo=10
        )
        self.assertIsNone(diagnostic.valeur_totale)  # not populated (not covered)
        self.assertEqual(diagnostic.valeur_bio, 0)  # populated
        self.assertEqual(diagnostic.valeur_siqo, 10)  # not overriden
        self.assertIsNone(diagnostic.valeur_viandes_volailles_igp)  # not populated (not required)
        self.assertIsNone(diagnostic.nombre_repas_an)  # not populated (not covered)

    def test_diagnostic_2026_complete_required_fields_are_populated_with_zero(self):
        diagnostic = Diagnostic.objects.create(
            year=2026, diagnostic_type=Diagnostic.DiagnosticType.COMPLETE, valeur_viandes_volailles_bio=10
        )
        self.assertIsNone(diagnostic.valeur_totale)  # not populated (not covered)
        self.assertEqual(diagnostic.valeur_viandes_volailles, 0)  # populated
        self.assertEqual(diagnostic.valeur_viandes_volailles_bio, 10)  # not overriden
        self.assertEqual(diagnostic.valeur_viandes_volailles_igp, 0)  # populated
        self.assertIsNone(diagnostic.valeur_viandes_volailles_france)  # not populated (not required)
        self.assertIsNone(diagnostic.nombre_repas_an)  # not populated (not covered)

    def test_diagnostic_2026_simple_populate_origine_stats_values(self):
        diagnostic = DiagnosticFactory(
            **{
                **VALID_DIAGNOSTIC_SIMPLE_2026,
                "valeur_europe": 100,
                "valeur_france": 300,
                "valeur_circuit_court": 50,
                "valeur_local": 80,
                "valeur_fruits_et_legumes": 200,
                "valeur_fruits_et_legumes_europe": 20,
                "valeur_fruits_et_legumes_france": 100,
                "valeur_fruits_et_legumes_circuit_court": 30,
                "valeur_fruits_et_legumes_local": 50,
            }
        )
        diagnostic.refresh_from_db()
        # relative to valeur_totale (1000)
        self.assertEqual(diagnostic.pourcentage_europe, 10)
        self.assertEqual(diagnostic.pourcentage_france, 30)
        self.assertEqual(diagnostic.pourcentage_circuit_court, 5)
        self.assertEqual(diagnostic.pourcentage_local, 8)
        # relative to the family total
        self.assertEqual(diagnostic.pourcentage_fruits_et_legumes_europe, 10)  # 20 / 200
        self.assertEqual(diagnostic.pourcentage_fruits_et_legumes_france, 50)  # 100 / 200
        self.assertEqual(diagnostic.pourcentage_fruits_et_legumes_circuit_court, 15)  # 30 / 200
        self.assertEqual(diagnostic.pourcentage_fruits_et_legumes_local, 25)  # 50 / 200
        self.assertEqual(diagnostic.pourcentage_viandes_volailles_france, 20)  # 20 / 100
        self.assertIsNone(diagnostic.pourcentage_viandes_volailles_europe)  # not filled
        self.assertIsNone(diagnostic.pourcentage_charcuterie_france)  # no family total

        # if valeur_totale is emptied, then set the fields back to None
        diagnostic.valeur_totale = None
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertIsNone(diagnostic.pourcentage_europe)
        self.assertIsNone(diagnostic.pourcentage_france)
        self.assertIsNone(diagnostic.pourcentage_circuit_court)
        self.assertIsNone(diagnostic.pourcentage_local)


class DiagnosticGroupeSatellitesNombreRepasAnListSyncTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_1 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe, yearly_meal_count=1100
        )
        cls.canteen_satellite_2 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe, yearly_meal_count=1200
        )
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)

    def test_creation_prefills_the_satellites_with_their_yearly_meal_count(self):
        diagnostic = DiagnosticFactory(canteen=self.canteen_groupe, year=2026)
        self.assertEqual(
            diagnostic.satellites_nombre_repas_an_list,
            [
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1100},
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": 1200},
            ],
        )

    def test_creation_prefills_with_empty_value_if_no_yearly_meal_count(self):
        canteen_satellite_3 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=self.canteen_groupe
        )
        Canteen.objects.filter(id=canteen_satellite_3.id).update(yearly_meal_count=None)  # skip validation
        diagnostic = DiagnosticFactory(canteen=self.canteen_groupe, year=2026)
        self.assertEqual(
            diagnostic.satellites_nombre_repas_an_list[-1], {"id": canteen_satellite_3.id, "nombre_repas_an": None}
        )

    def test_creation_keeps_the_values_given(self):
        diagnostic = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2026,
            satellites_nombre_repas_an_list=[{"id": self.canteen_satellite_2.id, "nombre_repas_an": 2000}],
        )
        self.assertEqual(
            diagnostic.satellites_nombre_repas_an_list,
            [
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1100},  # prefilled
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": 2000},  # kept
            ],
        )

    def test_save_adds_the_new_satellites_and_removes_the_old_ones(self):
        diagnostic = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2026,
            satellites_nombre_repas_an_list=[
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000},
                {"id": self.canteen_site.id, "nombre_repas_an": 5000},  # not a satellite of the groupe
            ],
        )
        self.assertEqual(
            diagnostic.satellites_nombre_repas_an_list,
            [
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000},
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": 1200},
            ],
        )
        # a satellite leaves the groupe, a new one joins (bypass the Canteen post_save signal)
        canteen_satellite_3 = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL)
        Canteen.objects.filter(id=canteen_satellite_3.id).update(groupe=self.canteen_groupe, yearly_meal_count=1300)
        Canteen.objects.filter(id=self.canteen_satellite_1.id).update(groupe=None)
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertEqual(
            diagnostic.satellites_nombre_repas_an_list,
            [
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": 1200},
                {"id": canteen_satellite_3.id, "nombre_repas_an": 1300},  # prefilled
            ],
        )

    def test_save_empties_the_list_if_canteen_is_not_a_groupe(self):
        diagnostic = DiagnosticFactory(
            canteen=self.canteen_site,
            year=2026,
            satellites_nombre_repas_an_list=[{"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000}],
        )
        self.assertEqual(diagnostic.satellites_nombre_repas_an_list, [])

    def test_save_empties_the_list_before_2026(self):
        diagnostic = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2025,
            satellites_nombre_repas_an_list=[{"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000}],
        )
        self.assertEqual(diagnostic.satellites_nombre_repas_an_list, [])

    def test_save_does_not_sync_if_teledeclared(self):
        diagnostic = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2026,
            satellites_nombre_repas_an_list=[
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000},
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": 2000},
            ],
            status=Diagnostic.DiagnosticStatus.SUBMITTED,
        )
        diagnostic.refresh_from_db()
        self.assertTrue(diagnostic.is_teledeclared_already)
        # a new satellite joins the groupe after the teledeclaration: the list is frozen
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=self.canteen_groupe)
        diagnostic.save(skip_validations=True)
        diagnostic.refresh_from_db()
        self.assertEqual(len(diagnostic.satellites_nombre_repas_an_list), 2)


class CanteenGroupeSatellitesSyncSignalTest(TestCase):
    """
    Canteen post_save signal: sync the satellites_nombre_repas_an_list of the groupe's diagnostics
    """

    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_1 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe, yearly_meal_count=1100
        )

    def setUp(self):
        self.diagnostic = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2026,
            satellites_nombre_repas_an_list=[{"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000}],
        )

    def _get_list(self, diagnostic):
        diagnostic.refresh_from_db()
        return diagnostic.satellites_nombre_repas_an_list

    @mock.patch("macantine.tasks.update_canteen_geo_fields_from_siret")
    @mock.patch("macantine.tasks.update_canteen_geo_data_from_insee_code")
    def test_new_satellite_is_added_and_prefilled(self, *mocks):
        # CanteenFactory skips the post_save signal on creation
        canteen_satellite_2 = CanteenFactory.build(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=self.canteen_groupe, yearly_meal_count=1200
        )
        canteen_satellite_2.save(skip_validations=True)
        self.assertEqual(
            self._get_list(self.diagnostic),
            [
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000},  # kept
                {"id": canteen_satellite_2.id, "nombre_repas_an": 1200},  # prefilled
            ],
        )

    def test_existing_canteen_linked_is_added(self):
        canteen_satellite_2 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, yearly_meal_count=1200
        )
        canteen_satellite_2.groupe = self.canteen_groupe
        canteen_satellite_2.save()
        self.assertEqual(
            self._get_list(self.diagnostic),
            [
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000},
                {"id": canteen_satellite_2.id, "nombre_repas_an": 1200},
            ],
        )

    def test_satellite_unlinked_is_removed(self):
        self.canteen_satellite_1.groupe = None
        self.canteen_satellite_1.save()
        self.assertEqual(self._get_list(self.diagnostic), [])

    def test_satellite_moved_to_another_groupe(self):
        canteen_groupe_2 = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        diagnostic_2 = DiagnosticFactory(canteen=canteen_groupe_2, year=2026)
        self.canteen_satellite_1.groupe = canteen_groupe_2
        self.canteen_satellite_1.save()
        self.assertEqual(self._get_list(self.diagnostic), [])
        self.assertEqual(self._get_list(diagnostic_2), [{"id": self.canteen_satellite_1.id, "nombre_repas_an": 1100}])

    def test_satellite_deleted_is_removed(self):
        self.canteen_satellite_1.delete()
        self.assertEqual(self._get_list(self.diagnostic), [])

    def test_teledeclared_diagnostic_is_not_synced(self):
        Diagnostic.objects.filter(id=self.diagnostic.id).update(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        self.canteen_satellite_1.groupe = None
        self.canteen_satellite_1.save()
        self.assertEqual(
            self._get_list(self.diagnostic), [{"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000}]
        )

    def test_other_canteen_update_does_not_sync(self):
        history_count = self.diagnostic.history.count()
        self.canteen_satellite_1.name = "Nouveau nom"
        self.canteen_satellite_1.save()
        self.assertEqual(self.diagnostic.history.count(), history_count)

    def test_history_change_reason(self):
        self.canteen_satellite_1.groupe = None
        self.canteen_satellite_1.save()
        self.assertEqual(
            self.diagnostic.history.first().history_change_reason,
            f"Groupe satellites sync (canteen {self.canteen_satellite_1.id})",
        )


class DiagnosticGroupeNombreRepasAnOptionalTest(TestCase):
    """
    [NEW in 2026] Groupe: nombre_repas_an can be empty (only filled via API or import),
    the sum of the satellites' values is used instead
    """

    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_1 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe, yearly_meal_count=1400
        )
        cls.canteen_satellite_2 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe, yearly_meal_count=1600
        )
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)

    def test_groupe_without_nombre_repas_an(self):
        diagnostic = DiagnosticFactory(
            **{**VALID_DIAGNOSTIC_SIMPLE_2026, "nombre_repas_an": None, "valeur_totale": 6000},
            canteen=self.canteen_groupe,
        )  # satellites prefilled: 1400 + 1600
        self.assertIsNone(diagnostic.nombre_repas_an)
        self.assertEqual(diagnostic.canteen_yearly_meal_count, 3000)  # see DiagnosticGroupeCanteenYearlyMealCountTest
        self.assertFalse(diagnostic.is_empty)
        self.assertTrue(diagnostic.is_filled)
        _, errors = diagnostic._is_clean()
        self.assertNotIn("nombre_repas_an", errors)
        self.assertNotIn("satellites_nombre_repas_an_list", errors)

    def test_groupe_without_nombre_repas_an_nor_satellites_values(self):
        Canteen.objects.filter(groupe=self.canteen_groupe).update(yearly_meal_count=None)  # no prefill
        diagnostic = DiagnosticFactory(
            **{**VALID_DIAGNOSTIC_SIMPLE_2026, "nombre_repas_an": None}, canteen=self.canteen_groupe
        )
        self.assertIsNone(diagnostic.canteen_yearly_meal_count)
        self.assertTrue(diagnostic.is_empty)
        self.assertFalse(diagnostic.is_filled)
        _, errors = diagnostic._is_clean()
        self.assertIn("nombre_repas_an", errors)  # the satellites' sum must not be empty
        self.assertIn("satellites_nombre_repas_an_list", errors)  # each satellite's value is required

    def test_site_nombre_repas_an_is_still_required(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026, canteen=self.canteen_site)
        diagnostic.nombre_repas_an = None  # DiagnosticFactory fills the required fields
        diagnostic.save()
        self.assertIsNone(diagnostic.canteen_yearly_meal_count)
        self.assertTrue(diagnostic.is_empty)
        self.assertFalse(diagnostic.is_filled)
        _, errors = diagnostic._is_clean()
        self.assertIn("nombre_repas_an", errors)


class DiagnosticGroupeSatellitesNombreRepasAnSumTest(TestCase):
    def test_compute(self):
        for value, expected in [
            ([], None),
            ([{"id": 1, "nombre_repas_an": None}], None),
            ([{"id": 1, "nombre_repas_an": 0}], 0),
            ([{"id": 1, "nombre_repas_an": 1000}, {"id": 2, "nombre_repas_an": None}], 1000),
            ([{"id": 1, "nombre_repas_an": 1000}, {"id": 2, "nombre_repas_an": 2000}], 3000),
        ]:
            with self.subTest(value=value):
                diagnostic = Diagnostic(satellites_nombre_repas_an_list=value)
                self.assertEqual(diagnostic.compute_satellites_nombre_repas_an_sum(), expected)

    def test_populated_on_save(self):
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, yearly_meal_count=1400
        )
        diagnostic = DiagnosticFactory(canteen=canteen_groupe, year=2026)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.satellites_nombre_repas_an_sum, 1400)  # prefilled

        diagnostic.satellites_nombre_repas_an_list = [{"id": canteen_satellite.id, "nombre_repas_an": 2000}]
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.satellites_nombre_repas_an_sum, 2000)

        # frozen once teledeclared
        Diagnostic.objects.filter(id=diagnostic.id).update(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        diagnostic.refresh_from_db()
        diagnostic.satellites_nombre_repas_an_list = [{"id": canteen_satellite.id, "nombre_repas_an": 3000}]
        diagnostic.save(skip_validations=True)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.satellites_nombre_repas_an_sum, 2000)


class DiagnosticGroupeCanteenYearlyMealCountTest(TestCase):
    """
    [NEW in 2026] Groupe: if nombre_repas_an is empty, the sum of the satellites' values is used (e.g. for cout_repas)
    """

    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_1 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe, yearly_meal_count=1400
        )
        cls.canteen_satellite_2 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe, yearly_meal_count=1600
        )

    def _create_diagnostic(self, nombre_repas_an):
        diagnostic = DiagnosticFactory(
            **{**VALID_DIAGNOSTIC_SIMPLE_2026, "valeur_totale": 12000}, canteen=self.canteen_groupe
        )  # satellites prefilled: 1400 + 1600
        diagnostic.nombre_repas_an = nombre_repas_an  # DiagnosticFactory fills the required fields
        diagnostic.save()
        return diagnostic

    def test_without_nombre_repas_an(self):
        diagnostic = self._create_diagnostic(nombre_repas_an=None)
        self.assertEqual(diagnostic.canteen_yearly_meal_count, 3000)
        self.assertEqual(diagnostic.cout_repas, 4)

    def test_with_nombre_repas_an(self):
        # e.g. filled via API or import
        diagnostic = self._create_diagnostic(nombre_repas_an=2000)
        self.assertEqual(diagnostic.canteen_yearly_meal_count, 2000)
        self.assertEqual(diagnostic.cout_repas, 6)


class DiagnosticCanteenFieldsValidatorTest(TestCase):
    def test_nombre_repas_an_required(self):
        errors = diagnostic_validators.validate_canteen_fields(Diagnostic(year=2026, nombre_repas_an=None))
        self.assertEqual(list(errors.keys()), ["nombre_repas_an"])
        self.assertIn("obligatoire", str(errors["nombre_repas_an"]))
        # not before 2026
        self.assertEqual(diagnostic_validators.validate_canteen_fields(Diagnostic(year=2025)), {})
        # not for groupes (see DiagnosticGroupeNombreRepasAnOptionalTest)
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        diagnostic = Diagnostic(canteen=canteen_groupe, year=2026, nombre_repas_an=None)
        self.assertEqual(diagnostic_validators.validate_canteen_fields(diagnostic), {})

    def test_nombre_repas_an_min(self):
        for value, is_valid in [(0, False), (2, False), (3, True), (1000, True)]:
            with self.subTest(value=value):
                errors = diagnostic_validators.validate_canteen_fields(Diagnostic(year=2026, nombre_repas_an=value))
                if is_valid:
                    self.assertEqual(errors, {})
                else:
                    self.assertEqual(list(errors.keys()), ["nombre_repas_an"])
                    self.assertIn("au moins égal à 3", str(errors["nombre_repas_an"]))

    def test_nombre_repas_an_canteen_in_groupe(self):
        """
        Canteen in a groupe: nombre_repas_an is the "couverts additionnels", required but 0 is allowed
        """
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe
        )
        for value, is_valid in [(None, False), (0, True), (2, True), (1000, True)]:
            with self.subTest(value=value):
                diagnostic = Diagnostic(canteen=canteen_satellite, year=2026, nombre_repas_an=value)
                errors = diagnostic_validators.validate_canteen_fields(diagnostic)
                if is_valid:
                    self.assertEqual(errors, {})
                else:
                    self.assertEqual(list(errors.keys()), ["nombre_repas_an"])
                    self.assertIn("obligatoire", str(errors["nombre_repas_an"]))

    def test_is_clean_returns_the_errors(self):
        diagnostic = DiagnosticFactory(**{**VALID_DIAGNOSTIC_SIMPLE_2026, "nombre_repas_an": 2})
        is_clean, errors = diagnostic._is_clean()
        self.assertFalse(is_clean)
        self.assertIn("nombre_repas_an", errors)
        self.assertFalse(diagnostic.is_clean)


class DiagnosticTypeCanteenInGroupeValidatorTest(TestCase):
    """
    Since 2026, a canteen in a groupe (satellite or site) must use the COMPLETE diagnostic_type
    """

    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        cls.canteen_site_in_groupe = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE, groupe=cls.canteen_groupe
        )
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)

    def _validate(self, canteen, diagnostic_type, year=2026, generated_from_groupe_diagnostic=False):
        diagnostic = Diagnostic(
            canteen=canteen,
            year=year,
            diagnostic_type=diagnostic_type,
            generated_from_groupe_diagnostic=generated_from_groupe_diagnostic,
        )
        return diagnostic_validators.validate_diagnostic_type(diagnostic)

    def test_canteen_in_groupe_simple_not_allowed(self):
        for canteen in [self.canteen_satellite, self.canteen_site_in_groupe]:
            with self.subTest(production_type=canteen.production_type):
                errors = self._validate(canteen, Diagnostic.DiagnosticType.SIMPLE)
                self.assertEqual(list(errors.keys()), ["diagnostic_type"])
                self.assertIn("saisie détaillée", str(errors["diagnostic_type"]))

    def test_canteen_in_groupe_complete_allowed(self):
        for canteen in [self.canteen_satellite, self.canteen_site_in_groupe]:
            with self.subTest(production_type=canteen.production_type):
                self.assertEqual(self._validate(canteen, Diagnostic.DiagnosticType.COMPLETE), {})

    def test_other_cases_simple_allowed(self):
        for canteen, year, generated_from_groupe_diagnostic in [
            (self.canteen_site, 2026, False),  # not in a groupe
            (self.canteen_groupe, 2026, False),  # the groupe itself
            (self.canteen_satellite, 2025, False),  # before 2026
            (self.canteen_satellite, 2026, True),  # generated by 1TD1Site (copy of the groupe's diagnostic)
        ]:
            with self.subTest(canteen=canteen.production_type, year=year, generated=generated_from_groupe_diagnostic):
                errors = self._validate(
                    canteen,
                    Diagnostic.DiagnosticType.SIMPLE,
                    year=year,
                    generated_from_groupe_diagnostic=generated_from_groupe_diagnostic,
                )
                self.assertEqual(errors, {})

    def test_is_clean(self):
        diagnostic = DiagnosticFactory(canteen=self.canteen_satellite, **VALID_DIAGNOSTIC_SIMPLE_2026)
        is_clean, errors = diagnostic._is_clean()
        self.assertFalse(is_clean)
        self.assertIn("diagnostic_type", errors)
        self.assertFalse(diagnostic.is_clean)
        # same diagnostic, outside of a groupe
        diagnostic = DiagnosticFactory(canteen=self.canteen_site, **VALID_DIAGNOSTIC_SIMPLE_2026)
        self.assertTrue(diagnostic.is_clean)

    @freeze_time(date_in_campaign(2026))
    def test_cannot_teledeclare(self):
        user = UserFactory()
        canteen = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE, groupe=self.canteen_groupe, managers=[user]
        )
        diagnostic = DiagnosticFactory(canteen=canteen, **VALID_DIAGNOSTIC_SIMPLE_2026)

        with self.assertRaises(ValidationError) as context:
            diagnostic.teledeclare(applicant=user)

        self.assertIn("diagnostic_type", context.exception.message_dict)
        self.assertFalse(diagnostic.is_teledeclared)

        # same diagnostic, once the canteen is out of the groupe
        canteen.groupe = None
        canteen.save()
        diagnostic.teledeclare(applicant=user)
        self.assertTrue(diagnostic.is_teledeclared)


class DiagnosticSatellitesNombreRepasAnListValidatorTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_satellite_1 = CanteenFactory(
            name="Satellite 1", production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        cls.canteen_satellite_2 = CanteenFactory(
            name="Satellite 2", production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)
        # no prefill (see sync_satellites_nombre_repas_an_list)
        Canteen.objects.filter(groupe=cls.canteen_groupe).update(yearly_meal_count=None)

    def _validate(self, canteen, year=2026, nombre_repas_an=None, value_1=None, value_2=None):
        diagnostic = Diagnostic(
            canteen=canteen,
            year=year,
            nombre_repas_an=nombre_repas_an,
            satellites_nombre_repas_an_list=[
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": value_1},
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": value_2},
            ],
        )
        return diagnostic_validators.validate_satellites_nombre_repas_an_list(diagnostic)

    def _validate_value(self, canteen, value):
        diagnostic = Diagnostic(canteen=canteen, year=2026, satellites_nombre_repas_an_list=value)
        return diagnostic_validators.validate_satellites_nombre_repas_an_list(diagnostic)

    def test_valid(self):
        errors = self._validate(self.canteen_groupe, nombre_repas_an=3000, value_1=1000, value_2=2000)
        self.assertEqual(errors, {})

    def test_invalid_format(self):
        for value in [
            None,
            {"1": 1000},
            [1000],
            [{"nombre_repas_an": 1000}],
            [{"id": "1", "nombre_repas_an": 1000}],
            [{"id": 1, "nombre_repas_an": "1000"}],
            [{"id": 1, "nombre_repas_an": 10.5}],
            [{"id": 1, "nombre_repas_an": True}],
            [{"id": 1, "nombre_repas_an": -1}],
            [{"id": 1, "nombre_repas_an": 1000000000}],
        ]:
            with self.subTest(value=value):
                errors = self._validate_value(self.canteen_groupe, value)
                self.assertEqual(list(errors.keys()), ["satellites_nombre_repas_an_list"])
                self.assertIn("Format attendu", str(errors["satellites_nombre_repas_an_list"]))

    def test_invalid_format_not_checked_if_not_groupe(self):
        # the list is emptied in save() for the other diagnostics
        self.assertEqual(self._validate_value(self.canteen_site, [{"id": 1, "nombre_repas_an": -1}]), {})

    def test_missing_satellite_value(self):
        errors = self._validate(self.canteen_groupe, nombre_repas_an=1000, value_1=1000)
        self.assertEqual(list(errors.keys()), ["satellites_nombre_repas_an_list"])
        self.assertIn("Satellite 2", str(errors["satellites_nombre_repas_an_list"]))

    def test_satellite_value_below_min(self):
        errors = self._validate(self.canteen_groupe, nombre_repas_an=1002, value_1=1000, value_2=2)
        self.assertEqual(list(errors.keys()), ["satellites_nombre_repas_an_list"])
        self.assertIn("Satellite 2", str(errors["satellites_nombre_repas_an_list"]))
        self.assertIn("au moins égal à 3", str(errors["satellites_nombre_repas_an_list"]))
        # the min is valid
        errors = self._validate(self.canteen_groupe, nombre_repas_an=1003, value_1=1000, value_2=3)
        self.assertEqual(errors, {})

    def test_groupe_with_a_site(self):
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, yearly_meal_count=1000
        )
        canteen_site = CanteenFactory(
            name="Site", production_type=Canteen.ProductionType.ON_SITE, groupe=canteen_groupe, yearly_meal_count=500
        )
        diagnostic = DiagnosticFactory(canteen=canteen_groupe, year=2026, nombre_repas_an=1500)
        # the site is in the list & in the sum
        self.assertEqual(
            diagnostic.satellites_nombre_repas_an_list,
            [
                {"id": canteen_satellite.id, "nombre_repas_an": 1000},
                {"id": canteen_site.id, "nombre_repas_an": 500},
            ],
        )
        self.assertEqual(diagnostic.satellites_nombre_repas_an_sum, 1500)
        self.assertEqual(diagnostic_validators.validate_satellites_nombre_repas_an_list(diagnostic), {})
        # the site's value is required
        diagnostic.nombre_repas_an = 1000
        diagnostic.satellites_nombre_repas_an_list = [
            {"id": canteen_satellite.id, "nombre_repas_an": 1000},
            {"id": canteen_site.id, "nombre_repas_an": None},
        ]
        errors = diagnostic_validators.validate_satellites_nombre_repas_an_list(diagnostic)
        self.assertEqual(list(errors.keys()), ["satellites_nombre_repas_an_list"])
        self.assertIn("la cantine « Site »", str(errors["satellites_nombre_repas_an_list"]))

    def test_satellites_nombre_repas_an_sum_empty(self):
        for case, errors in [
            ("no satellite value", self._validate(self.canteen_groupe)),
            ("no satellite", self._validate_value(self.canteen_groupe, [])),
        ]:
            with self.subTest(case=case):
                self.assertIn("nombre_repas_an", errors)
                self.assertIn("est obligatoire", str(errors["nombre_repas_an"]))

    def test_satellites_nombre_repas_an_sum_below_min(self):
        for case, errors in [
            ("satellites values at zero", self._validate(self.canteen_groupe, value_1=0, value_2=0)),
            ("one satellite value below min", self._validate(self.canteen_groupe, value_1=2)),
        ]:
            with self.subTest(case=case):
                self.assertIn("nombre_repas_an", errors)
                self.assertIn("au moins égale à 3", str(errors["nombre_repas_an"]))

    def test_satellites_nombre_repas_an_sum_min_is_valid(self):
        errors = self._validate_value(self.canteen_groupe, [{"id": self.canteen_satellite_1.id, "nombre_repas_an": 3}])
        self.assertEqual(errors, {})

    def test_nombre_repas_an_different_from_sum(self):
        errors = self._validate(self.canteen_groupe, nombre_repas_an=5000, value_1=1000, value_2=2000)
        self.assertEqual(list(errors.keys()), ["nombre_repas_an"])
        self.assertIn("3000", str(errors["nombre_repas_an"]))

    def test_not_checked_if_not_groupe(self):
        errors = self._validate(self.canteen_site, nombre_repas_an=5000)
        self.assertEqual(errors, {})

    def test_not_checked_before_2026(self):
        errors = self._validate(self.canteen_groupe, year=2025, nombre_repas_an=5000)
        self.assertEqual(errors, {})

    def test_is_clean_returns_the_errors(self):
        diagnostic = DiagnosticFactory(canteen=self.canteen_groupe, year=2026, nombre_repas_an=1000)
        is_clean, errors = diagnostic._is_clean()
        self.assertFalse(is_clean)
        self.assertIn("satellites_nombre_repas_an_list", errors)


class DiagnosticQuerySetTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_valid_1 = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        cls.canteen_valid_2 = CanteenFactory(siret=None, siren_unite_legale="123456789")
        cls.canteen_valid_3 = CanteenFactory(siret=None, siren_unite_legale="123456789")
        cls.canteen_valid_4 = CanteenFactory(
            siret="40419443300078", yearly_meal_count=0, skip_validations=True
        )  # not aberrant
        cls.canteen_valid_5 = CanteenFactory(
            siret="21340172201787", yearly_meal_count=None, skip_validations=True
        )  # not aberrant
        cls.canteen_valid_sat = CanteenFactory(
            siret="21380185500015",
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=cls.canteen_valid_1,
        )
        cls.canteen_valid_6_armee = CanteenFactory(
            siret="21640122400011",
            line_ministry=Canteen.Ministries.ARMEE,
            sector_list=[Sector.ADMINISTRATION_ARMEE],
            economic_model=Canteen.EconomicModel.PUBLIC,
        )
        cls.canteen_missing_siret = CanteenFactory(siret="", skip_validations=True)  # missing data
        cls.canteen_cout_repas_aberrant = CanteenFactory(siret="21670482500019", yearly_meal_count=1000)
        cls.canteen_valeur_totale_aberrant = CanteenFactory(siret="21630113500010", yearly_meal_count=100000)
        cls.canteen_aberrant = CanteenFactory(siret="21130055300016", yearly_meal_count=1000)
        cls.canteen_deleted = CanteenFactory(
            siret="21730065600014",
            deletion_date=date_in_campaign(2024),  # soft deleted
        )

        for index, canteen in enumerate(
            [
                cls.canteen_valid_1,
                cls.canteen_valid_2,
                cls.canteen_valid_3,
                cls.canteen_valid_4,
                cls.canteen_valid_5,
                cls.canteen_valid_6_armee,
            ]
        ):
            diagnostic = DiagnosticFactory(
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                year=year_data,
                creation_date=date_in_campaign(2024),
                canteen=canteen,
                valeur_totale=1000.00,
                valeur_bio=200.00,
                valeur_siqo=100.00,
                valeur_externalites_performance=100.00,
                valeur_egalim_autres=100.00,
            )
            with freeze_time(date_in_campaign(2024)):
                diagnostic.teledeclare(applicant=canteen.managers.first(), skip_validations=True)
            diagnostic_last_year = DiagnosticFactory(
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                year=year_data - 1,
                creation_date=date_in_campaign(2023),
                canteen=canteen,
                valeur_totale=1000.00,
                valeur_bio=200.00,
            )
            with freeze_time(date_in_campaign(2023)):
                diagnostic_last_year.teledeclare(applicant=canteen.managers.first(), skip_validations=True)
            setattr(cls, f"diagnostic_canteen_valid_{index + 1}", diagnostic)
            setattr(cls, f"diagnostic_last_year_canteen_valid_{index + 1}", diagnostic_last_year)

        cls.diagnostic_canteen_missing_siret = DiagnosticFactory(
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=year_data,
            creation_date=date_in_campaign(2024),
            canteen=cls.canteen_missing_siret,
            valeur_totale=1000.00,
            valeur_bio=200.00,
            invalid_reason_list=[Diagnostic.InvalidReason.CANTINE_SANS_SIRET_OU_SIREN],
        )
        with freeze_time(date_in_campaign(2024)):
            cls.diagnostic_canteen_missing_siret.teledeclare(
                applicant=cls.canteen_missing_siret.managers.first(), skip_validations=True
            )

        cls.diagnostic_canteen_cout_repas_aberrant = DiagnosticFactory(
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=year_data,
            creation_date=date_in_campaign(2024),
            canteen=cls.canteen_cout_repas_aberrant,
            valeur_totale=1000000.00,  # cout_repas > 20
            valeur_bio=200.00,
            invalid_reason_list=[],  # not aberrant
        )
        with freeze_time(date_in_campaign(2024)):
            cls.diagnostic_canteen_cout_repas_aberrant.teledeclare(
                applicant=cls.canteen_cout_repas_aberrant.managers.first(), skip_validations=True
            )

        cls.diagnostic_canteen_valeur_totale_aberrant = DiagnosticFactory(
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=year_data,
            creation_date=date_in_campaign(2024),
            canteen=cls.canteen_valeur_totale_aberrant,
            valeur_totale=1000001.00,  # aberrant but cout_repas < 20
            valeur_bio=200.00,
            invalid_reason_list=[],
        )
        with freeze_time(date_in_campaign(2024)):
            cls.diagnostic_canteen_valeur_totale_aberrant.teledeclare(
                applicant=cls.canteen_valeur_totale_aberrant.managers.first(), skip_validations=True
            )

        cls.diagnostic_canteen_aberrant = DiagnosticFactory(
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=year_data,
            creation_date=date_in_campaign(2024),
            canteen=cls.canteen_aberrant,
            valeur_totale=1000001.00,  # aberrant AND cout_repas > 20
            valeur_bio=200.00,
            invalid_reason_list=[Diagnostic.InvalidReason.VALEURS_ABERRANTES],
        )
        with freeze_time(date_in_campaign(2024)):
            cls.diagnostic_canteen_aberrant.teledeclare(
                applicant=cls.canteen_aberrant.managers.first(), skip_validations=True
            )

        cls.diagnostic_canteen_aberrant_2025 = DiagnosticFactory(
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=2025,
            creation_date=date_in_campaign(2024),
            canteen=cls.canteen_aberrant,
            valeur_totale=50,  # cout_repas < 0.1
            valeur_bio=20,
            invalid_reason_list=[Diagnostic.InvalidReason.VALEURS_ABERRANTES],
        )
        with freeze_time(date_in_campaign(2025)):
            cls.diagnostic_canteen_aberrant_2025.teledeclare(
                applicant=cls.canteen_aberrant.managers.first(), skip_validations=True
            )

        cls.diagnostic_canteen_deleted = DiagnosticFactory(
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            year=year_data,
            creation_date=date_in_campaign(2024),
            canteen=cls.canteen_deleted,
            valeur_totale=1000.00,
            valeur_bio=200.00,
            invalid_reason_list=[Diagnostic.InvalidReason.CANTINE_SOFT_SUPPRIMEE_PENDANT_CAMPAGNE],
        )
        with freeze_time(date_in_campaign(2024)):
            cls.diagnostic_canteen_deleted.teledeclare(
                applicant=cls.canteen_deleted.managers.first(), skip_validations=True
            )

    def test_count(self):
        self.assertEqual(Diagnostic.objects.count(), 18)

    def test_canteen_soft_deleted_during_campaign_query(self):
        diagnostics = Diagnostic.objects.filter(canteen_soft_deleted_during_campaign_query(year_data))
        self.assertEqual(diagnostics.count(), 1)
        self.assertIn(self.diagnostic_canteen_deleted, diagnostics)

    def test_canteen_has_siret_or_siren_unite_legale_query(self):
        diagnostics = Diagnostic.objects.filter(canteen_has_siret_or_siren_unite_legale_query())
        self.assertEqual(diagnostics.count(), 17)
        self.assertNotIn(self.diagnostic_canteen_missing_siret, diagnostics)

    def test_canteen_for_stat(self):
        diagnostics = Diagnostic.objects.canteen_for_stat(year_data)
        self.assertEqual(diagnostics.count(), 16)
        self.assertNotIn(self.diagnostic_canteen_missing_siret, diagnostics)  # canteen without siret/siren
        self.assertNotIn(self.diagnostic_canteen_deleted, diagnostics)  # canteen deleted during campaign

    def test_teledeclared_for_year(self):
        diagnostics = Diagnostic.objects.teledeclared_for_year(year_data)
        self.assertEqual(diagnostics.count(), 11)
        self.assertIn(self.diagnostic_canteen_valid_1, diagnostics)
        self.assertIn(self.diagnostic_canteen_missing_siret, diagnostics)
        self.assertIn(self.diagnostic_canteen_deleted, diagnostics)
        diagnostics = Diagnostic.objects.teledeclared_for_year(year_data - 1)
        self.assertEqual(diagnostics.count(), 6)

    def test_valid_td_by_year(self):
        diagnostics = Diagnostic.objects.valid_td_by_year(year_data - 1)
        self.assertEqual(diagnostics.count(), 6)
        self.assertIn(self.diagnostic_last_year_canteen_valid_1, diagnostics)  # groupe (but 2023)
        diagnostics = Diagnostic.objects.valid_td_by_year(year_data)
        self.assertEqual(diagnostics.count(), 8)
        self.assertIn(self.diagnostic_canteen_valid_1, diagnostics)  # groupe (and 2024)
        self.assertNotIn(self.diagnostic_canteen_missing_siret, diagnostics)  # canteen without siret/siren
        self.assertNotIn(self.diagnostic_canteen_deleted, diagnostics)  # canteen deleted during campaign

    def test_valid_td_site_by_year(self):
        self.assertEqual(Diagnostic.all_objects.count(), 18)  # we didn't generate 1TD1Site for now
        diagnostics = Diagnostic.all_objects.valid_td_site_by_year(year_data - 1)
        self.assertEqual(diagnostics.count(), 6)
        self.assertIn(self.diagnostic_last_year_canteen_valid_1, diagnostics)  # groupe (but 2023)
        diagnostics = Diagnostic.all_objects.valid_td_site_by_year(year_data)
        self.assertEqual(diagnostics.count(), 7)
        self.assertNotIn(self.diagnostic_canteen_valid_1, diagnostics)  # groupe (and 2024)  # difference
        self.assertNotIn(self.diagnostic_canteen_missing_siret, diagnostics)  # canteen without siret/siren
        self.assertNotIn(self.diagnostic_canteen_deleted, diagnostics)  # canteen deleted during campaign

    def test_valid_td_all_years(self):
        diagnostics = Diagnostic.objects.valid_td_all_years([year_data])
        self.assertEqual(diagnostics.count(), 8)
        diagnostics = Diagnostic.objects.valid_td_all_years([year_data - 1])
        self.assertEqual(diagnostics.count(), 6)
        diagnostics = Diagnostic.objects.valid_td_all_years([year_data, year_data - 1])
        self.assertEqual(diagnostics.count(), 8 + 6)

    def test_valid_td_site_all_years(self):
        self.assertEqual(Diagnostic.all_objects.count(), 18)  # we didn't generate 1TD1Site for now
        diagnostics = Diagnostic.all_objects.valid_td_site_all_years([year_data])
        self.assertEqual(diagnostics.count(), 7)  # difference
        diagnostics = Diagnostic.all_objects.valid_td_site_all_years([year_data - 1])
        self.assertEqual(diagnostics.count(), 6)
        diagnostics = Diagnostic.all_objects.valid_td_site_all_years([year_data, year_data - 1])
        self.assertEqual(diagnostics.count(), 7 + 6)

    def test_exclude_aberrant_values(self):
        diagnostics = Diagnostic.objects.exclude(aberrant_values_query())
        self.assertEqual(diagnostics.count(), 16)
        self.assertNotIn(self.diagnostic_canteen_aberrant, diagnostics)
        self.assertNotIn(self.diagnostic_canteen_aberrant_2025, diagnostics)

    def test_publicly_visible(self):
        self.assertEqual(Diagnostic.objects.publicly_visible().count(), 16)  # army excluded

    def test_publicly_visible_armee_snapshot_or_canteen(self):
        canteen_armee = CanteenFactory(
            economic_model=Canteen.EconomicModel.PUBLIC,
            line_ministry=Canteen.Ministries.ARMEE,
            sector_list=[Sector.ADMINISTRATION_ARMEE],
        )
        canteen_not_armee = CanteenFactory(line_ministry=None)
        snapshot_armee = {"line_ministry": Canteen.Ministries.ARMEE}
        snapshot_not_armee = {"line_ministry": None}

        def create_diagnostic(canteen, year, canteen_snapshot):
            diagnostic = DiagnosticFactory(canteen=canteen, year=year)
            Diagnostic.objects.filter(id=diagnostic.id).update(canteen_snapshot=canteen_snapshot)
            return diagnostic

        # armee in the snapshot: hidden (whatever the year & the canteen today)
        hidden_snapshot_2022 = create_diagnostic(canteen_not_armee, 2022, snapshot_armee)
        hidden_snapshot_2024 = create_diagnostic(canteen_not_armee, 2024, snapshot_armee)
        # armee only today: hidden before 2023, visible from 2023 (same as dbt/Metabase)
        hidden_canteen_2022 = create_diagnostic(canteen_armee, 2022, snapshot_not_armee)
        visible_canteen_2023 = create_diagnostic(canteen_armee, 2023, snapshot_not_armee)
        visible_canteen_2025 = create_diagnostic(canteen_armee, 2025, snapshot_not_armee)
        # armee today & no snapshot (not teledeclared): hidden
        hidden_no_snapshot_2026 = create_diagnostic(canteen_armee, 2026, None)
        # not armee & no snapshot: visible
        visible_no_snapshot_2026 = create_diagnostic(canteen_not_armee, 2026, None)
        # snapshot without the line_ministry key (e.g. 2021): only the canteen today counts
        snapshot_without_ministry = {"name": "Cantine"}
        visible_snapshot_without_ministry_2021 = create_diagnostic(canteen_not_armee, 2021, snapshot_without_ministry)
        hidden_snapshot_without_ministry_2021 = create_diagnostic(canteen_armee, 2021, snapshot_without_ministry)
        visible_snapshot_without_ministry_2024 = create_diagnostic(canteen_armee, 2024, snapshot_without_ministry)

        diagnostics = Diagnostic.objects.publicly_visible()
        for diagnostic in [
            hidden_snapshot_2022,
            hidden_snapshot_2024,
            hidden_canteen_2022,
            hidden_no_snapshot_2026,
            hidden_snapshot_without_ministry_2021,
        ]:
            self.assertNotIn(diagnostic, diagnostics)
        for diagnostic in [
            visible_canteen_2023,
            visible_canteen_2025,
            visible_no_snapshot_2026,
            visible_snapshot_without_ministry_2021,
            visible_snapshot_without_ministry_2024,
        ]:
            self.assertIn(diagnostic, diagnostics)

    def test_viandes_poissons_egalim_is_filled(self):
        """
        The queryset filter & the property follow the same rule
        """
        canteen = CanteenFactory()
        cases = [
            # (viandes_volailles, viandes_volailles_egalim, produits_de_la_mer, produits_de_la_mer_egalim), ratio
            ((600, 200, 400, 100), Decimal("0.3")),  # in the sample
            ((600, 0, 400, 0), Decimal("0")),  # in the sample: EGalim values filled with 0
            ((600, 200, 0, 0), None),  # produits_de_la_mer = 0
            ((0, 0, 400, 100), None),  # viandes_volailles = 0
            ((600, 200, None, None), None),  # produits_de_la_mer empty
            ((600, None, 400, 100), None),  # viandes_volailles_egalim empty
            ((600, 200, 400, None), None),  # produits_de_la_mer_egalim empty
            ((None, None, None, None), None),  # empty
        ]
        for index, (values, ratio) in enumerate(cases):
            with self.subTest(values=values):
                diagnostic = DiagnosticFactory(canteen=canteen, year=2000 + index)
                Diagnostic.objects.filter(id=diagnostic.id).update(
                    valeur_viandes_volailles=values[0],
                    valeur_viandes_volailles_egalim=values[1],
                    valeur_produits_de_la_mer=values[2],
                    valeur_produits_de_la_mer_egalim=values[3],
                )
                diagnostic.refresh_from_db()
                self.assertEqual(diagnostic.ratio_viandes_poissons_egalim, ratio)
                self.assertEqual(
                    Diagnostic.objects.viandes_poissons_egalim_is_filled().filter(id=diagnostic.id).exists(),
                    ratio is not None,
                )

    def test_with_appro_percent_stats(self):
        diagnostics = Diagnostic.objects.with_appro_percent_stats()
        self.assertEqual(diagnostics.count(), 18)
        self.assertEqual(diagnostics.get(id=self.diagnostic_canteen_valid_4.id).pourcentage_bio, 20)
        self.assertEqual(diagnostics.get(id=self.diagnostic_canteen_valid_4.id).pourcentage_egalim, 50)

    def test_exclude_generated(self):
        DiagnosticFactory(generated_from_groupe_diagnostic=True)
        self.assertEqual(Diagnostic.objects.count(), 18)
        self.assertEqual(Diagnostic.all_objects.count(), 18 + 1)


class DiagnosticIsFilledQuerySetAndFieldTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.diagnostic_2024_simple_not_filled = DiagnosticFactory(
            year=2024,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            # valeur_totale will be set to None below
        )
        Diagnostic.objects.filter(id=cls.diagnostic_2024_simple_not_filled.id).update(
            valeur_totale=None, is_filled=False
        )
        cls.diagnostic_2024_simple_filled = DiagnosticFactory(
            year=2024, canteen=CanteenFactory(), diagnostic_type=Diagnostic.DiagnosticType.SIMPLE, valeur_totale=1000
        )
        cls.diagnostic_2024_complete_not_filled = DiagnosticFactory(
            year=2024,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            # valeur_totale will be set to None below
        )
        Diagnostic.objects.filter(id=cls.diagnostic_2024_complete_not_filled.id).update(
            valeur_totale=None, is_filled=False
        )
        cls.diagnostic_2024_complete_filled = DiagnosticFactory(
            year=2024, canteen=CanteenFactory(), diagnostic_type=Diagnostic.DiagnosticType.COMPLETE, valeur_totale=1000
        )
        cls.diagnostic_2025_simple_not_filled = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            # valeur_totale & valeur_bio will be set to None below
        )
        Diagnostic.objects.filter(id=cls.diagnostic_2025_simple_not_filled.id).update(
            valeur_totale=None, valeur_bio=None, is_filled=False
        )
        cls.diagnostic_2025_simple_filled = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
            valeur_siqo=100,
            valeur_egalim_autres=100,
            valeur_viandes_volailles=100,
            valeur_viandes_volailles_egalim=0,
        )
        cls.diagnostic_2025_complete_not_filled = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_totale=1000,
            valeur_bio=200,
            valeur_siqo=100,
            valeur_egalim_autres=100,
            valeur_viandes_volailles=100,
            valeur_viandes_volailles_egalim=0,
            # valeur_produits_de_la_mer will be set to None below
        )
        Diagnostic.objects.filter(id=cls.diagnostic_2025_complete_not_filled.id).update(
            valeur_produits_de_la_mer=None, is_filled=False
        )
        cls.diagnostic_2025_complete_filled = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_totale=1000,
            valeur_bio=200,
            valeur_siqo=100,
            valeur_egalim_autres=100,
            valeur_viandes_volailles=100,
            valeur_viandes_volailles_egalim=0,
            # rest will be filled by DiagnosticFactory defaults
        )
        cls.diagnostic_2026_simple_not_filled = DiagnosticFactory(
            year=2026,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            # nombre_repas_an will be set to None below
        )
        Diagnostic.objects.filter(id=cls.diagnostic_2026_simple_not_filled.id).update(
            nombre_repas_an=None, is_filled=False
        )

    def test_is_empty_property(self):
        Diagnostic.objects.filter(id=self.diagnostic_2024_simple_filled.id).update(year=None)
        self.diagnostic_2024_simple_filled.refresh_from_db()
        self.assertTrue(self.diagnostic_2024_simple_filled.is_empty)  # year is missing

        self.diagnostic_2025_simple_not_filled.refresh_from_db()
        self.assertTrue(self.diagnostic_2025_simple_not_filled.is_empty)  # valeur_totale is missing

        self.diagnostic_2025_simple_not_filled.valeur_totale = 1000
        self.diagnostic_2025_simple_not_filled.nombre_repas_an = None
        self.diagnostic_2025_simple_not_filled.save()
        self.assertFalse(
            self.diagnostic_2025_simple_not_filled.is_empty
        )  # valeur_totale filled, nombre_repas_an is only for 2026 and later

        self.diagnostic_2026_simple_not_filled.refresh_from_db()
        self.assertTrue(self.diagnostic_2026_simple_not_filled.is_empty)  # nombre_repas_an is missing

        self.diagnostic_2026_simple_not_filled.nombre_repas_an = 0
        self.assertFalse(self.diagnostic_2026_simple_not_filled.is_empty)  # 0 is a value (only None is empty)

    def test_filled_queryset(self):
        self.assertEqual(Diagnostic.objects.all().count(), 9)
        self.assertEqual(Diagnostic.objects.filled().count(), 4)

    def test_is_filled_method(self):
        # filled
        for index, diagnostic in enumerate(
            [
                self.diagnostic_2024_simple_filled,
                self.diagnostic_2024_complete_filled,
                self.diagnostic_2025_simple_filled,
                self.diagnostic_2025_complete_filled,
            ]
        ):
            with self.subTest(index=index, diagnostic=diagnostic):
                self.assertTrue(diagnostic._is_filled())
                self.assertTrue(diagnostic.is_filled_approvisionnement)
        # not filled
        for index, diagnostic in enumerate(
            [
                self.diagnostic_2024_simple_not_filled,
                self.diagnostic_2024_complete_not_filled,
                self.diagnostic_2025_simple_not_filled,
                self.diagnostic_2025_complete_not_filled,
                self.diagnostic_2026_simple_not_filled,
            ]
        ):
            diagnostic.refresh_from_db()
            with self.subTest(index=index, diagnostic=diagnostic):
                self.assertFalse(diagnostic._is_filled())
                self.assertFalse(diagnostic.is_filled_approvisionnement)

    def test_is_filled_field_set_on_save(self):
        # filled
        for index, diagnostic in enumerate(
            [
                self.diagnostic_2024_simple_filled,
                self.diagnostic_2024_complete_filled,
                self.diagnostic_2025_simple_filled,
                self.diagnostic_2025_complete_filled,
            ]
        ):
            diagnostic.refresh_from_db()
            with self.subTest(index=index, diagnostic=diagnostic):
                self.assertTrue(diagnostic.is_filled)
        # becomes not filled
        self.diagnostic_2024_simple_filled.valeur_totale = None
        self.diagnostic_2024_simple_filled.save()
        self.diagnostic_2024_simple_filled.refresh_from_db()
        self.assertFalse(self.diagnostic_2024_simple_filled.is_filled)
        # becomes filled
        self.diagnostic_2024_simple_filled.valeur_totale = 1000
        self.diagnostic_2024_simple_filled.save()
        self.diagnostic_2024_simple_filled.refresh_from_db()
        self.assertTrue(self.diagnostic_2024_simple_filled.is_filled)
        # not filled (2026: nombre_repas_an is required)
        self.diagnostic_2026_simple_not_filled.refresh_from_db()
        self.diagnostic_2026_simple_not_filled.save()
        self.diagnostic_2026_simple_not_filled.refresh_from_db()
        self.assertFalse(self.diagnostic_2026_simple_not_filled.is_filled)
        # not filled (invalid year)
        self.diagnostic_2025_simple_filled.year = 2010
        self.diagnostic_2025_simple_filled.save()
        self.diagnostic_2025_simple_filled.refresh_from_db()
        self.assertFalse(self.diagnostic_2025_simple_filled.is_filled)


class DiagnosticIsAlreadyTeledeclaredPropertyTest(TestCase):
    def test_false_on_creation(self):
        diagnostic = Diagnostic(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        self.assertFalse(diagnostic.is_teledeclared_already)

    def test_false_if_not_teledeclared(self):
        diagnostic = DiagnosticFactory(status=Diagnostic.DiagnosticStatus.DRAFT)
        diagnostic.refresh_from_db()
        self.assertFalse(diagnostic.is_teledeclared_already)

    def test_true_if_teledeclared(self):
        diagnostic = DiagnosticFactory(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        self.assertTrue(diagnostic.is_teledeclared_already)
        diagnostic = Diagnostic.objects.get(pk=diagnostic.pk)
        self.assertTrue(diagnostic.is_teledeclared_already)

    def test_false_when_status_changes_to_submitted(self):
        # e.g. teledeclare()
        diagnostic = DiagnosticFactory(status=Diagnostic.DiagnosticStatus.DRAFT)
        diagnostic.status = Diagnostic.DiagnosticStatus.SUBMITTED
        self.assertFalse(diagnostic.is_teledeclared_already)
        diagnostic.save()
        self.assertTrue(diagnostic.is_teledeclared_already)  # once saved

    def test_false_when_status_changes_from_submitted(self):
        # e.g. cancel()
        diagnostic = DiagnosticFactory(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        diagnostic.status = Diagnostic.DiagnosticStatus.DRAFT
        self.assertFalse(diagnostic.is_teledeclared_already)

    def test_false_on_teledeclared_diagnostic_copy(self):
        # e.g. teledeclaration_generate_1td1site
        diagnostic = DiagnosticFactory(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        diagnostic_copy = deepcopy(diagnostic)
        diagnostic_copy.pk = None
        self.assertFalse(diagnostic_copy.is_teledeclared_already)


class DiagnosticIsCleanMethodTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.diagnostic_2024_simple_not_valid = DiagnosticFactory(
            year=2024, canteen=CanteenFactory(), diagnostic_type=Diagnostic.DiagnosticType.SIMPLE, valeur_totale=0
        )
        cls.diagnostic_2024_simple_valid = DiagnosticFactory(
            year=2024, canteen=CanteenFactory(), diagnostic_type=Diagnostic.DiagnosticType.SIMPLE, valeur_totale=1000
        )

    @freeze_time(date_in_campaign(2024))
    def test_is_clean_without_raise_errors(self):
        is_clean, errors = self.diagnostic_2024_simple_not_valid._is_clean(raise_errors=False)
        self.assertFalse(is_clean)
        self.assertNotEqual(errors, {})

        is_clean, errors = self.diagnostic_2024_simple_valid._is_clean(raise_errors=False)
        self.assertTrue(is_clean)
        self.assertEqual(errors, {})

    @freeze_time(date_in_campaign(2024))
    def test_is_clean_with_raise_errors(self):
        with self.assertRaises(ValidationError):
            self.diagnostic_2024_simple_not_valid._is_clean(raise_errors=True)

        is_clean, errors = self.diagnostic_2024_simple_valid._is_clean(raise_errors=True)
        self.assertTrue(is_clean)
        self.assertEqual(errors, {})

    @freeze_time(date_in_campaign(2026))
    def test_is_clean_ignores_appro_fields_not_matching_diagnostic_type(self):
        diagnostic = DiagnosticFactory(**VALID_DIAGNOSTIC_SIMPLE_2026)
        # COMPLETE-only field left over (ex: the manager started with a COMPLETE diagnostic)
        diagnostic.valeur_viandes_volailles_bio = 2000  # > valeur_bio & valeur_totale
        diagnostic.save()
        self.assertRaises(ValidationError, diagnostic.full_clean)  # the model validation still sees it
        is_clean, errors = diagnostic._is_clean(skip_volets_thematiques=True)
        self.assertTrue(is_clean)
        self.assertEqual(errors, {})
        # not cleared (only on a copy): the manager can switch back to COMPLETE
        self.assertEqual(diagnostic.valeur_viandes_volailles_bio, 2000)
        # the same value on a COMPLETE diagnostic is validated
        diagnostic.diagnostic_type = Diagnostic.DiagnosticType.COMPLETE
        is_clean, errors = diagnostic._is_clean(skip_volets_thematiques=True)
        self.assertFalse(is_clean)
        self.assertIn("valeur_bio", errors)


class DiagnosticIsCleanFieldTest(TestCase):
    @freeze_time(date_after_campaign(2024))  # validate_year_and_can_edit fails for 2024
    def test_is_clean_field_excludes_current_date_rules(self):
        diagnostic = DiagnosticFactory(
            year=2024, canteen=CanteenFactory(), diagnostic_type=Diagnostic.DiagnosticType.SIMPLE, valeur_totale=1000
        )
        self.assertTrue(diagnostic.is_clean)
        self.assertFalse(diagnostic._is_clean()[0])  # the live validation includes validate_year_and_can_edit

    def test_is_clean_field_set_on_save(self):
        diagnostic = DiagnosticFactory(
            year=2024,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=100,
        )
        diagnostic.refresh_from_db()
        self.assertTrue(diagnostic.is_filled)
        self.assertTrue(diagnostic.is_clean)
        # becomes not valid: valeur_bio > valeur_totale
        diagnostic.valeur_bio = 2000
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertTrue(diagnostic.is_filled)
        self.assertFalse(diagnostic.is_clean)
        # becomes valid again
        diagnostic.valeur_bio = 200
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertTrue(diagnostic.is_clean)

    def test_is_clean_field_groupe_satellites_nombre_repas_an_list(self):
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, yearly_meal_count=1000
        )
        diagnostic = DiagnosticFactory(
            year=2026, canteen=canteen_groupe, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE, valeur_totale=1000
        )
        diagnostic.refresh_from_db()
        self.assertEqual(
            diagnostic.satellites_nombre_repas_an_list, [{"id": canteen_satellite.id, "nombre_repas_an": 1000}]
        )
        self.assertTrue(diagnostic.is_clean)
        # a satellite without value
        diagnostic.satellites_nombre_repas_an_list = [{"id": canteen_satellite.id, "nombre_repas_an": None}]
        diagnostic.save()
        diagnostic.refresh_from_db()
        self.assertFalse(diagnostic.is_clean)


class DiagnosticVoletThematiqueIsFilledPropertyTest(TestCase):
    # a boolean field of each volet thématique (2026)
    VOLETS_FIELD = {
        "GASPILLAGE": "diagnostic_gaspillage_realise",
        "DIVERSIFICATION": "plan_diversification_en_place",
        "PLASTIQUE": "plastique_bouteille_boisson_remplace",
        "INFORMATION": "information_affichage_permanent",
    }

    def setUp(self):
        self.diagnostic = DiagnosticFactory(
            year=2026, canteen=CanteenFactory(), diagnostic_type=Diagnostic.DiagnosticType.SIMPLE
        )
        # empty all the fields of the volets thématiques
        for volet in self.VOLETS_FIELD:
            for field in get_teledeclaration_fields_all(2026, volet):
                setattr(self.diagnostic, field, None)

    def test_volet_is_filled_if_at_least_one_field_is_filled(self):
        for volet, field in self.VOLETS_FIELD.items():
            with self.subTest(volet=volet):
                # Initially not filled
                self.assertFalse(getattr(self.diagnostic, f"is_filled_{volet.lower()}"))

                # Fill one field - should now be considered "filled"
                setattr(self.diagnostic, field, True)
                self.assertTrue(getattr(self.diagnostic, f"is_filled_{volet.lower()}"))

                # Reset for next test
                setattr(self.diagnostic, field, None)

    def test_volet_is_filled_even_if_required_fields_missing(self):
        for volet, field in self.VOLETS_FIELD.items():
            with self.subTest(volet=volet):
                # Fill one field - should be considered "filled" even if required fields are missing
                setattr(self.diagnostic, field, True)
                self.assertTrue(getattr(self.diagnostic, f"is_filled_{volet.lower()}"))

                # Reset for next test
                setattr(self.diagnostic, field, None)

    def test_volet_is_filled_if_all_required_fields_filled(self):
        for volet in self.VOLETS_FIELD:
            with self.subTest(volet=volet):
                for field in get_teledeclaration_fields_required(2026, volet):
                    setattr(self.diagnostic, field, True)
                self.assertTrue(getattr(self.diagnostic, f"is_filled_{volet.lower()}"))

    def test_volet_not_started_cannot_have_errors(self):
        for validate_fields_required in [
            diagnostic_volet_gaspillage_validators.validate_gaspillage_fields_required,
            diagnostic_volet_diversification_validators.validate_diversification_fields_required,
            diagnostic_volet_plastique_validators.validate_plastique_fields_required,
            diagnostic_volet_plastique_validators.validate_plastique_contenant_emporter_fields,
            diagnostic_volet_information_validators.validate_information_fields_required,
        ]:
            with self.subTest(validator=validate_fields_required.__name__):
                self.assertEqual(validate_fields_required(self.diagnostic), {})


class DiagnosticLabelFamilySumQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.diagnostic_simple = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
            valeur_bio_dont_commerce_equitable=50,
            valeur_siqo=300,
            valeur_egalim_autres=10,
            valeur_viandes_volailles=100,
            valeur_viandes_volailles_egalim=50,
            valeur_viandes_volailles_france=20,
            valeur_autres_france=30,
        )
        cls.diagnostic_complete_1 = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_viandes_volailles_bio=10,
            valeur_viandes_volailles_bio_dont_commerce_equitable=5,
            valeur_viandes_volailles_label_rouge=7,
            valeur_viandes_volailles_france=20,
            valeur_produits_de_la_mer_bio=15,
            valeur_produits_de_la_mer_bio_dont_commerce_equitable=None,
            valeur_produits_de_la_mer_label_rouge=8,
            valeur_produits_de_la_mer_france=25,
        )
        cls.diagnostic_complete_2 = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_viandes_volailles_bio=10,
            valeur_viandes_volailles_bio_dont_commerce_equitable=None,
            valeur_viandes_volailles_label_rouge=7,
            valeur_viandes_volailles_france=20,
            valeur_produits_de_la_mer_bio=15,
            valeur_produits_de_la_mer_bio_dont_commerce_equitable=10,
            valeur_produits_de_la_mer_label_rouge=8,
            valeur_produits_de_la_mer_france=25,
        )
        # in 2026, siqo's aocaop_igp_stg label was split into 3 separate labels: aocaop, igp & stg
        cls.diagnostic_complete_2026 = DiagnosticFactory(
            year=2026,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_viandes_volailles_label_rouge=7,
            valeur_viandes_volailles_aocaop=3,
            valeur_viandes_volailles_igp=2,
            valeur_viandes_volailles_stg=1,
            valeur_produits_de_la_mer_label_rouge=8,
            valeur_produits_de_la_mer_aocaop=4,
            valeur_produits_de_la_mer_igp=2,
            valeur_produits_de_la_mer_stg=1,
        )

    def test_with_label_sum_queryset(self):
        diagnostic_qs = (
            Diagnostic.objects.with_label_sum("bio")
            .with_label_sum("bio_dont_commerce_equitable")
            .with_label_sum("label_rouge")
            .with_label_sum("france")
        )
        diagnostic_simple = diagnostic_qs.get(id=self.diagnostic_simple.id)
        self.assertEqual(diagnostic_simple.bio_sum, 0)
        self.assertEqual(diagnostic_simple.bio_dont_commerce_equitable_sum, 0)
        self.assertEqual(diagnostic_simple.label_rouge_sum, 0)
        self.assertEqual(diagnostic_simple.france_sum, 20 + 30)
        diagnostic_complete_1 = diagnostic_qs.get(id=self.diagnostic_complete_1.id)
        self.assertEqual(diagnostic_complete_1.bio_sum, 10 + 15)
        self.assertEqual(diagnostic_complete_1.bio_dont_commerce_equitable_sum, 5 + 0)
        self.assertEqual(diagnostic_complete_1.label_rouge_sum, 7 + 8)
        self.assertEqual(diagnostic_complete_1.france_sum, 20 + 25)
        diagnostic_complete_2 = diagnostic_qs.get(id=self.diagnostic_complete_2.id)
        self.assertEqual(diagnostic_complete_2.bio_sum, 10 + 15)
        self.assertEqual(diagnostic_complete_2.bio_dont_commerce_equitable_sum, 0 + 10)
        self.assertEqual(diagnostic_complete_2.label_rouge_sum, 7 + 8)
        self.assertEqual(diagnostic_complete_2.france_sum, 20 + 25)

    def test_label_sum_property(self):
        self.assertEqual(self.diagnostic_simple.label_sum("bio"), None)
        self.assertEqual(self.diagnostic_simple.label_sum("bio_dont_commerce_equitable"), None)
        self.assertEqual(self.diagnostic_simple.label_sum("label_rouge"), None)
        self.assertEqual(self.diagnostic_simple.label_sum("france"), 20 + 30)
        self.assertEqual(self.diagnostic_complete_1.label_sum("bio"), 10 + 15)
        self.assertEqual(self.diagnostic_complete_1.label_sum("bio_dont_commerce_equitable"), 5 + 0)
        self.assertEqual(self.diagnostic_complete_1.label_sum("label_rouge"), 7 + 8)
        self.assertEqual(self.diagnostic_complete_1.label_sum("france"), 20 + 25)
        self.assertEqual(self.diagnostic_complete_2.label_sum("bio"), 10 + 15)
        self.assertEqual(self.diagnostic_complete_2.label_sum("bio_dont_commerce_equitable"), 0 + 10)
        self.assertEqual(self.diagnostic_complete_2.label_sum("label_rouge"), 7 + 8)
        self.assertEqual(self.diagnostic_complete_2.label_sum("france"), 20 + 25)

    def test_label_group_sum_property(self):
        self.assertEqual(self.diagnostic_simple.label_group_sum("bio"), 200)
        self.assertEqual(self.diagnostic_simple.label_group_sum("siqo"), 300)
        self.assertEqual(self.diagnostic_simple.label_group_sum("externalites_performance"), None)
        self.assertEqual(self.diagnostic_simple.label_group_sum("egalim_autres"), 10)
        self.assertEqual(self.diagnostic_complete_1.label_group_sum("bio"), 10 + 15)
        self.assertEqual(self.diagnostic_complete_1.label_group_sum("siqo"), 7 + 8)
        self.assertEqual(self.diagnostic_complete_1.label_group_sum("externalites_performance"), 0)
        self.assertEqual(self.diagnostic_complete_1.label_group_sum("egalim_autres"), 0)
        self.assertEqual(self.diagnostic_complete_2.label_group_sum("bio"), 10 + 15)
        self.assertEqual(self.diagnostic_complete_2.label_group_sum("siqo"), 7 + 8)
        self.assertEqual(self.diagnostic_complete_2.label_group_sum("externalites_performance"), 0)
        self.assertEqual(self.diagnostic_complete_2.label_group_sum("egalim_autres"), 0)
        # siqo group sum was changed in 2026
        self.assertEqual(self.diagnostic_complete_2026.label_group_sum("siqo"), (7 + 3 + 2 + 1) + (8 + 4 + 2 + 1))

    def test_label_group_group_sum_property(self):
        self.assertEqual(self.diagnostic_simple.label_group_group_sum("egalim_hors_bio"), 300 + 10)
        self.assertEqual(self.diagnostic_simple.label_group_group_sum("egalim"), 200 + 300 + 10)
        self.assertEqual(self.diagnostic_complete_1.label_group_group_sum("egalim_hors_bio"), 7 + 8)
        self.assertEqual(self.diagnostic_complete_1.label_group_group_sum("egalim"), 10 + 15 + 7 + 8)
        self.assertEqual(self.diagnostic_complete_2.label_group_group_sum("egalim_hors_bio"), 7 + 8)
        self.assertEqual(self.diagnostic_complete_2.label_group_group_sum("egalim"), 10 + 15 + 7 + 8)

    def test_label_has_any_family_filled_property(self):
        # (validate_valeur_label's usage)
        self.assertTrue(self.diagnostic_simple.label_has_any_family_filled("france"))  # viandes_volailles & autres
        self.assertFalse(self.diagnostic_simple.label_has_any_family_filled("label_rouge"))
        self.assertTrue(self.diagnostic_complete_1.label_has_any_family_filled("bio_dont_commerce_equitable"))
        # 0 counts as filled
        self.diagnostic_simple.valeur_boulangerie_label_rouge = 0
        self.assertTrue(self.diagnostic_simple.label_has_any_family_filled("label_rouge"))

    def test_with_family_sum_queryset(self):
        diagnostic_qs = Diagnostic.objects.with_family_sum("viandes_volailles").with_family_sum("produits_de_la_mer")
        diagnostic_simple = diagnostic_qs.get(id=self.diagnostic_simple.id)
        self.assertEqual(diagnostic_simple.viandes_volailles_sum, 0)
        self.assertEqual(diagnostic_simple.produits_de_la_mer_sum, 0)
        diagnostic_complete_1 = diagnostic_qs.get(id=self.diagnostic_complete_1.id)
        self.assertEqual(
            diagnostic_complete_1.viandes_volailles_sum, 10 + 7
        )  # bio_dont_commerce_equitable & france are not included
        self.assertEqual(diagnostic_complete_1.produits_de_la_mer_sum, 15 + 8)
        diagnostic_complete_2 = diagnostic_qs.get(id=self.diagnostic_complete_2.id)
        self.assertEqual(diagnostic_complete_2.viandes_volailles_sum, 10 + 7)
        self.assertEqual(diagnostic_complete_2.produits_de_la_mer_sum, 15 + 8)

    def test_family_sum_property(self):
        self.assertEqual(self.diagnostic_simple.family_sum("viandes_volailles"), 0)
        self.assertEqual(self.diagnostic_simple.family_sum("produits_de_la_mer"), 0)
        self.assertEqual(self.diagnostic_complete_1.family_sum("viandes_volailles"), 10 + 7)
        self.assertEqual(self.diagnostic_complete_1.family_sum("produits_de_la_mer"), 15 + 8)
        self.assertEqual(self.diagnostic_complete_2.family_sum("viandes_volailles"), 10 + 7)
        self.assertEqual(self.diagnostic_complete_2.family_sum("produits_de_la_mer"), 15 + 8)

    def test_family_has_any_label_filled_property(self):
        # (validate_valeur_famille's usage)
        self.assertTrue(self.diagnostic_simple.family_has_any_label_filled("viandes_volailles"))  # egalim & france
        self.assertTrue(self.diagnostic_simple.family_has_any_label_filled("autres"))  # france
        self.assertFalse(self.diagnostic_simple.family_has_any_label_filled("boulangerie"))
        # a label that doesn't exist at all for this family (e.g. "egalim" only exists for 2
        # families) is skipped, not an error
        # (the required fields are set to 0 by DiagnosticFactory, and 0 counts as filled)
        self.assertTrue(self.diagnostic_complete_1.family_has_any_label_filled("fruits_et_legumes"))
        # 0 counts as filled
        self.diagnostic_simple.valeur_boulangerie_france = 0
        self.assertTrue(self.diagnostic_simple.family_has_any_label_filled("boulangerie"))


class DiagnosticMealPriceQuerySetAndPropertyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen_empty = CanteenFactory(yearly_meal_count=None, skip_validations=True)
        cls.diagnostic_draft_canteen_empty = DiagnosticFactory(
            canteen=cls.canteen_empty,
            year=year_data,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
        )
        cls.diagnostic_draft_empty = DiagnosticFactory(
            canteen=CanteenFactory(yearly_meal_count=1000),
            year=year_data,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=None,
            valeur_bio=None,
        )
        Diagnostic.objects.filter(id=cls.diagnostic_draft_empty.id).update(valeur_totale=None, valeur_bio=None)
        cls.diagnostic_draft_empty.refresh_from_db()
        cls.diagnostic_draft_filled = DiagnosticFactory(
            canteen=CanteenFactory(yearly_meal_count=1000),
            year=year_data,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
        )
        cls.diagnostic_draft_2026 = DiagnosticFactory(
            canteen=CanteenFactory(yearly_meal_count=1000),
            year=2026,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            nombre_repas_an=800,
            valeur_totale=1000,
            valeur_bio=200,
        )
        with freeze_time(date_in_campaign(2024)):
            cls.canteen_groupe_teledeclared = CanteenFactory(
                production_type=Canteen.ProductionType.GROUPE, yearly_meal_count=2000
            )
            cls.canteen_satellite_teledeclared = CanteenFactory(
                production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
                groupe=cls.canteen_groupe_teledeclared,
                yearly_meal_count=1300,
            )
            cls.canteen_satellite_draft = CanteenFactory(
                production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
                groupe=cls.canteen_groupe_teledeclared,
                yearly_meal_count=700,
            )
            cls.diagnostic_groupe_teledeclared = DiagnosticFactory(
                canteen=cls.canteen_groupe_teledeclared,
                year=year_data,
                central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.APPRO,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                valeur_totale=Decimal("100000.50"),
                valeur_bio=2000,
            )
            cls.diagnostic_groupe_teledeclared.teledeclare(applicant=cls.canteen_groupe_teledeclared.managers.first())
            cls.diagnostic_satellite_teledeclared = DiagnosticFactory(
                canteen=cls.canteen_satellite_teledeclared, year=year_data, valeur_totale=None
            )
            cls.diagnostic_satellite_teledeclared.teledeclare(
                applicant=cls.canteen_satellite_teledeclared.managers.first()
            )
            cls.diagnostic_satellite_draft = DiagnosticFactory(
                canteen=cls.canteen_satellite_draft, year=year_data, valeur_totale=None
            )

    def test_canteen_yearly_meal_count_property(self):
        self.assertEqual(self.diagnostic_draft_canteen_empty.canteen_yearly_meal_count, None)
        self.assertEqual(self.diagnostic_draft_empty.canteen_yearly_meal_count, 1000)
        self.assertEqual(self.diagnostic_draft_filled.canteen_yearly_meal_count, 1000)
        self.assertEqual(self.diagnostic_groupe_teledeclared.canteen_yearly_meal_count, 2000)
        self.assertEqual(self.diagnostic_satellite_teledeclared.canteen_yearly_meal_count, 1300)
        self.assertEqual(self.diagnostic_draft_2026.canteen_yearly_meal_count, 800)

        # if canteen changes yearly_meal_count, but diagnostic is not teledeclared, take the new canteen value
        self.canteen_empty.yearly_meal_count = 500
        self.canteen_empty.save()
        self.diagnostic_draft_canteen_empty.refresh_from_db()
        self.assertEqual(self.diagnostic_draft_canteen_empty.canteen_yearly_meal_count, 500)  # updated

        # if canteen changes yearly_meal_count, but diagnostic is teledeclared, stick with the canteen_snapshot
        self.canteen_groupe_teledeclared.yearly_meal_count = 500
        self.canteen_groupe_teledeclared.save()
        self.diagnostic_groupe_teledeclared.refresh_from_db()
        self.assertEqual(self.diagnostic_groupe_teledeclared.canteen_yearly_meal_count, 2000)  # unchanged

    def test_compute_cout_repas_method(self):
        self.assertEqual(self.diagnostic_draft_canteen_empty.compute_cout_repas(), None)
        self.assertEqual(self.diagnostic_draft_canteen_empty.cout_repas, None)
        self.assertEqual(self.diagnostic_draft_empty.compute_cout_repas(), None)
        self.assertEqual(self.diagnostic_draft_empty.cout_repas, None)
        self.assertEqual(self.diagnostic_draft_filled.compute_cout_repas(), 1.0)
        self.assertEqual(self.diagnostic_draft_filled.cout_repas, 1.0)
        self.assertEqual(self.diagnostic_draft_2026.compute_cout_repas(), 1.25)
        self.assertEqual(self.diagnostic_draft_2026.cout_repas, 1.25)
        self.assertEqual(
            self.diagnostic_groupe_teledeclared.compute_cout_repas(), Decimal("50.00")
        )  # rounded (instead of 50.00025)
        self.assertEqual(self.diagnostic_groupe_teledeclared.cout_repas, Decimal("50.00"))
        self.assertEqual(self.diagnostic_satellite_teledeclared.compute_cout_repas(), None)  # valeur_totale is None
        self.assertEqual(self.diagnostic_satellite_teledeclared.cout_repas, None)  # valeur_totale is None

        # if canteen changes yearly_meal_count, but diagnostic is not teledeclared, take the new canteen value
        self.canteen_empty.yearly_meal_count = 500
        self.canteen_empty.save()
        self.diagnostic_draft_canteen_empty.refresh_from_db()
        self.assertEqual(self.diagnostic_draft_canteen_empty.compute_cout_repas(), 2.0)  # updated
        self.assertEqual(self.diagnostic_draft_canteen_empty.cout_repas, None)  # unchanged (diagnostic not re-saved)

        # if canteen changes yearly_meal_count, but diagnostic is teledeclared, stick with the canteen_snapshot
        self.canteen_groupe_teledeclared.yearly_meal_count = 500
        self.canteen_groupe_teledeclared.save()
        self.diagnostic_groupe_teledeclared.refresh_from_db()
        self.assertEqual(self.diagnostic_groupe_teledeclared.compute_cout_repas(), Decimal("50.00"))  # unchanged
        self.assertEqual(self.diagnostic_groupe_teledeclared.cout_repas, Decimal("50.00"))  # unchanged

        # if the nombre_repas_an is emptied, then set the cout_repas to None
        self.diagnostic_draft_2026.nombre_repas_an = None
        self.diagnostic_draft_2026.save()
        self.diagnostic_draft_2026.refresh_from_db()
        self.assertEqual(self.diagnostic_draft_2026.compute_cout_repas(), None)
        self.assertEqual(self.diagnostic_draft_2026.cout_repas, None)


class DiagnosticInvalidWarningQueriesTest(TestCase):
    def test_circuit_court_sup_france_query(self):
        diagnostic_complete = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_viandes_volailles_france=20,
            valeur_viandes_volailles_circuit_court=25,
        )

        diagnostic_qs = (
            Diagnostic.objects.with_label_sum("france")
            .with_label_sum("circuit_court")
            .filter(circuit_court_sup_france_query())
        )

        self.assertEqual(diagnostic_qs.count(), 1)
        self.assertIn(diagnostic_complete, diagnostic_qs)

    def test_local_sup_france_query(self):
        diagnostic_complete = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_produits_de_la_mer_france=25,
            valeur_produits_de_la_mer_local=30,
        )

        diagnostic_qs = (
            Diagnostic.objects.with_label_sum("france").with_label_sum("local").filter(local_sup_france_query())
        )

        self.assertEqual(diagnostic_qs.count(), 1)
        self.assertIn(diagnostic_complete, diagnostic_qs)

    def test_commerce_equitable_sup_bio_query(self):
        diagnostic_simple = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_bio=10,
            valeur_bio_dont_commerce_equitable=15,
        )
        diagnostic_complete = DiagnosticFactory(
            year=2025,
            canteen=CanteenFactory(),
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            valeur_viandes_volailles_bio=10,
            valeur_viandes_volailles_bio_dont_commerce_equitable=15,
        )

        diagnostic_qs = (
            Diagnostic.objects.with_label_sum("bio")
            .with_label_sum("bio_dont_commerce_equitable")
            .filter(commerce_equitable_sup_bio_query())
        )

        self.assertEqual(diagnostic_qs.count(), 2)
        self.assertIn(diagnostic_simple, diagnostic_qs)
        self.assertIn(diagnostic_complete, diagnostic_qs)


class DiagnosticModelDeleteTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, managers=[cls.user])
        cls.diagnostic = DiagnosticFactory(
            canteen=cls.canteen_site,
            year=year_data,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
            valeur_totale=1000,
            valeur_bio=200,
        )

    def test_delete_canteen(self):
        self.assertIsNotNone(self.diagnostic.canteen)
        # soft delete
        self.canteen_site.delete()
        self.diagnostic.refresh_from_db()
        self.assertIsNotNone(self.diagnostic.canteen)
        # hard delete
        self.canteen_site.hard_delete()
        self.diagnostic.refresh_from_db()
        self.assertIsNone(self.diagnostic.canteen)

    def test_delete_applicant(self):
        with freeze_time(date_in_campaign(2024)):
            self.diagnostic.teledeclare(applicant=self.user)
        self.assertIsNotNone(self.diagnostic.applicant)
        # delete
        self.user.delete()
        self.diagnostic.refresh_from_db()
        self.assertIsNone(self.diagnostic.applicant)


class DiagnosticShouldUseCentralKitchenApproTest(TestCase):
    def test_canteen_in_groupe(self):
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        DiagnosticFactory(
            canteen=canteen_groupe,
            year=2024,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.APPRO,
        )
        for production_type in [Canteen.ProductionType.ON_SITE_CENTRAL, Canteen.ProductionType.ON_SITE]:
            with self.subTest(production_type=production_type):
                canteen = CanteenFactory(production_type=production_type, groupe=canteen_groupe)
                diagnostic = DiagnosticFactory(canteen=canteen, year=2024)
                self.assertTrue(diagnostic._should_use_central_kitchen_appro())

    def test_canteen_without_groupe(self):
        for production_type in [Canteen.ProductionType.ON_SITE_CENTRAL, Canteen.ProductionType.ON_SITE]:
            with self.subTest(production_type=production_type):
                canteen = CanteenFactory(production_type=production_type)
                diagnostic = DiagnosticFactory(canteen=canteen, year=2024)
                self.assertFalse(diagnostic._should_use_central_kitchen_appro())
