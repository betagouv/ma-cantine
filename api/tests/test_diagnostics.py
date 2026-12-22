from decimal import Decimal

from django.core.management import call_command
from django.core.exceptions import BadRequest
from django.db import transaction
from django.urls import reverse
from freezegun import freeze_time
from rest_framework import status
from rest_framework.test import APITestCase

from common.tests.utils import date_after_campaign, date_before_campaign, date_in_campaign, date_in_campaign_correction
from common.utils.camelize import camelize
from api.serializers.diagnostic import V1_FIELD_ALIASES, ManagerDiagnosticSerializer
from api.tests.utils import authenticate, get_oauth2_token
from data.factories import CanteenFactory, DiagnosticFactory, UserFactory
from data.models import Diagnostic, Canteen
from data.models.creation_source import CreationSource
from data.models.definitionlocal import DefinitionLocal
from data.models.diagnostic_teledeclaration_fields import (
    DIAGNOSTIC_TYPES,
    TELEDECLARATION_YEARS,
    VOLETS,
    get_teledeclaration_fields_all,
)
from data.models.geo import Region


class DiagnosticListApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.diagnostic_2022_cancelled = DiagnosticFactory(canteen=cls.canteen, year=2022)
        with freeze_time(date_in_campaign(2022)):
            cls.diagnostic_2022_cancelled.teledeclare(applicant=cls.user)
            cls.diagnostic_2022_cancelled.cancel()
        cls.diagnostic_2021_teledeclared = DiagnosticFactory(canteen=cls.canteen, year=2021)
        with freeze_time(date_in_campaign(2021)):
            cls.diagnostic_2021_teledeclared.teledeclare(applicant=cls.user)
        cls.url = reverse("diagnostic_list_create", kwargs={"canteen_pk": cls.canteen.id})

    def test_cannot_list_diagnostics_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_list_diagnostics_if_canteen_unknown(self):
        response = self.client.get(reverse("diagnostic_list_create", kwargs={"canteen_pk": 9999}))

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_list_diagnostics_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_list_diagnostics(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        results = body["results"]
        self.assertEqual(len(results), 2)
        # ordered by year ascending
        self.assertEqual(results[0]["id"], self.diagnostic_2021_teledeclared.id)
        self.assertEqual(results[1]["id"], self.diagnostic_2022_cancelled.id)

    @authenticate
    def test_list_diagnostics_with_2020_diagnostic(self):
        """
        Diagnostics before the first teledeclaration year (2021) should not break the list
        """
        self.canteen.managers.add(authenticate.user)
        diagnostic_2020 = DiagnosticFactory(
            canteen=self.canteen,
            year=2020,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=0,
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.json()["results"]
        self.assertEqual(len(results), 3)
        self.assertEqual(results[0]["id"], diagnostic_2020.id)

        response = self.client.get(
            reverse("diagnostic_retrieve_update", kwargs={"canteen_pk": self.canteen.id, "pk": diagnostic_2020.id})
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        response = self.client.get(reverse("single_canteen", kwargs={"pk": self.canteen.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_list_diagnostics_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        results = body["results"]
        self.assertEqual(len(results), 2)


class DiagnosticCreateApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.url = reverse("diagnostic_list_create", kwargs={"canteen_pk": cls.canteen.id})
        cls.DIAGNOSTIC_PAYLOAD = {"year": 2021}

    def test_cannot_create_diagnostic_if_unauthenticated(self):
        response = self.client.post(self.url, self.DIAGNOSTIC_PAYLOAD)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_create_diagnostic_if_canteen_does_not_exist(self):
        url = reverse("diagnostic_list_create", kwargs={"canteen_pk": 9999})
        response = self.client.post(url, self.DIAGNOSTIC_PAYLOAD)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_create_diagnostic_if_not_canteen_manager(self):
        response = self.client.post(self.url, self.DIAGNOSTIC_PAYLOAD)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_create_empty_diagnostic(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.post(self.url, {})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @authenticate
    def test_can_create_minimal_diagnostic(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.post(self.url, self.DIAGNOSTIC_PAYLOAD)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        diagnostic = Diagnostic.objects.first()
        self.assertEqual(diagnostic.canteen, self.canteen)
        self.assertEqual(diagnostic.year, 2021)

    def test_can_create_minimal_diagnostic_via_oauth2(self):
        user, token = get_oauth2_token("canteen:write")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.post(self.url, self.DIAGNOSTIC_PAYLOAD)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        diagnostic = Diagnostic.objects.first()
        self.assertEqual(diagnostic.canteen, self.canteen)
        self.assertEqual(diagnostic.year, 2021)
        self.assertEqual(diagnostic.creation_user, user)
        self.assertEqual(diagnostic.creation_source, CreationSource.API)
        self.assertEqual(diagnostic.creation_source_api_oauth2_application, token.application)
        diagnostic_history = diagnostic.history.first()
        self.assertEqual(diagnostic_history.history_source, CreationSource.API)
        self.assertEqual(diagnostic_history.history_source_api_oauth2_application, token.application)

    def test_cannot_create_diagnostic_via_oauth2_without_canteen_write_scope(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.post(self.url, self.DIAGNOSTIC_PAYLOAD)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Diagnostic.objects.count(), 0)

    @authenticate
    def test_can_create_diagnostic_creation_user_and_source(self):
        self.canteen.managers.add(authenticate.user)

        # from the APP
        payload = {**self.DIAGNOSTIC_PAYLOAD, "creation_source": "APP"}
        response = self.client.post(self.url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        self.assertNotIn("creationUser", body)
        self.assertNotIn("creationSource", body)
        self.assertNotIn("creationSourceApiOauth2Application", body)
        diagnostic = Diagnostic.objects.first()
        self.assertEqual(diagnostic.creation_user, authenticate.user)
        self.assertEqual(diagnostic.creation_source, CreationSource.APP)
        self.assertEqual(diagnostic.creation_source_api_oauth2_application, None)
        diagnostic_history = diagnostic.history.first()
        self.assertEqual(diagnostic_history.history_source, CreationSource.APP)
        self.assertEqual(diagnostic_history.history_source_api_oauth2_application, None)

        # cleanup
        Diagnostic.objects.all().delete()

        # defaults to API
        response = self.client.post(self.url, self.DIAGNOSTIC_PAYLOAD)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        self.assertNotIn("creationUser", body)
        self.assertNotIn("creationSource", body)
        self.assertNotIn("creationSourceApiOauth2Application", body)
        diagnostic = Diagnostic.objects.first()
        self.assertEqual(diagnostic.creation_user, authenticate.user)
        self.assertEqual(diagnostic.creation_source, CreationSource.API)
        self.assertEqual(diagnostic.creation_source_api_oauth2_application, None)
        diagnostic_history = diagnostic.history.first()
        self.assertEqual(diagnostic_history.history_source, CreationSource.APP)
        self.assertEqual(diagnostic_history.history_source_api_oauth2_application, None)

        # cleanup
        Diagnostic.objects.all().delete()

        # returns a 404 if the creation_source is not valid
        payload = {**self.DIAGNOSTIC_PAYLOAD, "creation_source": "UNKNOWN"}
        response = self.client.post(self.url, payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @authenticate
    def test_can_create_diagnostic_with_tracking_info(self):
        self.canteen.managers.add(authenticate.user)

        payload = {
            **self.DIAGNOSTIC_PAYLOAD,
            "creation_mtm_source": "mtm_source_value",
            "creation_mtm_campaign": "mtm_campaign_value",
            "creation_mtm_medium": "mtm_medium_value",
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        self.assertNotIn("creation_mtm_source", body)
        self.assertNotIn("creation_mtm_campaign", body)
        self.assertNotIn("creation_mtm_medium", body)
        diagnostic = Diagnostic.objects.first()
        self.assertEqual(diagnostic.creation_mtm_source, "mtm_source_value")
        self.assertEqual(diagnostic.creation_mtm_campaign, "mtm_campaign_value")
        self.assertEqual(diagnostic.creation_mtm_medium, "mtm_medium_value")

    @authenticate
    def test_can_create_full_diagnostic(self):
        """
        When calling this API on a canteen that the user manages
        we expect a diagnostic to be created
        """
        self.canteen.managers.add(authenticate.user)

        payload = {
            "year": 2021,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
            "valeur_bio": 1000,
            "valeur_siqo": 3000,
            "valeur_totale": 10000,
            "has_waste_diagnostic": True,
            "has_waste_plan": False,
            "waste_actions": ["INSCRIPTION", "AWARENESS"],
            "other_waste_action": "We compost things",
            "has_donation_agreement": False,
            "has_waste_measures": True,
            "duration_leftovers_measurement": 30,
            "bread_leftovers": 10.1,
            "served_leftovers": 20.2,
            "unserved_leftovers": 30.3,
            "side_leftovers": 40.4,
            "donation_frequency": 50,
            "donation_quantity": 60.6,
            "donation_food_type": "We donate bread and cheese",
            "other_waste_comments": "We do our best",
            "has_diversification_plan": True,
            "diversification_plan_actions": ["PRODUCTS", "TRAINING"],
            "service_type": "MULTIPLE_SELF",
            "vegetarian_weekly_recurrence": "DAILY",
            "vegetarian_menu_type": "UNIQUE",
            "vegetarian_menu_bases": ["GRAIN", "READYMADE", "CHEESE"],
            "cooking_plastic_substituted": True,
            "serving_plastic_substituted": False,
            "plastic_bottles_substituted": True,
            "plastic_tableware_substituted": False,
            "communication_supports": ["DISPLAY", "DIGITAL"],
            "other_communication_support": "We put on plays",
            "communication_support_url": "https://example.com",
            "communicates_on_food_plan": True,
            "communicates_on_food_quality": True,
            "communication_frequency": "YEARLY",
            # detailed value fields
            "valeur_viandes_volailles_bio": 10,
            "valeur_produits_de_la_mer_bio": 10,
            "valeur_fruits_et_legumes_bio": 10,
            "valeur_charcuterie_bio": 10,
            "valeur_produits_laitiers_bio": 10,
            "valeur_boulangerie_bio": 10,
            "valeur_boissons_bio": 10,
            "valeur_autres_bio": 10,
            "valeur_viandes_volailles_label_rouge": 10,
            "valeur_produits_de_la_mer_label_rouge": 10,
            "valeur_fruits_et_legumes_label_rouge": 10,
            "valeur_charcuterie_label_rouge": 10,
            "valeur_produits_laitiers_label_rouge": 10,
            "valeur_boulangerie_label_rouge": 10,
            "valeur_boissons_label_rouge": 10,
            "valeur_autres_label_rouge": 10,
            "valeur_viandes_volailles_aocaop_igp_stg": 10,
            "valeur_produits_de_la_mer_aocaop_igp_stg": 10,
            "valeur_fruits_et_legumes_aocaop_igp_stg": 10,
            "valeur_charcuterie_aocaop_igp_stg": 10,
            "valeur_produits_laitiers_aocaop_igp_stg": 10,
            "valeur_boulangerie_aocaop_igp_stg": 10,
            "valeur_boissons_aocaop_igp_stg": 10,
            "valeur_autres_aocaop_igp_stg": 10,
            "valeur_viandes_volailles_hve": 10,
            "valeur_produits_de_la_mer_hve": 10,
            "valeur_fruits_et_legumes_hve": 10,
            "valeur_charcuterie_hve": 10,
            "valeur_produits_laitiers_hve": 10,
            "valeur_boulangerie_hve": 10,
            "valeur_boissons_hve": 10,
            "valeur_autres_hve": 10,
            "valeur_viandes_volailles_peche_durable": 10,
            "valeur_produits_de_la_mer_peche_durable": 10,
            "valeur_fruits_et_legumes_peche_durable": 10,
            "valeur_charcuterie_peche_durable": 10,
            "valeur_produits_laitiers_peche_durable": 10,
            "valeur_boulangerie_peche_durable": 10,
            "valeur_boissons_peche_durable": 10,
            "valeur_autres_peche_durable": 10,
            "valeur_viandes_volailles_rup": 10,
            "valeur_produits_de_la_mer_rup": 10,
            "valeur_fruits_et_legumes_rup": 10,
            "valeur_charcuterie_rup": 10,
            "valeur_produits_laitiers_rup": 10,
            "valeur_boulangerie_rup": 10,
            "valeur_boissons_rup": 10,
            "valeur_autres_rup": 10,
            "valeur_viandes_volailles_commerce_equitable": 10,
            "valeur_produits_de_la_mer_commerce_equitable": 10,
            "valeur_fruits_et_legumes_commerce_equitable": 10,
            "valeur_charcuterie_commerce_equitable": 10,
            "valeur_produits_laitiers_commerce_equitable": 10,
            "valeur_boulangerie_commerce_equitable": 10,
            "valeur_boissons_commerce_equitable": 10,
            "valeur_autres_commerce_equitable": 10,
            "valeur_viandes_volailles_fermier": 10,
            "valeur_produits_de_la_mer_fermier": 10,
            "valeur_fruits_et_legumes_fermier": 10,
            "valeur_charcuterie_fermier": 10,
            "valeur_produits_laitiers_fermier": 10,
            "valeur_boulangerie_fermier": 10,
            "valeur_boissons_fermier": 10,
            "valeur_autres_fermier": 10,
            "valeur_viandes_volailles_externalites": 10,
            "valeur_produits_de_la_mer_externalites": 10,
            "valeur_fruits_et_legumes_externalites": 10,
            "valeur_charcuterie_externalites": 10,
            "valeur_produits_laitiers_externalites": 10,
            "valeur_boulangerie_externalites": 10,
            "valeur_boissons_externalites": 10,
            "valeur_autres_externalites": 10,
            "valeur_viandes_volailles_performance": 10,
            "valeur_produits_de_la_mer_performance": 10,
            "valeur_fruits_et_legumes_performance": 10,
            "valeur_charcuterie_performance": 10,
            "valeur_produits_laitiers_performance": 10,
            "valeur_boulangerie_performance": 10,
            "valeur_boissons_performance": 10,
            "valeur_autres_performance": 10,
            "valeur_viandes_volailles_non_egalim": 10,
            "valeur_produits_de_la_mer_non_egalim": 10,
            "valeur_fruits_et_legumes_non_egalim": 10,
            "valeur_charcuterie_non_egalim": 10,
            "valeur_produits_laitiers_non_egalim": 10,
            "valeur_boulangerie_non_egalim": 10,
            "valeur_boissons_non_egalim": 10,
            "valeur_autres_non_egalim": 10,
            "valeur_viandes_volailles_france": 10,
            "valeur_produits_de_la_mer_france": 10,
            "valeur_fruits_et_legumes_france": 10,
            "valeur_charcuterie_france": 10,
            "valeur_produits_laitiers_france": 10,
            "valeur_boulangerie_france": 10,
            "valeur_boissons_france": 10,
            "valeur_autres_france": 10,
            "valeur_viandes_volailles_circuit_court": 10,
            "valeur_produits_de_la_mer_circuit_court": 10,
            "valeur_fruits_et_legumes_circuit_court": 10,
            "valeur_charcuterie_circuit_court": 10,
            "valeur_produits_laitiers_circuit_court": 10,
            "valeur_boulangerie_circuit_court": 10,
            "valeur_boissons_circuit_court": 10,
            "valeur_autres_circuit_court": 10,
            "valeur_viandes_volailles_local": 10,
            "valeur_produits_de_la_mer_local": 10,
            "valeur_fruits_et_legumes_local": 10,
            "valeur_charcuterie_local": 10,
            "valeur_produits_laitiers_local": 10,
            "valeur_boulangerie_local": 10,
            "valeur_boissons_local": 10,
            "valeur_autres_local": 10,
            # end of detailed value fields
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        diagnostic = Diagnostic.objects.get(canteen__id=self.canteen.id)
        self.assertEqual(diagnostic.year, 2021)
        self.assertTrue(diagnostic.plastique_contenant_cuisson_remplace)
        self.assertFalse(diagnostic.plastique_ustensile_remplace)
        self.assertFalse(diagnostic.dons_convention)
        self.assertIn("SENSIBILISATION", diagnostic.actions_gaspillage_realisees)
        self.assertEqual(diagnostic.dechets_mesure_duree, 30)
        # v1 English values are stored with their French value
        self.assertIn("FORMATION", diagnostic.plan_diversification_actions)
        self.assertEqual(diagnostic.service_type, "CHOIX_MULTIPLE_LIBRE_SERVICE")
        self.assertEqual(diagnostic.menu_vegetarien_frequence, "QUOTIDIEN")
        self.assertIn("CEREALES_LEGUMINEUSES", diagnostic.menu_vegetarien_bases)
        self.assertIn("FROMAGE", diagnostic.menu_vegetarien_bases)
        self.assertEqual(diagnostic.dons_quantite, Decimal("60.6"))
        self.assertEqual(diagnostic.information_frequence, "ANNUELLE")
        self.assertEqual(diagnostic.information_supports, ["AFFICHAGE", "ELECTRONIQUE"])
        self.assertTrue(diagnostic.information_qualite_durable)
        self.assertEqual(diagnostic.creation_source, CreationSource.API)
        self.assertEqual(diagnostic.label_sum("bio"), 80)
        self.assertEqual(diagnostic.label_sum("label_rouge"), 80)
        self.assertEqual(diagnostic.label_sum("aocaop_igp_stg"), 80)
        self.assertEqual(diagnostic.label_sum("hve"), 80)
        self.assertEqual(diagnostic.label_sum("peche_durable"), 80)
        self.assertEqual(diagnostic.label_sum("rup"), 80)
        self.assertEqual(diagnostic.label_sum("commerce_equitable"), 80)
        self.assertEqual(diagnostic.label_sum("fermier"), 80)
        self.assertEqual(diagnostic.label_sum("externalites"), 80)
        self.assertEqual(diagnostic.label_sum("performance"), 80)
        self.assertEqual(diagnostic.label_sum("france"), 80)
        self.assertEqual(diagnostic.label_sum("circuit_court"), 80)
        self.assertEqual(diagnostic.label_sum("local"), 80)
        self.assertEqual(diagnostic.family_sum("viandes_volailles"), 110)
        self.assertEqual(diagnostic.family_sum("produits_de_la_mer"), 110)
        self.assertEqual(diagnostic.family_sum("fruits_et_legumes"), 110)
        self.assertEqual(diagnostic.family_sum("charcuterie"), 110)
        self.assertEqual(diagnostic.family_sum("produits_laitiers"), 110)
        self.assertEqual(diagnostic.family_sum("boulangerie"), 110)
        self.assertEqual(diagnostic.family_sum("boissons"), 110)
        self.assertEqual(diagnostic.family_sum("autres"), 110)

    @authenticate
    def test_can_create_diagnostic_generated_from_purchases(self):
        self.canteen.managers.add(authenticate.user)

        # defaults to False, and is readable in the response (unlike creation_source & co)
        response = self.client.post(self.url, self.DIAGNOSTIC_PAYLOAD)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        self.assertEqual(body["generatedFromPurchases"], False)
        diagnostic = Diagnostic.objects.first()
        self.assertEqual(diagnostic.generated_from_purchases, False)

        # editable (unlike generated_from_groupe_diagnostic, which is read-only)
        payload = {**self.DIAGNOSTIC_PAYLOAD, "year": 2022, "generated_from_purchases": True}
        response = self.client.post(self.url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        self.assertEqual(body["generatedFromPurchases"], True)
        diagnostic = Diagnostic.objects.get(year=2022)
        self.assertEqual(diagnostic.generated_from_purchases, True)

    # Tests for unit conversion for total_leftovers. This is because the field was first
    # made in ton but then it was decided that it is best for the users to work in kg
    # for consistency.
    @authenticate
    def test_total_leftovers_conversion_create_diagnostic(self):
        """
        On CREATE, total_leftovers should be converted from kg to ton
        """
        self.canteen.managers.add(authenticate.user)

        payload = {
            **self.DIAGNOSTIC_PAYLOAD,
            "total_leftovers": 1234.56,
        }
        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        diagnostic = Diagnostic.objects.get(canteen__id=self.canteen.id)
        self.assertEqual(diagnostic.dechets_total, Decimal("1.23456"))

    @authenticate
    def test_cannot_create_diagnostic_if_already_exists(self):
        """
        Shouldn't be able to add a diagnostic with the same canteen, year and value for generated_from_groupe_diagnostic"
        as an existing diagnostic
        """
        self.canteen.managers.add(authenticate.user)

        payload = {**self.DIAGNOSTIC_PAYLOAD, "generated_from_groupe_diagnostic": False, "valeur_bio": 10}
        self.client.post(self.url, payload)

        try:
            with transaction.atomic():
                payload = {**self.DIAGNOSTIC_PAYLOAD, "generated_from_groupe_diagnostic": False, "valeur_bio": 1000}
                response = self.client.post(self.url, payload)
        except BadRequest:
            pass

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        diagnostic = Diagnostic.objects.get(canteen__id=self.canteen.id)
        self.assertEqual(diagnostic.valeur_bio, 10)

    @authenticate
    def test_can_create_diagnostic_with_bad_total(self):
        """
        We do these checks in /check & /teledeclaration/create
        """
        self.canteen.managers.add(authenticate.user)

        payload = {
            **self.DIAGNOSTIC_PAYLOAD,
            "valeur_bio": 1000,
            "valeur_siqo": 1000,
            "valeur_egalim_autres": 1000,
            "valeur_totale": 2000,
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    @authenticate
    def test_create_diagnostic_with_new_fields_2026(self):
        self.canteen.managers.add(authenticate.user)

        payload = {
            "year": 2026,
            "diagnostic_type": Diagnostic.DiagnosticType.COMPLETE,
            "nombre_repas_an": 1000,
            "valeur_totale": 10000,
            # valeur_famille
            "valeur_fruits_et_legumes": 100,
            "valeur_charcuterie": 100,
            "valeur_produits_laitiers": 100,
            "valeur_boulangerie": 100,
            "valeur_boissons": 100,
            "valeur_autres": 100,
            # valeur_label (non egalim)
            "valeur_europe": 100,
            "valeur_france": 100,
            "valeur_circuit_court": 100,
            "valeur_local": 100,
            # aocaop_igp_stg was split
            "valeur_viandes_volailles_aocaop": 10,
            "valeur_produits_de_la_mer_aocaop": 10,
            "valeur_fruits_et_legumes_aocaop": 10,
            "valeur_charcuterie_aocaop": 10,
            "valeur_produits_laitiers_aocaop": 10,
            "valeur_boulangerie_aocaop": 10,
            "valeur_boissons_aocaop": 10,
            "valeur_autres_aocaop": 10,
            "valeur_viandes_volailles_igp": 10,
            "valeur_produits_de_la_mer_igp": 10,
            "valeur_fruits_et_legumes_igp": 10,
            "valeur_charcuterie_igp": 10,
            "valeur_produits_laitiers_igp": 10,
            "valeur_boulangerie_igp": 10,
            "valeur_boissons_igp": 10,
            "valeur_autres_igp": 10,
            "valeur_viandes_volailles_stg": 10,
            "valeur_produits_de_la_mer_stg": 10,
            "valeur_fruits_et_legumes_stg": 10,
            "valeur_charcuterie_stg": 10,
            "valeur_produits_laitiers_stg": 10,
            "valeur_boulangerie_stg": 10,
            "valeur_boissons_stg": 10,
            "valeur_autres_stg": 10,
            # valeur_famille_peche_durable
            "valeur_produits_de_la_mer_peche_durable": 10,
            # valeur_famille_fermier
            "valeur_produits_de_la_mer_fermier": 10,
            "valeur_fruits_et_legumes_fermier": 10,
            "valeur_boulangerie_fermier": 10,
            "valeur_boissons_fermier": 10,
            "valeur_autres_fermier": 10,
            # valeur_famille_europe
            "valeur_viandes_volailles_europe": 10,
            "valeur_produits_de_la_mer_europe": 10,
            "valeur_fruits_et_legumes_europe": 10,
            "valeur_charcuterie_europe": 10,
            "valeur_produits_laitiers_europe": 10,
            "valeur_boulangerie_europe": 10,
            "valeur_boissons_europe": 10,
            "valeur_autres_europe": 10,
            # definition_local
            "definition_local": DefinitionLocal.KM,
            "definition_local_km": 5,
        }
        response = self.client.post(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        # appro fields
        for field_name in payload.keys():
            self.assertEqual(body[camelize(field_name)], payload[field_name])
        # computed fields
        self.assertEqual(body["coutRepas"], 10)


class DiagnosticTeledeclarationFieldsCoherenceTest(APITestCase):
    def test_teledeclaration_fields_are_all_covered_by_the_manager_serializer(self):
        """
        Regression test: every TD field declared in the registry (get_teledeclaration_fields_all)
        for a given year & diagnostic_type must have a matching field on ManagerDiagnosticSerializer,
        otherwise it can be saved via import/teledeclaration but not via the manager-facing API.
        """
        # v1 English names are mapped back to their model field (see V1_FIELD_ALIASES)
        serializer_fields = {
            V1_FIELD_ALIASES.get(field_name, field_name) for field_name in ManagerDiagnosticSerializer().get_fields()
        }
        for year in TELEDECLARATION_YEARS:
            for diagnostic_type in DIAGNOSTIC_TYPES:
                with self.subTest(year=year, diagnostic_type=diagnostic_type):
                    fields = set(get_teledeclaration_fields_all(year, "APPROVISIONNEMENT", diagnostic_type))
                    self.assertEqual(fields - serializer_fields, set())
            for volet in VOLETS:
                if volet == "APPROVISIONNEMENT":
                    continue
                with self.subTest(year=year, volet=volet):
                    fields = set(get_teledeclaration_fields_all(year, volet))
                    self.assertEqual(fields - serializer_fields, set())


class DiagnosticDetailApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.diagnostic = DiagnosticFactory(year=2025, canteen=cls.canteen)
        cls.url = reverse(
            "diagnostic_retrieve_update",
            kwargs={"canteen_pk": cls.diagnostic.canteen.id, "pk": cls.diagnostic.id},
        )

    def test_cannot_retrieve_diagnostic_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_retrieve_diagnostic_if_canteen_unknown(self):
        response = self.client.get(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": 9999, "pk": self.diagnostic.id},
            )
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_retrieve_diagnostic_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_retrieve_diagnostic_if_diagnostic_unknown(self):
        self.diagnostic.canteen.managers.add(authenticate.user)

        response = self.client.get(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": self.diagnostic.canteen.id, "pk": 9999},
            )
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_retrieve_diagnostic(self):
        self.diagnostic.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["id"], self.diagnostic.id)
        self.assertEqual(body["year"], 2025)
        self.assertEqual(body["canteenId"], self.canteen.id)
        self.assertEqual(body["isFilledApprovisionnement"], body["isFilled"])
        self.assertTrue(body["isFilledGaspillage"])
        self.assertTrue(body["isFilledDiversification"])
        self.assertTrue(body["isFilledPlastique"])
        self.assertTrue(body["isFilledInformation"])

    def test_retrieve_diagnostic_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.diagnostic.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["id"], self.diagnostic.id)
        self.assertEqual(body["year"], 2025)
        self.assertEqual(body["canteenId"], self.canteen.id)


class DiagnosticUpdateApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.diagnostic = DiagnosticFactory(
            year=2025, canteen=cls.canteen, creation_user=cls.user, creation_source=CreationSource.APP
        )
        cls.url = reverse(
            "diagnostic_retrieve_update",
            kwargs={"canteen_pk": cls.diagnostic.canteen.id, "pk": cls.diagnostic.id},
        )

    @authenticate
    def test_cannot_update_diagnostic_with_put(self):
        self.diagnostic.canteen.managers.add(authenticate.user)

        payload = {"year": 2021}
        response = self.client.put(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_cannot_update_diagnostic_if_unauthenticated(self):
        payload = {"year": 2021}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.year, 2025)

    @authenticate
    def test_cannot_update_diagnostic_if_canteen_does_not_exist(self):
        payload = {"year": 2021}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": 9999, "pk": self.diagnostic.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.year, 2025)

    @authenticate
    def test_cannot_update_diagnostic_if_not_canteen_manager(self):
        payload = {"year": 2021}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.year, 2025)

    @authenticate
    def test_cannot_update_diagnostic_if_diagnostic_does_not_exist(self):
        self.diagnostic.canteen.managers.add(authenticate.user)

        payload = {"year": 2021}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": self.diagnostic.canteen.id, "pk": 9999},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.year, 2025)

    @authenticate
    def test_cannot_update_diagnostic_if_not_corresponding_canteen(self):
        canteen_other = CanteenFactory()
        diagnostic_other = DiagnosticFactory(canteen=canteen_other)
        self.canteen.managers.add(authenticate.user)

        payload = {"year": 2021}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": self.diagnostic.canteen.id, "pk": diagnostic_other.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

        # even if the user manages canteen_other
        canteen_other.managers.add(authenticate.user)

        payload = {"year": 2021}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": self.diagnostic.canteen.id, "pk": diagnostic_other.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_can_update_diagnostic(self):
        self.diagnostic.canteen.managers.add(authenticate.user)

        payload = {"year": 2021}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.year, 2021)

    @authenticate
    def test_can_update_diagnostic_generated_from_purchases(self):
        self.diagnostic.canteen.managers.add(authenticate.user)
        self.assertEqual(self.diagnostic.generated_from_purchases, False)

        payload = {"generated_from_purchases": True}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["generatedFromPurchases"], True)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.generated_from_purchases, True)

    @authenticate
    def test_can_update_diagnostic_with_v1_field_names(self):
        """
        v1 keeps the English names (& choice values) of the fields renamed in French (used by the Vue 2 tunnel)
        """
        self.diagnostic.canteen.managers.add(authenticate.user)

        payload = {
            "has_diversification_plan": True,
            "vegetarian_weekly_recurrence": "DAILY",
            "vegetarian_menu_bases": ["GRAIN", "SOY"],
            "communication_supports": ["DISPLAY", "WEBSITE"],
            "communication_frequency": "LESS_THAN_YEARLY",
            "communicates_on_food_quality": True,
            "plastic_bottles_substituted": True,
        }
        response = self.client.patch(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["hasDiversificationPlan"], True)
        self.assertEqual(body["vegetarianWeeklyRecurrence"], "DAILY")
        self.assertEqual(body["vegetarianMenuBases"], ["GRAIN", "SOY"])
        self.assertNotIn("planDiversificationEnPlace", body)
        self.assertNotIn("menuVegetarienFrequence", body)
        self.assertEqual(body["communicationSupports"], ["DISPLAY", "WEBSITE"])
        self.assertEqual(body["communicationFrequency"], "LESS_THAN_YEARLY")
        self.assertEqual(body["communicatesOnFoodQuality"], True)
        self.assertNotIn("informationSupports", body)
        self.assertEqual(body["plasticBottlesSubstituted"], True)
        self.assertNotIn("plastiqueBouteilleRemplace", body)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.plan_diversification_en_place, True)
        self.assertEqual(self.diagnostic.menu_vegetarien_frequence, Diagnostic.MenuVegetarienFrequence.QUOTIDIEN)
        self.assertEqual(
            self.diagnostic.menu_vegetarien_bases,
            [Diagnostic.MenuVegetarienBase.CEREALES_LEGUMINEUSES, Diagnostic.MenuVegetarienBase.SOJA],
        )
        self.assertEqual(
            self.diagnostic.information_supports,
            [Diagnostic.InformationSupport.AFFICHAGE, Diagnostic.InformationSupport.SITE_INTERNET],
        )
        self.assertEqual(self.diagnostic.information_frequence, Diagnostic.InformationFrequence.MOINS_QUE_ANNUELLE)
        self.assertEqual(self.diagnostic.information_qualite_durable, True)
        self.assertEqual(self.diagnostic.plastique_bouteille_remplace, True)

    def test_can_update_diagnostic_via_oauth2(self):
        user, token = get_oauth2_token("canteen:write")
        self.diagnostic.canteen.managers.add(user)

        payload = {"year": 2021}
        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_cannot_update_diagnostic_via_oauth2_without_canteen_write_scope(self):
        user, token = get_oauth2_token("canteen:read")
        self.diagnostic.canteen.managers.add(user)
        year = self.diagnostic.year

        payload = {"year": year + 1}
        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.year, year)

    @authenticate
    def test_can_update_diagnostic_does_not_update_creation_user_and_source(self):
        self.diagnostic.canteen.managers.add(authenticate.user)
        self.assertEqual(self.diagnostic.creation_user, self.user)
        self.assertEqual(self.diagnostic.creation_source, CreationSource.APP)
        self.assertEqual(self.diagnostic.creation_source_api_oauth2_application, None)
        diagnostic_history = self.diagnostic.history.first()
        self.assertEqual(diagnostic_history.history_source, None)
        self.assertEqual(diagnostic_history.history_source_api_oauth2_application, None)

        payload = {"year": 2021, "creationSource": CreationSource.API}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.creation_user, self.user)  # unchanged
        self.assertEqual(self.diagnostic.creation_source, CreationSource.APP)  # unchanged
        self.assertEqual(self.diagnostic.creation_source_api_oauth2_application, None)  # unchanged
        diagnostic_history = self.diagnostic.history.first()
        self.assertEqual(diagnostic_history.history_source, CreationSource.APP)  # filled
        self.assertEqual(diagnostic_history.history_source_api_oauth2_application, None)  # filled

    @authenticate
    def test_cannot_update_diagnostic_tracking_info(self):
        self.diagnostic.canteen.managers.add(authenticate.user)
        self.assertEqual(self.diagnostic.creation_mtm_source, None)
        self.assertEqual(self.diagnostic.creation_mtm_campaign, None)
        self.assertEqual(self.diagnostic.creation_mtm_medium, None)

        payload = {
            "year": 2021,
            "creation_mtm_source": "mtm_source_value",
            "creation_mtm_campaign": "mtm_campaign_value",
            "creation_mtm_medium": "mtm_medium_value",
        }
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertNotIn("creation_mtm_source", body)
        self.assertNotIn("creation_mtm_campaign", body)
        self.assertNotIn("creation_mtm_medium", body)
        self.diagnostic.refresh_from_db()
        self.assertEqual(self.diagnostic.year, 2021)
        self.assertIsNone(self.diagnostic.creation_mtm_source)
        self.assertIsNone(self.diagnostic.creation_mtm_campaign)
        self.assertIsNone(self.diagnostic.creation_mtm_medium)

    @authenticate
    def test_cannot_update_central_kitchen_diagnostic_mode(self):
        """
        Legacy field (until 2025): read-only
        """
        self.diagnostic.canteen.managers.add(authenticate.user)
        self.assertIsNone(self.diagnostic.central_kitchen_diagnostic_mode)

        payload = {"centralKitchenDiagnosticMode": Diagnostic.CentralKitchenDiagnosticMode.ALL}
        response = self.client.patch(self.url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsNone(response.json()["centralKitchenDiagnosticMode"])
        self.diagnostic.refresh_from_db()
        self.assertIsNone(self.diagnostic.central_kitchen_diagnostic_mode)

    @authenticate
    def test_can_update_diagnostic_with_bad_total(self):
        """
        We do these checks in /check & /teledeclaration/create
        """
        diagnostic = DiagnosticFactory(
            year=2025,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=10,
            valeur_bio=5,
            valeur_siqo=2,
        )
        diagnostic.canteen.managers.add(authenticate.user)

        payload = {"valeur_siqo": 999}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_siqo, 999)

    @authenticate
    def test_total_leftovers_conversion_update_diagnostic(self):
        """
        On UPDATE, total_leftovers should be converted from kg to ton
        """
        canteen = CanteenFactory(managers=[authenticate.user])
        diagnostic = DiagnosticFactory(canteen=canteen, dechets_total=Decimal("1.23456"))

        payload = {"total_leftovers": 6666.66}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
            ),
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.dechets_total, Decimal("6.66666"))

    @authenticate
    def test_total_leftovers_conversion_update_diagnostic_no_conversion(self):
        """
        On UPDATE, total_leftovers should be converted from kg to ton
        """
        canteen = CanteenFactory(managers=[authenticate.user])
        diagnostic = DiagnosticFactory(canteen=canteen, dechets_total=Decimal("1.23456"))

        payload = {"bread_leftovers": 100}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.dechets_total, Decimal("1.23456"))
        self.assertEqual(diagnostic.dechets_pain, Decimal("100"))

    @authenticate
    def test_total_leftovers_conversion_update_diagnostic_bad_values(self):
        """
        Should return reasonable error if the given value of total leftovers fails validation
        """
        canteen = CanteenFactory(managers=[authenticate.user])
        diagnostic = DiagnosticFactory(canteen=canteen, dechets_total=Decimal("1.23456"))

        payload = {"total_leftovers": 6666.666}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
            ),
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        errors = response.json()
        self.assertEqual(
            errors["totalLeftovers"][0], "Assurez-vous qu'il n'y a pas plus de 2 chiffres après la virgule."
        )
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.dechets_total, Decimal("1.23456"))

        payload = {"total_leftovers": "this shouldn't be a string"}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        errors = response.json()
        self.assertEqual(errors["totalLeftovers"][0], "Assurez-vous que cette valeur est un chiffre décimal.")
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.dechets_total, Decimal("1.23456"))

    @freeze_time(date_in_campaign(2024))
    @authenticate
    def test_can_update_editable_volet_fields_of_diagnostic_teledeclared(self):
        diagnostic = DiagnosticFactory(
            year=2024, plan_gaspillage_en_place=False, status=Diagnostic.DiagnosticStatus.SUBMITTED
        )
        diagnostic.canteen.managers.add(authenticate.user)
        url = reverse("diagnostic_retrieve_update", kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id})

        response = self.client.patch(url, {"hasWastePlan": True, "tunnelWaste": "fin"}, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        diagnostic.refresh_from_db()
        self.assertTrue(diagnostic.plan_gaspillage_en_place)
        self.assertEqual(diagnostic.tunnel_waste, "fin")
        self.assertTrue(diagnostic.is_teledeclared)  # unchanged

    @freeze_time(date_in_campaign(2024))
    @authenticate
    def test_cannot_update_locked_fields_of_diagnostic_teledeclared(self):
        diagnostic = DiagnosticFactory(
            year=2024, valeur_totale=1000, plan_gaspillage_en_place=False, status=Diagnostic.DiagnosticStatus.SUBMITTED
        )
        diagnostic.canteen.managers.add(authenticate.user)
        url = reverse("diagnostic_retrieve_update", kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id})

        response = self.client.patch(url, {"valeurTotale": 1, "hasWastePlan": True}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("valeurTotale", response.json())
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_totale, 1000)
        self.assertFalse(diagnostic.plan_gaspillage_en_place)  # the whole update is rejected

    @freeze_time(date_after_campaign(2024))
    @authenticate
    def test_cannot_update_diagnostic_teledeclared_outside_of_the_campaign(self):
        diagnostic = DiagnosticFactory(
            year=2024, plan_gaspillage_en_place=False, status=Diagnostic.DiagnosticStatus.SUBMITTED
        )
        diagnostic.canteen.managers.add(authenticate.user)
        url = reverse("diagnostic_retrieve_update", kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id})

        response = self.client.patch(url, {"hasWastePlan": True}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("hors de la période de la campagne", str(response.json()))
        diagnostic.refresh_from_db()
        self.assertFalse(diagnostic.plan_gaspillage_en_place)

    @authenticate
    def test_can_update_diagnostic_cancelled(self):
        diagnostic = DiagnosticFactory(year=2021)
        diagnostic.canteen.managers.add(authenticate.user)
        with freeze_time(date_in_campaign(2021)):
            diagnostic.teledeclare(applicant=authenticate.user)
            diagnostic.cancel()

        payload = {"year": 2021}
        response = self.client.patch(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.year, 2021)

    @authenticate
    def test_can_update_cancelled_diagnostic_during_correction_campaign(self):
        """
        A diagnostic can be edited during the correction campaign if its teledeclaration has been cancelled
        """
        diagnostic = DiagnosticFactory(year=2024, service_type=Diagnostic.ServiceType.MENU_UNIQUE)
        diagnostic.canteen.managers.add(authenticate.user)
        with freeze_time(date_in_campaign(2024)):
            diagnostic.teledeclare(applicant=authenticate.user)

        with freeze_time(date_in_campaign_correction(2024)):
            diagnostic.cancel()
            self.assertEqual(diagnostic.status, Diagnostic.DiagnosticStatus.CORRECTION)

            payload = {"service_type": "MULTIPLE_SELF"}  # v1 value
            response = self.client.patch(
                reverse(
                    "diagnostic_retrieve_update",
                    kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
                ),
                payload,
            )

            self.assertEqual(response.status_code, status.HTTP_200_OK)
            diagnostic.refresh_from_db()
            self.assertEqual(diagnostic.service_type, Diagnostic.ServiceType.CHOIX_MULTIPLE_LIBRE_SERVICE)


class DiagnosticDeleteApiTest(APITestCase):
    @authenticate
    def test_cannot_delete_diagnostic(self):
        diagnostic = DiagnosticFactory(year=2025)
        diagnostic.canteen.managers.add(authenticate.user)

        response = self.client.delete(
            reverse(
                "diagnostic_retrieve_update",
                kwargs={"canteen_pk": diagnostic.canteen.id, "pk": diagnostic.id},
            )
        )

        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)


class DiagnosticListRecapApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        with freeze_time(date_before_campaign(2024)):
            cls.canteen = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, managers=[cls.user])
        cls.url = reverse("diagnostic_list_recap", kwargs={"canteen_pk": cls.canteen.id})

    def test_cannot_list_recap_diagnostics_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_list_recap_diagnostics_if_canteen_unknown(self):
        response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": 9999}))

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_list_recap_diagnostics_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_list_recap_diagnostics(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_cannot_list_recap_diagnostics_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_list_recap_diagnostics_only_return_years_after_canteen_creation(self):
        self.canteen.managers.add(authenticate.user)

        # the canteen was created before the 2024 campaign
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2024)

        # create another canteen later
        with freeze_time(date_in_campaign(2025)):
            canteen = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, managers=[authenticate.user])

        url = reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen.id})
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2025)

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_list_recap_diagnostics_site(self):
        self.canteen.managers.add(authenticate.user)
        diagnostic = DiagnosticFactory(
            canteen=self.canteen,
            year=2025,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
            valeur_siqo=100,
            valeur_externalites_performance=100,
            valeur_egalim_autres=100,
            valeur_viandes_volailles=100,
            valeur_viandes_volailles_egalim=50,
            valeur_produits_de_la_mer=80,
            valeur_produits_de_la_mer_egalim=40,
            information_qualite_durable=True,
        )
        diagnostic.teledeclare(applicant=authenticate.user)

        response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": self.canteen.id}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        # 2024: no diagnostic
        self.assertEqual(body[0]["year"], 2024)
        self.assertIsNone(body[0]["canteenDiagnosticApproStats"])
        self.assertIsNone(body[0]["generatedFromGroupeDiagnosticApproStats"])
        self.assertIsNone(body[0]["canteenDiagnosticThematiquesStats"])
        self.assertIsNone(body[0]["generatedFromGroupeDiagnosticThematiquesStats"])
        self.assertIsNone(body[0]["groupeDiagnosticThematiquesStats"])
        self.assertIsNone(body[0]["canteenDiagnosticNombreRepasAn"])
        self.assertIsNone(body[0]["generatedFromGroupeDiagnosticNombreRepasAn"])
        # 2025
        self.assertEqual(body[1]["year"], 2025)
        self.assertEqual(body[1]["isTeledeclared"], True)
        self.assertEqual(body[1]["declarationDonnees"], True)
        self.assertEqual(body[1]["canteenDiagnosticId"], diagnostic.id)
        self.assertEqual(body[1]["generatedFromGroupeDiagnosticId"], None)
        self.assertEqual(body[1]["generatedFromGroupeDiagnosticMode"], None)
        self.assertIsNone(body[1]["generatedFromGroupeDiagnosticApproStats"])
        stats = body[1]["canteenDiagnosticApproStats"]
        self.assertEqual(len(stats), len(Diagnostic.APPRO_STATS_FIELDS))
        self.assertEqual(stats["pourcentageBio"], 20)
        self.assertEqual(stats["pourcentageSiqo"], 10)
        self.assertEqual(stats["pourcentageEgalim"], 50)
        self.assertEqual(stats["pourcentageViandesVolaillesEgalim"], 50)
        self.assertEqual(stats["pourcentageProduitsDeLaMerEgalim"], 50)
        self.assertIsNone(stats["pourcentageProduitsDeLaMerFrance"])
        self.assertIn("objectifsEgalimAtteints", stats)
        thematiques_stats = body[1]["canteenDiagnosticThematiquesStats"]
        self.assertEqual(len(thematiques_stats), 4)
        self.assertIn("objectifsDiversificationAtteints", thematiques_stats)
        self.assertIn("objectifsPlastiqueAtteints", thematiques_stats)
        self.assertIn("objectifsGaspillageAtteints", thematiques_stats)
        self.assertTrue(thematiques_stats["objectifsInformationAtteints"])
        self.assertIsNone(body[1]["canteenDiagnosticNombreRepasAn"])  # new in 2026
        self.assertIsNone(body[1]["groupeDiagnosticId"])  # not in a groupe
        self.assertIsNone(body[1]["groupeDiagnosticApproStats"])
        self.assertIsNone(body[1]["groupeDiagnosticNombreRepasAn"])

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_list_recap_diagnostics_nombre_repas_an(self):
        """
        [NEW in 2026] raw values: the canteen's own diagnostic (canteen in a groupe: the "couverts additionnels")
        & the generated diagnostic (the canteen's share, declared by the groupe)
        """
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[authenticate.user])
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        url = reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_satellite.id})

        # own diagnostic only
        diagnostic_satellite = DiagnosticFactory(
            canteen=canteen_satellite, year=2026, diagnostic_type=Diagnostic.DiagnosticType.COMPLETE, nombre_repas_an=0
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        recap_2026 = next(recap for recap in response.json() if recap["year"] == 2026)
        self.assertEqual(recap_2026["canteenDiagnosticId"], diagnostic_satellite.id)
        self.assertEqual(recap_2026["canteenDiagnosticNombreRepasAn"], 0)
        self.assertIsNone(recap_2026["generatedFromGroupeDiagnosticNombreRepasAn"])

        # the groupe teledeclares, then 1TD1Site generates the canteen's diagnostic (its share of the groupe)
        diagnostic_groupe = DiagnosticFactory(
            canteen=canteen_groupe,
            year=2026,
            diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
            satellites_nombre_repas_an_list=[{"id": canteen_satellite.id, "nombre_repas_an": 500}],
        )
        diagnostic_groupe.teledeclare(applicant=authenticate.user, skip_validations=True)
        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)
        diagnostic_satellite_generated = Diagnostic.all_objects.get(
            canteen=canteen_satellite, year=2026, generated_from_groupe_diagnostic=True
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        recap_2026 = next(recap for recap in response.json() if recap["year"] == 2026)
        self.assertEqual(recap_2026["canteenDiagnosticNombreRepasAn"], 0)
        self.assertEqual(recap_2026["generatedFromGroupeDiagnosticId"], diagnostic_satellite_generated.id)
        self.assertEqual(recap_2026["generatedFromGroupeDiagnosticNombreRepasAn"], 500)

        # groupe: raw value (empty, the sum of its canteens is used instead)
        response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_groupe.id}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        recap_2026 = next(recap for recap in response.json() if recap["year"] == 2026)
        self.assertEqual(recap_2026["canteenDiagnosticId"], diagnostic_groupe.id)
        self.assertIsNone(recap_2026["canteenDiagnosticNombreRepasAn"])
        self.assertIsNone(recap_2026["groupeDiagnosticId"])  # a groupe is not in a groupe

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_list_recap_diagnostics_groupe_diagnostic(self):
        """
        [NEW in 2026] canteen in a groupe: its groupe's teledeclared diagnostic (available before 1TD1Site)
        """
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[authenticate.user])
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        url = reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_satellite.id})

        def get_recap_2026():
            response = self.client.get(url)
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            return next(recap for recap in response.json() if recap["year"] == 2026)

        # groupe diagnostic not teledeclared (draft): not returned
        diagnostic_groupe = DiagnosticFactory(
            canteen=canteen_groupe,
            year=2026,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
            satellites_nombre_repas_an_list=[{"id": canteen_satellite.id, "nombre_repas_an": 500}],
        )

        recap_2026 = get_recap_2026()
        self.assertIsNone(recap_2026["groupeDiagnosticId"])
        self.assertIsNone(recap_2026["groupeDiagnosticApproStats"])
        self.assertIsNone(recap_2026["groupeDiagnosticThematiquesStats"])
        self.assertIsNone(recap_2026["groupeDiagnosticNombreRepasAn"])

        # groupe diagnostic teledeclared: returned (before 1TD1Site)
        diagnostic_groupe.teledeclare(applicant=authenticate.user, skip_validations=True)

        recap_2026 = get_recap_2026()
        self.assertEqual(recap_2026["groupeDiagnosticId"], diagnostic_groupe.id)
        self.assertEqual(recap_2026["groupeDiagnosticNombreRepasAn"], 500)
        stats = recap_2026["groupeDiagnosticApproStats"]
        self.assertEqual(len(stats), len(Diagnostic.APPRO_STATS_FIELDS))  # percentages only (no amounts)
        self.assertEqual(stats["pourcentageBio"], 20)
        thematiques_stats = recap_2026["groupeDiagnosticThematiquesStats"]
        self.assertEqual(len(thematiques_stats), 4)
        self.assertIn("objectifsGaspillageAtteints", thematiques_stats)
        self.assertIsNone(recap_2026["generatedFromGroupeDiagnosticId"])

        # after 1TD1Site: same values as the generated diagnostic
        call_command("teledeclaration_generate_1td1site", year=2026, apply=True)

        recap_2026 = get_recap_2026()
        self.assertIsNotNone(recap_2026["generatedFromGroupeDiagnosticId"])
        self.assertEqual(
            recap_2026["groupeDiagnosticApproStats"], recap_2026["generatedFromGroupeDiagnosticApproStats"]
        )
        self.assertEqual(
            recap_2026["groupeDiagnosticThematiquesStats"], recap_2026["generatedFromGroupeDiagnosticThematiquesStats"]
        )
        self.assertEqual(
            recap_2026["groupeDiagnosticNombreRepasAn"], recap_2026["generatedFromGroupeDiagnosticNombreRepasAn"]
        )

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_list_recap_diagnostics_groupe_diagnostic_not_before_2026(self):
        """
        Before 2026: the groupe's diagnostic is not returned (the canteen may not have been in this groupe)
        """
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[authenticate.user])
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        diagnostic_groupe = DiagnosticFactory(
            canteen=canteen_groupe, year=2025, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE
        )
        diagnostic_groupe.teledeclare(applicant=authenticate.user, skip_validations=True)

        response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_satellite.id}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        recap_2025 = next(recap for recap in response.json() if recap["year"] == 2025)
        self.assertIsNone(recap_2025["groupeDiagnosticId"])

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_list_recap_diagnostics_notes(self):
        for canteen_region, egalim_group, bio_percent_objective, egalim_percent_objective in [
            (None, "hexagone", 20, 50),
            (Region.bretagne, "hexagone", 20, 50),
            (Region.guadeloupe, "groupe_1", 5, 20),
        ]:
            with self.subTest(canteen_region=canteen_region):
                with freeze_time(date_before_campaign(2024)):
                    canteen = CanteenFactory(region=canteen_region, managers=[authenticate.user])

                response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen.id}))

                self.assertEqual(response.status_code, status.HTTP_200_OK)
                for recap in response.json():  # every year has notes, even without diagnostic
                    self.assertEqual(
                        recap["notes"],
                        {
                            "egalimGroup": egalim_group,
                            "bioPercentObjective": bio_percent_objective,
                            "egalimPercentObjective": egalim_percent_objective,
                        },
                    )

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_list_recap_diagnostics_groupe_appro_only_with_satellite(self):
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[authenticate.user])
        canteen_satellite_1_before = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        canteen_satellite_2_after = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        diagnostic_satellite_1_before = DiagnosticFactory(
            canteen=canteen_satellite_1_before, year=2025, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE
        )
        diagnostic_satellite_1_before.teledeclare(applicant=authenticate.user)
        diagnostic_groupe = DiagnosticFactory(
            canteen=canteen_groupe,
            year=2025,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.APPRO,
        )
        diagnostic_groupe.teledeclare(applicant=authenticate.user)
        diagnostic_satellite_2_after = DiagnosticFactory(
            canteen=canteen_satellite_2_after, year=2025, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE
        )
        diagnostic_satellite_2_after.teledeclare(applicant=authenticate.user)

        call_command("diagnostic_fill_invalid_warning_reason_list", year=2025, apply=True)
        call_command("teledeclaration_generate_1td1site", year=2025, apply=True)

        # groupe
        self.assertEqual(diagnostic_groupe.teledeclaration_mode, Diagnostic.TeledeclarationMode.CENTRAL_APPRO)

        response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_groupe.id}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2025)
        self.assertEqual(body[0]["isTeledeclared"], True)
        self.assertEqual(body[0]["declarationDonnees"], True)
        self.assertEqual(body[0]["canteenDiagnosticId"], diagnostic_groupe.id)
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticId"], None)
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticMode"], None)

        # satellite_1_before (teledeclared before the groupe)
        self.assertEqual(diagnostic_satellite_1_before.teledeclaration_mode, Diagnostic.TeledeclarationMode.SITE)

        response = self.client.get(
            reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_satellite_1_before.id})
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2025)
        self.assertEqual(body[0]["isTeledeclared"], True)
        self.assertEqual(body[0]["declarationDonnees"], True)
        self.assertEqual(body[0]["canteenDiagnosticId"], diagnostic_satellite_1_before.id)
        self.assertIsNotNone(body[0]["canteenDiagnosticApproStats"])
        self.assertIsNotNone(body[0]["generatedFromGroupeDiagnosticId"])
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticMode"], Diagnostic.CentralKitchenDiagnosticMode.APPRO)
        self.assertIsNotNone(body[0]["generatedFromGroupeDiagnosticApproStats"])

        # satellite_2_after (teledeclared after the groupe)
        self.assertEqual(
            diagnostic_satellite_2_after.teledeclaration_mode, Diagnostic.TeledeclarationMode.SATELLITE_WITHOUT_APPRO
        )

        response = self.client.get(
            reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_satellite_2_after.id})
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2025)
        self.assertEqual(body[0]["isTeledeclared"], True)
        self.assertEqual(body[0]["declarationDonnees"], True)
        self.assertEqual(body[0]["canteenDiagnosticId"], diagnostic_satellite_2_after.id)
        self.assertIsNotNone(body[0]["generatedFromGroupeDiagnosticId"])
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticMode"], Diagnostic.CentralKitchenDiagnosticMode.APPRO)
        # the groupe only declared the appro: no thematiques stats
        self.assertIsNone(body[0]["generatedFromGroupeDiagnosticThematiquesStats"])

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_list_recap_diagnostics_groupe_all_with_satellite(self):
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[authenticate.user])
        canteen_satellite_1_before = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        canteen_satellite_2 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        diagnostic_satellite_1_before = DiagnosticFactory(
            canteen=canteen_satellite_1_before, year=2025, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE
        )
        diagnostic_satellite_1_before.teledeclare(applicant=authenticate.user)
        diagnostic_groupe = DiagnosticFactory(
            canteen=canteen_groupe,
            year=2025,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            central_kitchen_diagnostic_mode=Diagnostic.CentralKitchenDiagnosticMode.ALL,
        )
        diagnostic_groupe.teledeclare(applicant=authenticate.user)

        call_command("diagnostic_fill_invalid_warning_reason_list", year=2025, apply=True)
        call_command("teledeclaration_generate_1td1site", year=2025, apply=True)

        # groupe
        self.assertEqual(diagnostic_groupe.teledeclaration_mode, Diagnostic.TeledeclarationMode.CENTRAL_ALL)

        response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_groupe.id}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2025)
        self.assertEqual(body[0]["isTeledeclared"], True)
        self.assertEqual(body[0]["declarationDonnees"], True)
        self.assertEqual(body[0]["canteenDiagnosticId"], diagnostic_groupe.id)
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticId"], None)
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticMode"], None)

        # satellite_1_before (teledeclared before the groupe)
        self.assertEqual(diagnostic_satellite_1_before.teledeclaration_mode, Diagnostic.TeledeclarationMode.SITE)

        response = self.client.get(
            reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_satellite_1_before.id})
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2025)
        self.assertEqual(body[0]["isTeledeclared"], True)
        self.assertEqual(body[0]["declarationDonnees"], True)
        self.assertEqual(body[0]["canteenDiagnosticId"], diagnostic_satellite_1_before.id)
        self.assertIsNotNone(body[0]["generatedFromGroupeDiagnosticId"])
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticMode"], Diagnostic.CentralKitchenDiagnosticMode.ALL)

        # satellite_2 (did not teledeclare)
        response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": canteen_satellite_2.id}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["year"], 2025)
        self.assertEqual(body[0]["isTeledeclared"], True)
        self.assertEqual(body[0]["declarationDonnees"], True)
        self.assertEqual(body[0]["canteenDiagnosticId"], None)
        self.assertIsNotNone(body[0]["generatedFromGroupeDiagnosticId"])
        self.assertEqual(body[0]["generatedFromGroupeDiagnosticMode"], Diagnostic.CentralKitchenDiagnosticMode.ALL)
        # the groupe declared all the volets: thematiques stats
        self.assertEqual(len(body[0]["generatedFromGroupeDiagnosticThematiquesStats"]), 4)
        self.assertIsNone(body[0]["canteenDiagnosticThematiquesStats"])


@freeze_time(date_in_campaign(2025))
class DiagnosticRecapApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        with freeze_time(date_before_campaign(2024)):
            cls.canteen = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, managers=[cls.user])
        cls.diagnostic = DiagnosticFactory(
            canteen=cls.canteen,
            year=2025,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
            valeur_siqo=100,
            valeur_externalites_performance=100,
            valeur_egalim_autres=100,
            valeur_viandes_volailles=100,
            valeur_viandes_volailles_egalim=50,
            valeur_produits_de_la_mer=80,
            valeur_produits_de_la_mer_egalim=40,
        )
        cls.url = reverse("diagnostic_recap", kwargs={"canteen_pk": cls.canteen.id, "pk": cls.diagnostic.id})

    def test_cannot_get_diagnostic_recap_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_diagnostic_recap_if_canteen_unknown(self):
        response = self.client.get(reverse("diagnostic_recap", kwargs={"canteen_pk": 9999, "pk": self.diagnostic.id}))

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_get_diagnostic_recap_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_diagnostic_recap_if_diagnostic_unknown(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(reverse("diagnostic_recap", kwargs={"canteen_pk": self.canteen.id, "pk": 9999}))

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_get_diagnostic_recap_if_diagnostic_of_another_canteen(self):
        self.canteen.managers.add(authenticate.user)
        other_canteen = CanteenFactory(managers=[authenticate.user])

        response = self.client.get(
            reverse("diagnostic_recap", kwargs={"canteen_pk": other_canteen.id, "pk": self.diagnostic.id})
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_cannot_get_diagnostic_recap_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_get_diagnostic_recap(self):
        self.canteen.managers.add(authenticate.user)
        self.diagnostic.teledeclare(applicant=authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["year"], 2025)
        self.assertEqual(body["isTeledeclared"], True)
        self.assertEqual(body["declarationDonnees"], True)
        self.assertEqual(body["canteenDiagnosticId"], self.diagnostic.id)
        self.assertEqual(body["generatedFromGroupeDiagnosticId"], None)
        self.assertEqual(body["generatedFromGroupeDiagnosticMode"], None)
        self.assertIsNone(body["generatedFromGroupeDiagnosticApproStats"])
        stats = body["canteenDiagnosticApproStats"]
        self.assertEqual(len(stats), len(Diagnostic.APPRO_STATS_FIELDS))
        self.assertEqual(stats["pourcentageBio"], 20)
        self.assertEqual(stats["pourcentageEgalim"], 50)
        self.assertEqual(stats["pourcentageViandesVolaillesProduitsDeLaMerEgalim"], 50)  # (50 + 40) / 180
        self.assertEqual(
            body["notes"], {"egalimGroup": "hexagone", "bioPercentObjective": 20, "egalimPercentObjective": 50}
        )

    @authenticate
    def test_get_diagnostic_recap_matches_list_recap(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)
        list_response = self.client.get(reverse("diagnostic_list_recap", kwargs={"canteen_pk": self.canteen.id}))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        list_recap_2025 = next(recap for recap in list_response.json() if recap["year"] == 2025)
        self.assertEqual(response.json(), list_recap_2025)


@freeze_time(date_in_campaign(2026))
class DiagnosticYearRecapApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        with freeze_time(date_before_campaign(2024)):
            cls.canteen = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE)
        cls.url = reverse("diagnostic_year_recap", kwargs={"canteen_pk": cls.canteen.id, "year": 2026})

    def test_cannot_get_year_recap_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_year_recap_if_canteen_unknown(self):
        response = self.client.get(reverse("diagnostic_year_recap", kwargs={"canteen_pk": 9999, "year": 2026}))

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_get_year_recap_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_cannot_get_year_recap_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_year_recap_if_year_unknown(self):
        self.canteen.managers.add(authenticate.user)

        for year in [2020, 2099]:
            with self.subTest(year=year):
                response = self.client.get(
                    reverse("diagnostic_year_recap", kwargs={"canteen_pk": self.canteen.id, "year": year})
                )

                self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_get_year_recap_if_before_canteen_creation(self):
        canteen = CanteenFactory(managers=[authenticate.user])  # created during the 2026 campaign

        response = self.client.get(reverse("diagnostic_year_recap", kwargs={"canteen_pk": canteen.id, "year": 2024}))

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_get_year_recap_without_diagnostic(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["year"], 2026)
        self.assertEqual(body["isTeledeclared"], False)
        self.assertIsNone(body["canteenDiagnosticId"])
        self.assertIsNone(body["generatedFromGroupeDiagnosticId"])
        self.assertIsNone(body["groupeDiagnosticId"])
        self.assertIn("notes", body)

    @authenticate
    def test_get_year_recap_matches_list_recap(self):
        self.canteen.managers.add(authenticate.user)
        DiagnosticFactory(canteen=self.canteen, year=2026, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE)

        for year in [2024, 2025, 2026]:
            with self.subTest(year=year):
                response = self.client.get(
                    reverse("diagnostic_year_recap", kwargs={"canteen_pk": self.canteen.id, "year": year})
                )
                list_response = self.client.get(
                    reverse("diagnostic_list_recap", kwargs={"canteen_pk": self.canteen.id})
                )

                self.assertEqual(response.status_code, status.HTTP_200_OK)
                list_recap = next(recap for recap in list_response.json() if recap["year"] == year)
                self.assertEqual(response.json(), list_recap)

    @authenticate
    def test_get_year_recap_canteen_in_groupe_without_diagnostic(self):
        """
        The canteen has no diagnostic: its groupe's teledeclared diagnostic is still returned
        """
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[authenticate.user])
        canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=canteen_groupe, managers=[authenticate.user]
        )
        diagnostic_groupe = DiagnosticFactory(
            canteen=canteen_groupe,
            year=2026,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            satellites_nombre_repas_an_list=[{"id": canteen_satellite.id, "nombre_repas_an": 500}],
        )
        diagnostic_groupe.teledeclare(applicant=authenticate.user, skip_validations=True)

        response = self.client.get(
            reverse("diagnostic_year_recap", kwargs={"canteen_pk": canteen_satellite.id, "year": 2026})
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertIsNone(body["canteenDiagnosticId"])
        self.assertEqual(body["groupeDiagnosticId"], diagnostic_groupe.id)
        self.assertEqual(body["groupeDiagnosticNombreRepasAn"], 500)
        self.assertIsNotNone(body["groupeDiagnosticApproStats"])


@freeze_time(date_in_campaign(2025))
class DiagnosticDetailCheckApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.diagnostic = DiagnosticFactory(
            year=2025,
            canteen=cls.canteen,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            valeur_totale=1000,
            valeur_bio=200,
            valeur_siqo=100,
            valeur_egalim_autres=100,
            valeur_viandes_volailles=100,
            valeur_viandes_volailles_egalim=0,
        )
        cls.url = reverse(
            "diagnostic_check",
            kwargs={"canteen_pk": cls.canteen.id, "pk": cls.diagnostic.id},
        )

    def test_cannot_get_diagnostic_check_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_diagnostic_check_if_canteen_does_not_exist(self):
        response = self.client.get(
            reverse(
                "diagnostic_check",
                kwargs={"canteen_pk": 9999, "pk": self.diagnostic.id},
            )
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_get_diagnostic_check_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_diagnostic_check_if_diagnostic_does_not_exist(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(
            reverse(
                "diagnostic_check",
                kwargs={"canteen_pk": self.canteen.id, "pk": 9999},
            )
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_can_get_diagnostic_check(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isEmpty"], False)
        self.assertEqual(body["isFilled"], True)
        self.assertEqual(body["isFilledApprovisionnement"], True)
        self.assertEqual(body["isFilledGaspillage"], True)  # no required fields yet
        self.assertEqual(body["isFilledDiversification"], True)  # no required fields yet
        self.assertEqual(body["isFilledPlastique"], True)  # no required fields yet
        self.assertEqual(body["isFilledInformation"], True)  # no required fields yet
        self.assertEqual(body["isClean"], True)
        for volet in ["Approvisionnement", "Gaspillage", "Diversification", "Plastique", "Information"]:
            self.assertEqual(body[f"isClean{volet}"], True)
        self.assertEqual(body["errors"], {})
        self.assertEqual(body["isTeledeclared"], False)

    def test_can_get_diagnostic_check_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isEmpty"], False)
        self.assertEqual(body["isFilled"], True)
        self.assertEqual(body["isClean"], True)
        self.assertEqual(body["errors"], {})
        self.assertEqual(body["isTeledeclared"], False)

    @authenticate
    def test_can_get_diagnostic_check_with_fill_errors(self):
        self.canteen.managers.add(authenticate.user)
        self.diagnostic.valeur_totale = None
        self.diagnostic.valeur_bio = None
        self.diagnostic.save()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isEmpty"], True)
        self.assertEqual(body["isFilled"], False)
        self.assertEqual(body["isFilledApprovisionnement"], False)
        self.assertEqual(body["isClean"], False)
        self.assertNotEqual(body["errors"], {})
        self.assertEqual(body["errors"]["valeurTotale"], ["Ce champ est obligatoire pour l'année 2025."])
        self.assertEqual(body["errors"]["valeurBio"], ["Ce champ est obligatoire pour l'année 2025."])
        self.assertEqual(body["isTeledeclared"], False)

    @authenticate
    def test_can_get_diagnostic_check_with_clean_errors(self):
        self.canteen.managers.add(authenticate.user)
        self.diagnostic.valeur_totale = 10
        self.diagnostic.valeur_bio = 100
        self.diagnostic.save()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isEmpty"], False)
        self.assertEqual(body["isFilled"], True)
        self.assertEqual(body["isClean"], False)
        self.assertEqual(body["isCleanApprovisionnement"], False)
        for volet in ["Gaspillage", "Diversification", "Plastique", "Information"]:
            self.assertEqual(body[f"isClean{volet}"], True)
        self.assertNotEqual(body["errors"], {})
        self.assertEqual(body["isTeledeclared"], False)

    @authenticate
    def test_can_get_diagnostic_check_with_non_appro_clean_errors(self):
        self.canteen.managers.add(authenticate.user)
        self.diagnostic.dons_quantite = -1  # must be positive
        self.diagnostic.save()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isClean"], False)
        self.assertEqual(body["isCleanGaspillage"], False)
        for volet in ["Approvisionnement", "Diversification", "Plastique", "Information"]:
            self.assertEqual(body[f"isClean{volet}"], True)
        self.assertIn("donsQuantite", body["errors"])

    @authenticate
    def test_can_get_diagnostic_check_with_clean_errors_on_field_of_another_year(self):
        """
        The isClean<Volet> only look at the fields of the volet for the diagnostic's year:
        an error on a field from another year (dechets_mesure_duree: only in 2023) makes the diagnostic not clean,
        but no volet is impacted
        """
        self.canteen.managers.add(authenticate.user)
        self.diagnostic.dechets_mesure_duree = 400  # max 365
        self.diagnostic.save()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isClean"], False)
        for volet in ["Approvisionnement", "Gaspillage", "Diversification", "Plastique", "Information"]:
            self.assertEqual(body[f"isClean{volet}"], True)
        self.assertIn("dechetsMesureDuree", body["errors"])

    @authenticate
    def test_can_get_diagnostic_check_with_volet_thematique_required_field_missing(self):
        self.canteen.managers.add(authenticate.user)
        diagnostic = DiagnosticFactory(
            year=2026,
            canteen=self.canteen,
            diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
            menu_vegetarien_frequence=Diagnostic.MenuVegetarienFrequence.HEBDO,
            service_type=None,
        )

        response = self.client.get(
            reverse("diagnostic_check", kwargs={"canteen_pk": self.canteen.id, "pk": diagnostic.id})
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isCleanDiversification"], False)
        self.assertEqual(body["errors"]["serviceType"], ["Ce champ est obligatoire pour l'année 2026."])

    @authenticate
    def test_can_get_diagnostic_check_with_volet_thematique_empty(self):
        self.canteen.managers.add(authenticate.user)
        diagnostic = DiagnosticFactory(
            year=2026, canteen=self.canteen, diagnostic_type=Diagnostic.DiagnosticType.SIMPLE
        )
        # empty all the fields of the volets thématiques
        for volet in ["GASPILLAGE", "DIVERSIFICATION", "PLASTIQUE", "INFORMATION"]:
            for field in get_teledeclaration_fields_all(2026, volet):
                setattr(diagnostic, field, None)
        # start all the volets thématiques except gaspillage
        diagnostic.plan_diversification_en_place = True
        diagnostic.save()

        response = self.client.get(
            reverse("diagnostic_check", kwargs={"canteen_pk": self.canteen.id, "pk": diagnostic.id})
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isFilledGaspillage"], False)  # not started
        self.assertEqual(body["isCleanGaspillage"], True)  # not started: no required fields errors
        self.assertEqual(body["isFilledDiversification"], True)  # started
        self.assertEqual(body["isCleanDiversification"], False)  # started: and required fields missing

    @authenticate
    def test_can_get_diagnostic_check_when_teledeclared(self):
        self.canteen.managers.add(authenticate.user)
        self.diagnostic.teledeclare(applicant=self.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["isEmpty"], False)
        self.assertEqual(body["isFilled"], True)
        self.assertEqual(body["isClean"], True)
        self.assertEqual(body["errors"], {})
        self.assertEqual(body["isTeledeclared"], True)


class DiagnosticSatellitesNombreRepasAnApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[cls.user])
        cls.canteen_satellite_1 = CanteenFactory(
            name="B", production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        cls.canteen_satellite_2 = CanteenFactory(
            name="A", production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        cls.canteen_site = CanteenFactory(production_type=Canteen.ProductionType.ON_SITE, managers=[cls.user])
        # no prefill on creation (see Diagnostic.sync_satellites_nombre_repas_an_list)
        Canteen.objects.filter(groupe=cls.canteen_groupe).update(yearly_meal_count=None)

    def setUp(self):
        self.diagnostic_groupe = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2026,
            satellites_nombre_repas_an_list=[{"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000}],
        )
        self.url = self._url(self.canteen_groupe, self.diagnostic_groupe)

    def _url(self, canteen, diagnostic):
        return reverse("diagnostic_satellites_nombre_repas_an", kwargs={"canteen_pk": canteen.id, "pk": diagnostic.id})

    def test_cannot_get_if_unauthenticated(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_if_not_canteen_manager(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_cannot_get_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen_groupe.managers.add(user)
        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_cannot_get_diagnostic_of_another_canteen(self):
        self.client.force_authenticate(user=self.user)
        diagnostic_site = DiagnosticFactory(canteen=self.canteen_site, year=2026)
        response = self.client.get(self._url(self.canteen_groupe, diagnostic_site))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_cannot_get_if_not_groupe(self):
        self.client.force_authenticate(user=self.user)
        diagnostic_site = DiagnosticFactory(canteen=self.canteen_site, year=2026)
        response = self.client.get(self._url(self.canteen_site, diagnostic_site))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_cannot_get_before_2026(self):
        self.client.force_authenticate(user=self.user)
        diagnostic_groupe_2025 = DiagnosticFactory(canteen=self.canteen_groupe, year=2025)
        response = self.client.get(self._url(self.canteen_groupe, diagnostic_groupe_2025))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.json(),
            [
                {
                    "id": self.canteen_satellite_1.id,
                    "name": "B",
                    "siret": self.canteen_satellite_1.siret,
                    "sirenUniteLegale": self.canteen_satellite_1.siren_unite_legale,
                    "nombreRepasAn": 1000,
                },
                {
                    "id": self.canteen_satellite_2.id,
                    "name": "A",
                    "siret": self.canteen_satellite_2.siret,
                    "sirenUniteLegale": self.canteen_satellite_2.siren_unite_legale,
                    "nombreRepasAn": None,
                },
            ],
        )

    def test_patch(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.patch(
            self.url, {"id": self.canteen_satellite_2.id, "nombreRepasAn": 2000}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # returns the full list
        self.assertEqual(
            [(item["id"], item["nombreRepasAn"]) for item in response.json()],
            [(self.canteen_satellite_1.id, 1000), (self.canteen_satellite_2.id, 2000)],
        )
        self.diagnostic_groupe.refresh_from_db()
        self.assertEqual(
            self.diagnostic_groupe.satellites_nombre_repas_an_list,
            [
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000},
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": 2000},
            ],
        )

    def test_patch_empty_value(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.patch(
            self.url, {"id": self.canteen_satellite_1.id, "nombreRepasAn": None}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.diagnostic_groupe.refresh_from_db()
        self.assertIsNone(self.diagnostic_groupe.satellites_nombre_repas_an_list[0]["nombre_repas_an"])

    def test_cannot_patch_via_oauth2(self):
        user, token = get_oauth2_token("canteen:write")
        self.canteen_groupe.managers.add(user)
        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.patch(
            self.url, {"id": self.canteen_satellite_2.id, "nombreRepasAn": 2000}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_cannot_patch_canteen_not_satellite_of_the_groupe(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.patch(self.url, {"id": self.canteen_site.id, "nombreRepasAn": 2000}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_cannot_patch_invalid_value(self):
        self.client.force_authenticate(user=self.user)
        for payload in [
            {"id": self.canteen_satellite_2.id, "nombreRepasAn": -1},
            {"id": self.canteen_satellite_2.id, "nombreRepasAn": "abc"},
            {"id": self.canteen_satellite_2.id, "nombreRepasAn": 1000000000},
            {"id": self.canteen_satellite_2.id},
            {"nombreRepasAn": 2000},
        ]:
            with self.subTest(payload=payload):
                response = self.client.patch(self.url, payload, format="json")
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_cannot_patch_if_not_groupe(self):
        self.client.force_authenticate(user=self.user)
        diagnostic_site = DiagnosticFactory(canteen=self.canteen_site, year=2026)
        response = self.client.patch(
            self._url(self.canteen_site, diagnostic_site),
            {"id": self.canteen_satellite_2.id, "nombreRepasAn": 2000},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_cannot_patch_if_teledeclared(self):
        self.client.force_authenticate(user=self.user)
        Diagnostic.objects.filter(id=self.diagnostic_groupe.id).update(status=Diagnostic.DiagnosticStatus.SUBMITTED)
        response = self.client.patch(
            self.url, {"id": self.canteen_satellite_2.id, "nombreRepasAn": 2000}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.diagnostic_groupe.refresh_from_db()
        self.assertIsNone(self.diagnostic_groupe.satellites_nombre_repas_an_list[1]["nombre_repas_an"])


class DiagnosticGroupeSatellitesNombreRepasAnSumApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[cls.user])
        cls.canteen_satellite_1 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        cls.canteen_satellite_2 = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )

    def setUp(self):
        self.diagnostic_groupe = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2026,
            nombre_repas_an=5000,
            satellites_nombre_repas_an_list=[
                {"id": self.canteen_satellite_1.id, "nombre_repas_an": 1000},
                {"id": self.canteen_satellite_2.id, "nombre_repas_an": 2000},
            ],
        )
        kwargs = {"canteen_pk": self.canteen_groupe.id, "pk": self.diagnostic_groupe.id}
        self.url_list = [
            reverse("diagnostic_retrieve_update", kwargs=kwargs),  # v1
            reverse("diagnostic_v2_retrieve", kwargs=kwargs),
        ]

    def test_get(self):
        self.client.force_authenticate(user=self.user)
        for url in self.url_list:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, status.HTTP_200_OK)
                body = response.json()
                self.assertEqual(body["nombreRepasAn"], 5000)
                self.assertEqual(body["satellitesNombreRepasAnSum"], 3000)

    @freeze_time(date_in_campaign(2026))
    def test_read_only(self):
        self.client.force_authenticate(user=self.user)
        for url in self.url_list[:1]:  # v1 only (v2: the diagnostic itself is read-only)
            with self.subTest(url=url):
                response = self.client.patch(url, {"satellitesNombreRepasAnSum": 10}, format="json")
                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.assertEqual(response.json()["satellitesNombreRepasAnSum"], 3000)


class DiagnosticGroupeSatellitesNombreRepasAnListApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[cls.user])
        cls.canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )

    def setUp(self):
        self.diagnostic_groupe = DiagnosticFactory(
            canteen=self.canteen_groupe,
            year=2026,
            satellites_nombre_repas_an_list=[{"id": self.canteen_satellite.id, "nombre_repas_an": 1000}],
        )
        kwargs = {"canteen_pk": self.canteen_groupe.id, "pk": self.diagnostic_groupe.id}
        self.url_list = [
            reverse("diagnostic_retrieve_update", kwargs=kwargs),  # v1
            reverse("diagnostic_v2_retrieve", kwargs=kwargs),
        ]

    def test_get(self):
        self.client.force_authenticate(user=self.user)
        for url in self.url_list:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.assertEqual(
                    response.json()["satellitesNombreRepasAnList"],
                    [{"id": self.canteen_satellite.id, "nombreRepasAn": 1000}],
                )

    @freeze_time(date_in_campaign(2026))
    def test_read_only(self):
        self.client.force_authenticate(user=self.user)
        for url in self.url_list[:1]:  # v1 only (v2: the diagnostic itself is read-only)
            with self.subTest(url=url):
                response = self.client.patch(
                    url,
                    {"satellitesNombreRepasAnList": [{"id": self.canteen_satellite.id, "nombreRepasAn": 2000}]},
                    format="json",
                )
                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.diagnostic_groupe.refresh_from_db()
                self.assertEqual(
                    self.diagnostic_groupe.satellites_nombre_repas_an_list,
                    [{"id": self.canteen_satellite.id, "nombre_repas_an": 1000}],
                )


class DiagnosticGroupeSatellitesNombreRepasAnCheckApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE, managers=[cls.user])
        cls.canteen_satellite = CanteenFactory(
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.canteen_groupe
        )
        # no prefill on creation (see Diagnostic.sync_satellites_nombre_repas_an_list)
        Canteen.objects.filter(groupe=cls.canteen_groupe).update(yearly_meal_count=None)

    def test_check_returns_the_satellites_errors(self):
        self.client.force_authenticate(user=self.user)
        diagnostic = DiagnosticFactory(canteen=self.canteen_groupe, year=2026, nombre_repas_an=1000)
        url = reverse("diagnostic_check", kwargs={"canteen_pk": self.canteen_groupe.id, "pk": diagnostic.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertFalse(body["isClean"])
        self.assertIn("satellitesNombreRepasAnList", body["errors"])
