from unittest import skipIf

from django.test.utils import override_settings
from django.conf import settings
from django.urls import reverse
from freezegun import freeze_time
from rest_framework import status
from rest_framework.test import APITestCase

from api.tests.utils import authenticate
from common.tests.utils import date_after_campaign, date_in_campaign
from data.factories import CanteenFactory, DiagnosticFactory, UserFactory
from data.models import Canteen, Sector
from imports.models import ImportType
from imports.tests.utils import assert_import_failure_created, assert_import_success_created
from data.models.creation_source import CreationSource


@skipIf(settings.SKIP_TESTS_THAT_REQUIRE_INTERNET, "Skipping tests that require internet access")
class CanteensImportApiErrorTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.url = reverse("canteens_create_import")

    def test_cannot_import_if_unauthenticated(self):
        self.assertEqual(Canteen.objects.count(), 0)

        response = self.client.post(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Canteen.objects.count(), 0)

    @authenticate
    def test_validata_missing_header_error(self):
        """
        A file should not be valid if it doesn't contain a valid header
        """
        self.assertEqual(Canteen.objects.count(), 0)

        # header missing
        file_path = "./imports/tests/files/canteens/canteens_bad_no_header.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0]["field"], "Première ligne du fichier incorrecte")
        self.assertEqual(
            errors[0]["title"],
            "Elle doit contenir les bons noms de colonnes ET dans le bon ordre. Veuillez écrire en minuscules, vérifier les accents, supprimer les espaces avant ou après les noms, supprimer toutes les colonnes qui ne sont pas dans le modèle ci-dessus.",
        )

    @authenticate
    def test_validata_wrong_header_error(self):
        """
        A file should not be valid if it doesn't contain a valid header
        """
        self.assertEqual(Canteen.objects.count(), 0)

        # wrong header
        file_path = "./imports/tests/files/canteens/canteens_bad_wrong_header.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 12)
        for error in errors:
            self.assertTrue(error["title"].startswith("Valeur incorrecte : vous avez écrit"))

    @authenticate
    def test_validata_extra_header_error(self):
        """
        A file should not be valid if it doesn't contain a valid header
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_bad_extra_header.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0]["field"], "3 colonnes supplémentaires")
        self.assertEqual(
            errors[0]["title"],
            "Supprimer les 3 colonnes en excès et toutes les données présentes dans ces dernières. Il se peut qu'un espace ou un symbole invisible soit présent dans votre fichier. En cas de doute, faites un copier-coller des données dans un nouveau document.",
        )

    @authenticate
    def test_validata_empty_rows_error(self):
        """
        A file should not be valid if it contains empty rows (Validata)
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_bad_empty_rows.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["canteens"]), 0)
        self.assertEqual(len(errors), 2, errors)
        self.assertTrue(
            errors.pop(0)["field"].startswith("ligne vide"),
        )

    @authenticate
    def test_validata_format_error(self):
        """
        If a canteen succeeds and another one doesn't, no canteen should be saved
        and the array of canteens should return zero
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_bad_nearly_good.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["canteens"]), 0)
        self.assertEqual(len(errors), 3, errors)
        self.assertTrue(
            errors.pop(0)["message"].startswith("La valeur est obligatoire et doit être renseignée"),
        )
        self.assertTrue(
            errors.pop(0)["message"].startswith("Les valeurs de cette colonne doivent être uniques"),
        )
        self.assertTrue(
            errors.pop(0)["message"].startswith("Secteur inconnu ne respecte pas le motif imposé"),
        )

    @authenticate
    def test_model_validation_error(self):
        """
        If a canteen doesn't pass model validation, no canteen should be saved
        and the array of canteens should return zero
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_bad.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["canteens"]), 0)
        self.assertEqual(len(errors), 4, errors)
        self.assertTrue(
            errors.pop(0)["message"].startswith("Champ 'repas par jour' : Le champ doit être au moins égal à 3."),
        )
        self.assertTrue(
            errors.pop(0)["message"].startswith(
                "Champ 'siret de la cuisine centrale' : Le champ ne peut être rempli que pour les groupes ou les restaurants satellites."
            ),
        )
        self.assertTrue(
            errors.pop(0)["message"].startswith(
                "Champ 'siret de la cuisine centrale' : Restaurant satellite : le champ ne peut pas être égal au SIRET du satellite."
            ),
        )
        self.assertTrue(
            errors.pop(0)["message"].startswith(
                "Champ 'Groupe' : Aucun groupe avec le numéro identifiant « 14 » trouvé sur la plateforme."
            ),
        )

    @authenticate
    def test_sectors_error(self):
        """
        - Canteen can't have more than 3 sectors
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteen_bad_sectors.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        error_message_min_max = "Champ 'secteurs d'activité' : Le champ doit contenir entre 1 et 3 secteurs."
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["canteens"]), 0)
        self.assertEqual(len(errors), 1, errors)
        self.assertEqual(errors[0]["message"], error_message_min_max)

    @authenticate
    def test_error_line_ministry(self):
        """
        Line ministry should be empty if canteen is private and sector does not require it
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_bad_line_ministry.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 2)
        self.assertEqual(Canteen.objects.count(), 0)
        self.assertEqual(
            errors[0]["message"],
            "Champ 'Ministère de tutelle' : Le champ doit être vide car le modèle économique n'est pas 'Public'.",
        )
        self.assertEqual(
            errors[1]["message"],
            "Champ 'Ministère de tutelle' : Le champ doit être vide car aucun secteur sélectionné ne nécessite de ministère de tutelle.",
        )

    @authenticate
    def test_error_canteen_already_exists(self):
        """
        User cannot create a canteen that already exists
        """
        CanteenFactory(siret="21340172201787")
        self.assertEqual(Canteen.objects.count(), 1)

        file_path = "./imports/tests/files/canteens/canteens_bad_canteen_already_exists.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 1)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["canteens"]), 0)
        self.assertEqual(len(errors), 1, errors)
        self.assertEqual(
            errors[0]["message"],
            "Champ 'siret' : Vous ne pouvez pas créer de cantine avec le numéro SIRET « 21340172201787 » car elle existe déjà sur la plateforme.",
        )

    @authenticate
    def test_when_errors_count_is_0(self):
        file_path = "./imports/tests/files/canteens/canteens_bad_one_error.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertTrue(len(body["errors"]) > 0)

    @authenticate
    @override_settings(UPLOAD_MAX_SIZE=1)
    def test_file_above_max_size(self):
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.CANTEEN_CREATE, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(
            errors.pop(0)["message"], "Ce fichier est trop grand, merci d'utiliser un fichier de moins de 10 Mo"
        )


@skipIf(settings.SKIP_TESTS_THAT_REQUIRE_INTERNET, "Skipping tests that require internet access")
class CanteensCreateImportApiGroupeTeledeclarationTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.groupe_canteen = CanteenFactory(id=9999999992, production_type=Canteen.ProductionType.GROUPE)
        CanteenFactory(production_type=Canteen.ProductionType.ON_SITE_CENTRAL, groupe=cls.groupe_canteen)
        cls.teledeclaration = DiagnosticFactory(canteen=cls.groupe_canteen, year=2024)
        cls.url = reverse("canteens_create_import")

    @freeze_time(date_in_campaign(2024))
    @authenticate
    def test_error_groupe_with_teledeclaration_during_campaign(self):
        """
        User cannot add a satellite to a groupe that has a teledeclared diagnostic for the current campaign during the teledeclaration campaign
        """
        # Create a teledeclared diagnostic for the groupe
        self.groupe_canteen.managers.add(authenticate.user)
        self.teledeclaration.teledeclare(applicant=authenticate.user)

        # Import
        file_path = "./imports/tests/files/canteens/canteens_create_bad_groupe_teledeclared.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["canteens"]), 0)
        self.assertEqual(len(errors), 1)
        self.assertIn(
            f"Champ 'Groupe' : Le groupe « {self.groupe_canteen.name} » a déjà télédéclaré 2024 il n'est pas possible d'ajouter une cantine tant que la campagne de télédéclaration est en cours, ou il faut annuler la télédéclaration.",
            errors[0]["message"],
        )

    @authenticate
    def test_success_groupe_with_teledeclaration_after_campaign(self):
        """
        User can add a satellite to a groupe that has a teledeclared diagnostic for the current campaign after the teledeclaration campaign
        """
        self.groupe_canteen.managers.add(authenticate.user)

        # Create a teledeclared diagnostic for the groupe
        with freeze_time(date_in_campaign(2024)):
            self.teledeclaration.teledeclare(applicant=authenticate.user)

        # Import
        with freeze_time(date_after_campaign(2024)):
            file_path = "./imports/tests/files/canteens/canteens_create_bad_groupe_teledeclared.csv"
            with open(file_path) as canteen_file:
                response = self.client.post(self.url, {"file": canteen_file})

            self.assertEqual(response.status_code, status.HTTP_200_OK)
            body = response.json()
            errors = body["errors"]
            self.assertEqual(body["count"], 1)
            self.assertEqual(len(body["canteens"]), 1)
            self.assertEqual(len(errors), 0)

    @freeze_time(date_in_campaign(2024))
    @authenticate
    def test_success_groupe_teledeclaration_cancelled_during_campaign(self):
        """
        User can add a satellite to a groupe that does not have a teledeclared diagnostic for the current campaign during the campaign
        """
        # Create a teledeclared diagnostic for the groupe
        self.groupe_canteen.managers.add(authenticate.user)
        self.teledeclaration.teledeclare(applicant=authenticate.user)

        # Cancel the teledeclared diagnostic
        self.teledeclaration.cancel()

        # Import
        file_path = "./imports/tests/files/canteens/canteens_create_bad_groupe_teledeclared.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(body["canteens"]), 1)
        self.assertEqual(len(errors), 0)


@skipIf(settings.SKIP_TESTS_THAT_REQUIRE_INTERNET, "Skipping tests that require internet access")
class CanteensImportApiSuccessTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.url = reverse("canteens_create_import")

    @authenticate
    def test_import_only_canteens(self):
        """
        Should be able to import canteens
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 3)
        assert_import_success_created(self, authenticate.user, ImportType.CANTEEN_CREATE, 3, canteen=None)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 3)
        self.assertEqual(len(body["canteens"]), 3)
        self.assertEqual(len(errors), 0, errors)

    @authenticate
    def test_canteens_import_with_managers(self):
        """
        Should be able to import canteens with managers
        """
        manager = UserFactory(email="manager@example.com")
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good_add_manager.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 1)
        assert_import_success_created(self, authenticate.user, ImportType.CANTEEN_CREATE, 1)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(body["canteens"]), 1)
        self.assertEqual(len(errors), 0, errors)
        self.assertIn(manager, Canteen.objects.first().managers.all())

    @authenticate
    def test_sectors_apostrophes(self):
        """
        Different apostrophes caracters should be accepted but a unique one should be saved
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_sectors.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(Canteen.objects.count(), 2)
        self.assertEqual(
            Canteen.objects.filter(sector_list__contains=[Sector.ENTERPRISE_ENTREPRISE]).distinct().count(),
            2,
        )

        body = response.json()
        self.assertEqual(len(errors), 0, errors)

    @authenticate
    def test_sectors_less_or_equal_max(self):
        """
        Canteen can have 3 sectors or less
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good_max_sectors.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 3)
        self.assertEqual(len(body["canteens"]), 3)
        self.assertEqual(len(errors), 0, errors)
        self.assertEqual(Canteen.objects.count(), 3)

    @authenticate
    def test_import_excel_file(self):
        """
        User can import excel file
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good.xlsx"
        with open(file_path, "rb") as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(errors), 0, errors)
        self.assertEqual(len(body["canteens"]), 1)
        assert_import_success_created(self, authenticate.user, ImportType.CANTEEN_CREATE, 1)
        self.assertEqual(Canteen.objects.count(), 1)

        canteen = Canteen.objects.first()
        self.assertEqual(canteen.creation_user, authenticate.user)
        self.assertEqual(canteen.creation_source, CreationSource.IMPORT)

    @authenticate
    def test_import_with_choices_slug_value(self):
        """
        Should be able to import canteens
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good_choices_slug_values.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 3)
        assert_import_success_created(self, authenticate.user, ImportType.CANTEEN_CREATE, 3)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 3)
        self.assertEqual(len(body["canteens"]), 3)
        self.assertEqual(len(errors), 0, errors)

    @authenticate
    def test_import_with_groupe_id(self):
        """
        Should be able to import canteens with groupe id
        """
        canteen_groupe = CanteenFactory(
            name="Canteen groupe", id=9999999999, production_type=Canteen.ProductionType.GROUPE
        )
        self.assertEqual(Canteen.objects.count(), 1)

        file_path = "./imports/tests/files/canteens/canteens_good_groupe.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Canteen.objects.count(), 2)
        assert_import_success_created(self, authenticate.user, ImportType.CANTEEN_CREATE, 1)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(body["canteens"]), 1)
        self.assertEqual(len(errors), 0, errors)
        canteen_satellite = Canteen.objects.get(siret="50250039850458")
        self.assertEqual(canteen_satellite.groupe, canteen_groupe)

    @authenticate
    def test_import_with_line_ministry(self):
        """
        Should be able to import canteens with line ministry
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good_line_ministry.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 2)
        self.assertEqual(len(body["canteens"]), 2)
        self.assertEqual(len(errors), 0, errors)
        self.assertEqual(Canteen.objects.count(), 2)

        canteen1 = Canteen.objects.get(siret="21340172201787")
        self.assertEqual(canteen1.line_ministry, Canteen.Ministries.SANTE)

        canteen2 = Canteen.objects.get(siret="21010034300016")
        self.assertEqual(canteen2.line_ministry, Canteen.Ministries.AGRICULTURE)

    @authenticate
    def test_import_without_yearly_meal_count(self):
        """
        Should be able to import canteens without yearly meal count (optional)
        """
        self.assertEqual(Canteen.objects.count(), 0)

        file_path = "./imports/tests/files/canteens/canteens_good_without_yearly_meal_count.csv"
        with open(file_path) as canteen_file:
            response = self.client.post(self.url, {"file": canteen_file})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(len(errors), 0, errors)
        self.assertEqual(body["count"], 1)

        canteen = Canteen.objects.get(siret="21340172201787")
        self.assertIsNone(canteen.yearly_meal_count)
        self.assertTrue(canteen.is_filled)
