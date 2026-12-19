from decimal import Decimal
from unittest import skipIf

from django.test.utils import override_settings
from django.urls import reverse
from freezegun import freeze_time
from django.conf import settings
from rest_framework import status
from rest_framework.test import APITestCase

from api.tests.utils import authenticate
from common.tests.utils import date_after_campaign, date_in_campaign, date_in_campaign_correction
from data.factories import CanteenFactory, DiagnosticFactory
from data.models import Canteen, Diagnostic
from imports.models import ImportType
from imports.tests.utils import assert_import_failure_created, assert_import_success_created
from imports.views.diagnostic import DIAGNOSTICS_SIMPLE_SIRET_SCHEMA
from data.models.creation_source import CreationSource


@skipIf(settings.SKIP_TESTS_THAT_REQUIRE_INTERNET, "Skipping tests that require internet access")
class DiagnosticsSimpleImportApiErrorTest(APITestCase):
    def test_cannot_import_if_unauthenticated(self):
        self.assertEqual(Diagnostic.objects.count(), 0)

        response = self.client.post(reverse("diagnostics_simple_import"))

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Diagnostic.objects.count(), 0)

    @authenticate
    def test_validata_header_error(self):
        """
        A file should not be valid if it doesn't contain a valid header
        """
        self.assertEqual(Diagnostic.objects.count(), 0)

        # header missing
        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad_no_header.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 21)  # len(schema["fields"])
        for error in errors:
            self.assertTrue(error["title"].startswith("Valeur incorrecte : vous avez écrit"))

    @authenticate
    def test_validata_header_extra_error(self):
        """
        A file should not be valid if it doesn't contain a valid header
        """
        self.assertEqual(Diagnostic.objects.count(), 0)

        # wrong header
        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad_wrong_header.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)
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
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad_empty_rows.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 2, errors)
        self.assertTrue(
            errors[0]["field"].startswith("ligne vide"),
        )

    @authenticate
    def test_validata_format_error(self):
        """
        Errors returned by Validata
        """
        # creating canteens
        CanteenFactory(siret="82821513700013", managers=[authenticate.user])
        CanteenFactory(siret="82217035300012", managers=[authenticate.user])
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])
        CanteenFactory(siret="90930179110860", managers=[authenticate.user])
        CanteenFactory(siret="73282932000074", managers=[authenticate.user])
        CanteenFactory(siret="82938781909454", managers=[authenticate.user])
        CanteenFactory(siret="15952607273997", managers=[authenticate.user])
        CanteenFactory(siret="42111303053388", managers=[authenticate.user])
        self.assertEqual(Canteen.objects.count(), 8)
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad_format.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 8)
        # Missing required values
        self.assertEqual(errors[0]["field"], "année_bilan")
        self.assertEqual(errors[0]["field_title"], DIAGNOSTICS_SIMPLE_SIRET_SCHEMA.titles["année_bilan"])
        self.assertEqual(errors[0]["message"], "La valeur est obligatoire et doit être renseignée")
        self.assertEqual(errors[1]["field"], "valeur_totale")
        self.assertEqual(errors[1]["field_title"], "Valeur totale annuelle HT")  # champs.json 2025
        self.assertEqual(errors[1]["message"], "La valeur est obligatoire et doit être renseignée")
        self.assertEqual(errors[2]["field"], "valeur_bio")
        self.assertEqual(errors[2]["message"], "La valeur est obligatoire et doit être renseignée")
        self.assertEqual(errors[3]["field"], "valeur_siqo")
        self.assertEqual(errors[3]["message"], "La valeur est obligatoire et doit être renseignée")
        self.assertEqual(errors[4]["field"], "valeur_egalim_autres")
        self.assertEqual(errors[4]["message"], "La valeur est obligatoire et doit être renseignée")
        self.assertEqual(errors[5]["field"], "valeur_viandes_volailles")
        self.assertEqual(errors[5]["message"], "La valeur est obligatoire et doit être renseignée")
        self.assertEqual(errors[6]["field"], "siret")
        self.assertEqual(errors[6]["message"], "La valeur est obligatoire et doit être renseignée")
        # NOTE: no Validata error on the invalid number ("invalid number") & the decimal comma ("20,5")
        # (decimal fields: schema type "any", see test_model_validation_error_invalid_number)
        # Unique SIRET
        self.assertEqual(errors[7]["field"], "siret")
        self.assertEqual(errors[7]["message"], "Les valeurs de cette colonne doivent être uniques")

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_model_validation_error(self):
        """
        Errors returned by model validation
        """
        # creating canteens
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])
        CanteenFactory(siret="21380185500015", managers=[authenticate.user])
        CanteenFactory(siret="21670482500019", managers=[authenticate.user])
        CanteenFactory(siret="21640122400011", managers=[authenticate.user])
        CanteenFactory(siret="21630113500010", managers=[authenticate.user])
        CanteenFactory(siret="21130055300016", managers=[authenticate.user])
        CanteenFactory(siret="21730065600014", managers=[authenticate.user])
        CanteenFactory(siret="21590350100017", managers=[authenticate.user])
        CanteenFactory(siret="21010034300016", managers=[authenticate.user])
        CanteenFactory(siret="92341284500011", managers=[authenticate.user])
        CanteenFactory(siret="40419443300078", managers=[authenticate.user])
        CanteenFactory(siret="83014132100034", managers=[authenticate.user])
        CanteenFactory(siret="11007001800012", managers=[authenticate.user])
        CanteenFactory(siret="21070017500016", managers=[authenticate.user])
        # creating 2 canteens with same siret here to error when this situation exists IRL
        CanteenFactory(siret="21340172201787", skip_validations=True)
        self.assertEqual(Canteen.objects.count(), 15)
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)

        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(errors), 21)
        self.assertEqual(errors[0]["row"], 2)
        self.assertEqual(errors[0]["status"], 400)
        self.assertEqual(
            errors[0]["message"],
            # Note: if the line has other errors, they will not be raised...
            "Plusieurs cantines correspondent au SIRET 21340172201787. Veuillez enlever les doublons pour pouvoir créer le bilan.",
        )
        self.assertEqual(
            errors[1]["message"],
            "Champ 'année' : la valeur '2150' n'est pas valide.",
        )
        self.assertEqual(
            errors[2]["message"],
            "Champ 'Valeur totale annuelle HT' : La valeur totale (HT), 1000, est moins que la valeur (HT) valeur_bio, 1500",
        )
        self.assertEqual(
            errors[3]["message"],
            "Champ 'Valeur totale annuelle HT' : La valeur totale (HT), 1000, est moins que la somme des valeurs d'approvisionnement, 1500",
        )
        self.assertEqual(
            errors[4]["message"],
            "Champ 'Valeur totale annuelle HT' : La valeur totale (HT), 1000, est moins que la somme des valeurs d'approvisionnement, 2000",
        )
        self.assertEqual(
            errors[5]["message"],
            "Champ 'Valeur totale annuelle HT' : La valeur totale (HT), 1000, est moins que la somme des valeurs d'approvisionnement pour le label france, 1600",
        )
        self.assertEqual(
            errors[6]["message"],
            "Champ 'Valeur totale (HT) viandes et volailles fraiches ou surgelées' : La valeur totale (HT) viandes et volailles fraîches ou surgelées, EGalim, 100, est plus que la valeur totale (HT) viandes et volailles, 50",
        )
        self.assertEqual(
            errors[7]["message"],
            "Champ 'Valeur totale (HT) viandes et volailles fraiches ou surgelées' : La valeur (HT) viandes_volailles, 50, est moins que la valeur (HT) viandes_volailles_france, 100",
        )
        self.assertEqual(
            errors[8]["message"],
            "Champ 'Valeur totale (HT) viandes et volailles fraiches ou surgelées' : La valeur totale (HT) viandes et volailles fraîches ou surgelées, Origine France, 100, est plus que la valeur totale (HT) viandes et volailles, 50",
        )
        self.assertEqual(
            errors[9]["message"],
            "Champ 'Valeur totale (HT) poissons et produits aquatiques' : La valeur totale (HT) poissons et produits aquatiques, EGalim, 100, est plus que la valeur totale (HT) poissons et produits aquatiques, 50",
        )
        self.assertEqual(
            errors[10]["message"],
            "Champ 'Valeur totale (HT) poissons et produits aquatiques' : La valeur (HT) produits_de_la_mer, 50, est moins que la valeur (HT) produits_de_la_mer_france, 100",
        )
        self.assertEqual(
            errors[11]["message"],
            "Champ 'Valeur totale (HT) poissons et produits aquatiques' : La valeur totale (HT) poissons et produits aquatiques, Origine France, 100, est plus que la valeur totale (HT) poissons et produits aquatiques, 50",
        )
        self.assertEqual(
            errors[12]["message"],
            # TODO: is this the best field to point to as being wrong? hors bio could be confusing
            "Champ 'Produits SIQO (hors bio) - Valeur annuelle HT' : La somme des valeurs viandes et poissons, EGalim, 300, est plus que la somme des valeurs bio, SIQO, environnementales et autres EGalim, 200",
        )
        self.assertEqual(
            errors[13]["message"],
            "Champ 'Bio - Valeur annuelle HT' : La valeur (HT) bio dont commerce équitable, 150, est plus que la valeur totale (HT) bio, 50",
        )
        self.assertEqual(
            errors[14]["message"],
            "Champ 'Valeur totale (HT) des autres achats EGalim' : La valeur (HT) achats commerce équitable (hors bio), 150, est plus que la valeur totale (HT) des autres achats EGalim, 50",
        )
        # Both totals meat are greater than the total return 2 errors
        self.assertEqual(
            errors[15]["message"],
            "Champ 'Valeur totale (HT) viandes et volailles fraiches ou surgelées' : La valeur (HT) viandes_volailles, 50, est moins que la valeur (HT) viandes_volailles_france, 60",
        )
        self.assertEqual(
            errors[16]["message"],
            "Champ 'Valeur totale (HT) viandes et volailles fraiches ou surgelées' : La valeur totale (HT) viandes et volailles fraîches ou surgelées, EGalim, 60, est plus que la valeur totale (HT) viandes et volailles, 50",
        )
        self.assertEqual(
            errors[17]["message"],
            "Champ 'Valeur totale (HT) viandes et volailles fraiches ou surgelées' : La valeur totale (HT) viandes et volailles fraîches ou surgelées, Origine France, 60, est plus que la valeur totale (HT) viandes et volailles, 50",
        )
        # Both totals meat are greater than the total return 2 errors
        self.assertEqual(
            errors[18]["message"],
            "Champ 'Valeur totale (HT) poissons et produits aquatiques' : La valeur (HT) produits_de_la_mer, 50, est moins que la valeur (HT) produits_de_la_mer_france, 60",
        )
        self.assertEqual(
            errors[19]["message"],
            "Champ 'Valeur totale (HT) poissons et produits aquatiques' : La valeur totale (HT) poissons et produits aquatiques, EGalim, 60, est plus que la valeur totale (HT) poissons et produits aquatiques, 50",
        )
        self.assertEqual(
            errors[20]["message"],
            "Champ 'Valeur totale (HT) poissons et produits aquatiques' : La valeur totale (HT) poissons et produits aquatiques, Origine France, 60, est plus que la valeur totale (HT) poissons et produits aquatiques, 50",
        )

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_model_validation_error_with_fields_not_in_file(self):
        """
        Errors on the fields that are not in the file (here nombre_repas_an) are ignored, but not the others
        """
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad_one_canteen_2026.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2025"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertEqual(
            body["errors"][0]["message"],
            "Champ 'Valeur totale annuelle HT' : La valeur totale (HT), 100, est moins que la valeur (HT) valeur_bio, 500",
        )
        nombre_repas_an_verbose_name = Diagnostic._meta.get_field("nombre_repas_an").verbose_name
        for error in body["errors"]:
            self.assertNotIn(nombre_repas_an_verbose_name, error["message"])

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_model_validation_error_canteen_in_groupe(self):
        """
        Since 2026, a canteen in a groupe must use the COMPLETE diagnostic_type
        """
        canteen_groupe = CanteenFactory(production_type=Canteen.ProductionType.GROUPE)
        CanteenFactory(
            siret="21340172201787",
            production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
            groupe=canteen_groupe,
            managers=[authenticate.user],
        )

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_good_one_canteen.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["errors"]), 1)
        self.assertIn("saisie détaillée", body["errors"][0]["message"])

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_model_validation_error_field_verbose_name_from_champs_json(self):
        """
        The field names in the error messages are those of teledeclaration/<year>/champs.json
        (the column titles of the import schema), not the verbose_name of the model
        """
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_bad_europe.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["errors"]), 2, body["errors"])
        self.assertEqual(
            body["errors"][0]["message"],
            "Champ 'Total des achats origine Europe (hors France) toutes familles de produits confondues' : La valeur (HT) europe, 100, est moins que la valeur (HT) viandes_volailles_europe, 200",
        )
        model_verbose_name = Diagnostic._meta.get_field("valeur_europe").verbose_name
        for error in body["errors"]:
            self.assertNotIn(model_verbose_name, error["message"])

    @authenticate
    def test_schema_version_2026_with_2025_file(self):
        """
        A file in the 2025 format is not valid with schema_version=2026 (header error)
        """
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = (
            "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_seperator_semicolon.csv"
        )
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["errors"]), 1)
        self.assertEqual(body["errors"][0]["field"], "Première ligne du fichier incorrecte")

    @authenticate
    def test_schema_version_unknown(self):
        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_different_canteens.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2024"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["errors"]), 1)
        self.assertEqual(
            body["errors"][0]["message"], "Version de schéma « 2024 » inconnue. Valeurs possibles : 2025, 2026."
        )

    @authenticate
    def test_import_outside_campaign(self):
        """
        Diagnostics can only be imported during the campaign (teledeclaration or correction):
        outside of it, the whole file is rejected
        """
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        for date, file_path, schema_version in [
            # before the 2026 campaign (in 2027)
            (
                "2026-10-30",
                "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_good_one_canteen.csv",
                "2026",
            ),
            (
                date_after_campaign(2025),
                "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_seperator_semicolon.csv",
                "2025",
            ),
        ]:
            with self.subTest(date=date), freeze_time(date):
                with open(file_path) as diag_file:
                    response = self.client.post(
                        reverse("diagnostics_simple_import"),
                        {"file": diag_file, "type": "siret", "schema_version": schema_version},
                    )

                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.assertEqual(Diagnostic.objects.count(), 0)
                assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)
                body = response.json()
                self.assertEqual(body["count"], 0)
                self.assertEqual(len(body["errors"]), 1)
                self.assertEqual(
                    body["errors"][0]["message"],
                    "Ce n'est pas possible d'importer des bilans hors de la période de la campagne",
                )

    @authenticate
    @override_settings(UPLOAD_MAX_SIZE=1)
    def test_file_above_max_size(self):
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_different_canteens.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(
            errors[0]["message"], "Ce fichier est trop grand, merci d'utiliser un fichier de moins de 10 Mo"
        )

    @authenticate
    def test_file_bad_format(self):
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad_file_format.ods"
        with open(file_path, "rb") as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertIn("Une erreur inconnue", errors[0]["message"])

    @authenticate
    def test_update_diagnostic_teledeclared(self):
        """
        If a diagnostic with a valid TD already exists for the canteen, throw an error
        If the TD is cancelled, allow update
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])
        diagnostic = DiagnosticFactory(canteen=canteen, year=2025, valeur_totale=1)

        with freeze_time(date_in_campaign(2025)):
            diagnostic.teledeclare(applicant=authenticate.user)

            file_path = (
                "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_seperator_semicolon.csv"
            )
            with open(file_path) as diag_file:
                response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

            self.assertEqual(response.status_code, status.HTTP_200_OK)
            body = response.json()
            errors = body["errors"]
            self.assertEqual(body["count"], 0)
            self.assertEqual(
                errors[0]["message"],
                "Ce n'est pas possible de modifier un bilan télédéclaré. Veuillez retirer cette ligne, ou annuler la télédéclaration.",
            )
            self.assertEqual(diagnostic.valeur_totale, 1)

            # now test cancelled TD
            diagnostic.cancel()
            with open(file_path) as diag_file:
                response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

            self.assertEqual(response.status_code, status.HTTP_200_OK)
            body = response.json()
            errors = body["errors"]
            self.assertEqual(body["count"], 1)
            self.assertEqual(len(errors), 0, errors)

            diagnostic.refresh_from_db()
            self.assertEqual(diagnostic.valeur_totale, 1000)

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_canteen_not_found_with_siret(self):
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = (
            "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_seperator_semicolon.csv"
        )
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(
            errors[0]["message"],
            "Une cantine avec le siret « 21340172201787 » n'existe pas sur la plateforme.",
        )

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_user_not_canteen_manager(self):
        CanteenFactory(siret="21340172201787", managers=[])
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = (
            "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_seperator_semicolon.csv"
        )
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(errors[0]["message"], "Vous n'êtes pas un gestionnaire de cette cantine.")

    @authenticate
    def test_when_errors_count_is_0(self):
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_bad_one_error.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertTrue(len(body["errors"]) > 0)


@skipIf(settings.SKIP_TESTS_THAT_REQUIRE_INTERNET, "Skipping tests that require internet access")
class DiagnosticsSimpleImportApiSuccessTest(APITestCase):
    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_diagnostics_created(self):
        """
        Given valid data, multiple diagnostics are created for multiple canteens,
        the authenticated user is added as the manager
        """
        siret_canteen_1 = "21340172201787"
        siret_canteen_2 = "73282932000074"
        canteen_1 = CanteenFactory(siret=siret_canteen_1, managers=[authenticate.user])
        canteen_2 = CanteenFactory(siret=siret_canteen_2, managers=[authenticate.user])
        self.assertEqual(Canteen.objects.count(), 2)
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_different_canteens.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 2)
        assert_import_success_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, 2)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 2)
        self.assertEqual(len(errors), 0, errors)
        self.assertIn("seconds", body)

        diagnostic_1 = Diagnostic.objects.get(canteen_id=canteen_1.id)
        self.assertEqual(diagnostic_1.year, 2025)
        self.assertEqual(diagnostic_1.valeur_totale, 1000)
        self.assertEqual(diagnostic_1.valeur_bio, 500)
        self.assertEqual(diagnostic_1.valeur_bio_dont_commerce_equitable, 250)
        self.assertEqual(diagnostic_1.valeur_siqo, Decimal("100.1"))
        self.assertEqual(diagnostic_1.valeur_externalites_performance, 10)
        self.assertEqual(diagnostic_1.valeur_egalim_autres, 20)
        self.assertEqual(diagnostic_1.valeur_egalim_autres_dont_commerce_equitable, 15)
        self.assertEqual(diagnostic_1.valeur_viandes_volailles, 2)
        self.assertEqual(diagnostic_1.valeur_viandes_volailles_egalim, 1)
        self.assertEqual(diagnostic_1.valeur_viandes_volailles_france, 1)
        self.assertEqual(diagnostic_1.valeur_produits_de_la_mer, 3)
        self.assertEqual(diagnostic_1.valeur_produits_de_la_mer_egalim, 1)
        self.assertEqual(diagnostic_1.valeur_produits_de_la_mer_france, 1)
        self.assertEqual(diagnostic_1.valeur_fruits_et_legumes_france, Decimal("1.1"))
        self.assertEqual(diagnostic_1.valeur_charcuterie_france, Decimal("1.2"))
        self.assertEqual(diagnostic_1.valeur_produits_laitiers_france, Decimal("1.3"))
        self.assertEqual(diagnostic_1.valeur_boulangerie_france, Decimal("1.4"))
        self.assertEqual(diagnostic_1.valeur_boissons_france, Decimal("1.5"))
        self.assertEqual(diagnostic_1.valeur_autres_france, Decimal("1.6"))
        self.assertEqual(diagnostic_1.diagnostic_type, Diagnostic.DiagnosticType.SIMPLE)
        self.assertEqual(diagnostic_1.creation_user, authenticate.user)
        self.assertEqual(diagnostic_1.creation_source, CreationSource.IMPORT)

        diagnostic_2 = Diagnostic.objects.get(canteen_id=canteen_2.id)
        self.assertEqual(diagnostic_2.year, 2025)
        self.assertEqual(diagnostic_2.valeur_totale, 200)
        self.assertEqual(diagnostic_2.valeur_bio, 0)
        self.assertEqual(diagnostic_2.valeur_bio_dont_commerce_equitable, 0)
        self.assertEqual(diagnostic_2.valeur_siqo, 0)
        self.assertEqual(diagnostic_2.valeur_externalites_performance, 0)
        self.assertEqual(diagnostic_2.valeur_egalim_autres, 0)
        self.assertEqual(diagnostic_2.valeur_egalim_autres_dont_commerce_equitable, 0)
        self.assertEqual(diagnostic_2.valeur_viandes_volailles, 0)
        self.assertEqual(diagnostic_2.valeur_viandes_volailles_egalim, 0)
        self.assertEqual(diagnostic_2.valeur_viandes_volailles_france, None)
        self.assertEqual(diagnostic_2.valeur_produits_de_la_mer, 0)
        self.assertEqual(diagnostic_2.valeur_produits_de_la_mer_egalim, 0)
        self.assertEqual(diagnostic_2.valeur_produits_de_la_mer_france, None)
        self.assertEqual(diagnostic_2.valeur_fruits_et_legumes_france, None)
        self.assertEqual(diagnostic_2.valeur_charcuterie_france, None)
        self.assertEqual(diagnostic_2.valeur_produits_laitiers_france, None)
        self.assertEqual(diagnostic_2.valeur_boulangerie_france, None)
        self.assertEqual(diagnostic_2.valeur_boissons_france, None)
        self.assertEqual(diagnostic_2.valeur_autres_france, None)
        self.assertEqual(diagnostic_2.diagnostic_type, Diagnostic.DiagnosticType.SIMPLE)
        self.assertEqual(diagnostic_2.creation_source, CreationSource.IMPORT)

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_diagnostics_created_excel_file_with_zero_values(self):
        """
        Excel file: Validata returns the numbers as numbers (and not as strings like in a CSV file)
        A 0 is a value: it must not be considered as empty (valeur_bio & valeur_siqo are required)
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_good_zero_values.xlsx"
        with open(file_path, "rb") as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body["errors"]), 0, body["errors"])
        self.assertEqual(body["count"], 1)

        diagnostic = Diagnostic.objects.get(canteen_id=canteen.id)
        self.assertEqual(diagnostic.valeur_bio, 0)
        self.assertEqual(diagnostic.valeur_siqo, 0)
        self.assertIsNone(diagnostic.valeur_bio_dont_commerce_equitable)  # empty cell

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_diagnostics_created_excel_file(self):
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])
        self.assertEqual(Canteen.objects.count(), 1)
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_good.xlsx"
        with open(file_path, "rb") as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 1)
        assert_import_success_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, 1)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(errors), 0, errors)

        diagnostic_1 = Diagnostic.objects.get(canteen_id=canteen.id)
        self.assertEqual(diagnostic_1.year, 2025)
        self.assertEqual(diagnostic_1.valeur_totale, 1000)
        self.assertEqual(diagnostic_1.valeur_bio, 500)
        self.assertEqual(diagnostic_1.valeur_bio_dont_commerce_equitable, 250)
        self.assertEqual(diagnostic_1.valeur_siqo, Decimal("100.1"))
        self.assertEqual(diagnostic_1.valeur_externalites_performance, 10)
        self.assertEqual(diagnostic_1.valeur_egalim_autres, 20)
        self.assertEqual(diagnostic_1.valeur_egalim_autres_dont_commerce_equitable, 15)
        self.assertEqual(diagnostic_1.valeur_viandes_volailles, 2)
        self.assertEqual(diagnostic_1.valeur_viandes_volailles_egalim, 1)
        self.assertEqual(diagnostic_1.valeur_viandes_volailles_france, 1)
        self.assertEqual(diagnostic_1.valeur_produits_de_la_mer, 3)
        self.assertEqual(diagnostic_1.valeur_produits_de_la_mer_egalim, 1)
        self.assertEqual(diagnostic_1.valeur_produits_de_la_mer_france, 1)
        self.assertEqual(diagnostic_1.valeur_fruits_et_legumes_france, Decimal("1.1"))
        self.assertEqual(diagnostic_1.valeur_charcuterie_france, Decimal("1.2"))
        self.assertEqual(diagnostic_1.valeur_produits_laitiers_france, Decimal("1.3"))
        self.assertEqual(diagnostic_1.valeur_boulangerie_france, Decimal("1.4"))
        self.assertEqual(diagnostic_1.valeur_boissons_france, Decimal("1.5"))
        self.assertEqual(diagnostic_1.valeur_autres_france, Decimal("1.6"))
        self.assertEqual(diagnostic_1.diagnostic_type, Diagnostic.DiagnosticType.SIMPLE)
        self.assertEqual(diagnostic_1.creation_source, CreationSource.IMPORT)

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_diagnostics_created_with_schema_version_2026(self):
        """
        The 2026 format has no année_bilan column: the diagnostics are those of the current campaign year
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_good_one_canteen.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body["errors"]), 0, body["errors"])
        self.assertEqual(body["count"], 1)
        assert_import_success_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, 1)

        diagnostic = Diagnostic.objects.get(canteen_id=canteen.id)
        self.assertEqual(diagnostic.year, 2026)
        self.assertEqual(diagnostic.diagnostic_type, Diagnostic.DiagnosticType.SIMPLE)
        self.assertEqual(diagnostic.nombre_repas_an, 42000)
        self.assertEqual(diagnostic.valeur_totale, 1000)
        self.assertEqual(diagnostic.valeur_fruits_et_legumes, 250)

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_diagnostics_created_with_decimal_comma(self):
        """
        Both decimal separators are accepted: "." & ","
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_good_decimal_comma.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body["errors"]), 0, body["errors"])
        self.assertEqual(body["count"], 1)

        diagnostic = Diagnostic.objects.get(canteen_id=canteen.id)
        self.assertEqual(diagnostic.valeur_totale, Decimal("1000.5"))  # "1000,5"
        self.assertEqual(diagnostic.valeur_bio, Decimal("200.25"))  # "200.25"
        self.assertEqual(diagnostic.valeur_siqo, Decimal("100.1"))  # "100,1"

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_diagnostics_created_with_siret_with_spaces(self):
        """
        The spaces in the siret are removed (e.g. " 213 401 722 01787 ", with a non-breaking space)
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_good_siret_with_spaces.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body["errors"]), 0, body["errors"])
        self.assertEqual(body["count"], 1)
        self.assertTrue(Diagnostic.objects.filter(canteen_id=canteen.id, year=2026).exists())

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_diagnostics_created_excel_file_with_siret_leading_zero(self):
        """
        Excel number cell: the leading 0 of the siret is lost (5980406200087 instead of "05980406200087"), it is added back
        """
        canteen = CanteenFactory(siret="05980406200087", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_good_siret_leading_zero.xlsx"
        with open(file_path, "rb") as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body["errors"]), 0, body["errors"])
        self.assertEqual(body["count"], 1)
        self.assertTrue(Diagnostic.objects.filter(canteen_id=canteen.id, year=2026).exists())

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_model_validation_error_invalid_number(self):
        """
        Decimal fields: their schema type is "any" (to accept both decimal separators), the number is checked by the model
        """
        CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_2026_bad_invalid_number.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2026"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        body = response.json()
        self.assertEqual(body["count"], 0)
        self.assertEqual(len(body["errors"]), 1, body["errors"])
        error = body["errors"][0]
        self.assertEqual(error["row"], 2)
        self.assertTrue(
            error["message"].startswith(
                "Champ 'Total des achats alimentaires toutes familles de produits confondues' :"
            ),
            error["message"],
        )
        self.assertIn("nombre décimal", error["message"])

    @freeze_time(date_in_campaign(2026))
    @authenticate
    def test_diagnostics_created_with_fields_not_in_file(self):
        """
        The 2025 format has no nombre_repas_an column (required for 2026 diagnostics):
        the diagnostic is created anyway, nombre_repas_an will be filled in later
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])

        file_path = "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_2026.csv"
        with open(file_path) as diag_file:
            response = self.client.post(
                reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret", "schema_version": "2025"}
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body["errors"]), 0, body["errors"])
        self.assertEqual(body["count"], 1)

        diagnostic = Diagnostic.objects.get(canteen_id=canteen.id)
        self.assertEqual(diagnostic.year, 2026)
        self.assertEqual(diagnostic.valeur_totale, 1000)
        self.assertIsNone(diagnostic.nombre_repas_an)

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_update_existing_diagnostic(self):
        """
        If a diagnostic already exists for the canteen,
        update the diag with data from import file
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])
        diagnostic = DiagnosticFactory(canteen=canteen, year=2025, valeur_totale=1)

        file_path = (
            "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_seperator_semicolon.csv"
        )
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        assert_import_success_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_SIRET, 1)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(errors), 0, errors)

        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_totale, 1000)
        self.assertEqual(diagnostic.valeur_bio, 500)

    @authenticate
    def test_update_diagnostic_cancelled_during_correction_campaign(self):
        """
        If a canteen has a cancelled diagnostic,
        it can import a new diagnostic during the correction campaign
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user])
        diagnostic = DiagnosticFactory(canteen=canteen, year=2025, valeur_totale=1)

        with freeze_time(date_in_campaign(2025)):
            diagnostic.teledeclare(applicant=authenticate.user)

        with freeze_time(date_in_campaign_correction(2025)):
            diagnostic.cancel()

            file_path = (
                "./imports/tests/files/diagnostics_simple/diagnostics_simple_good_one_canteen_seperator_semicolon.csv"
            )
            with open(file_path) as diag_file:
                response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "siret"})

            self.assertEqual(response.status_code, status.HTTP_200_OK)
            diagnostic.refresh_from_db()
            self.assertEqual(diagnostic.valeur_totale, 1000)
            self.assertEqual(diagnostic.valeur_bio, 500)


@skipIf(settings.SKIP_TESTS_THAT_REQUIRE_INTERNET, "Skipping tests that require internet access")
class DiagnosticsSimpleImportIdApiErrorTest(APITestCase):
    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_canteen_not_found_with_id(self):
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics/diagnostics_simple_good_id.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "id"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_ID, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors.pop(0)["message"], "Une cantine avec l'id « 949 » n'existe pas sur la plateforme.")

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_user_not_canteen_manager_with_id(self):
        CanteenFactory(id=949, managers=[])
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics/diagnostics_simple_good_id.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "id"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 0)
        assert_import_failure_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_ID, file_path)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 0)
        self.assertEqual(errors[0]["message"], "Vous n'êtes pas un gestionnaire de cette cantine.")


@skipIf(settings.SKIP_TESTS_THAT_REQUIRE_INTERNET, "Skipping tests that require internet access")
class DiagnosticsSimpleImportIdApiSuccessTest(APITestCase):
    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_import_with_canteen_id(self):
        """
        Tests that can import a file with id instead of siret
        """
        CanteenFactory(siret="21340172201787", managers=[authenticate.user], id=949)
        self.assertEqual(Diagnostic.objects.count(), 0)

        file_path = "./imports/tests/files/diagnostics/diagnostics_simple_good_id.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "id"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Diagnostic.objects.count(), 1)
        assert_import_success_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_ID, 1)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(errors), 0, errors)

        diagnostic = Diagnostic.objects.get(canteen_id=949)
        self.assertEqual(diagnostic.year, 2025)
        self.assertEqual(diagnostic.valeur_totale, 1000)
        self.assertEqual(diagnostic.valeur_bio, 500)
        self.assertEqual(diagnostic.valeur_bio_dont_commerce_equitable, 250)
        self.assertEqual(diagnostic.valeur_siqo, Decimal("100.1"))
        self.assertEqual(diagnostic.valeur_externalites_performance, 10)
        self.assertEqual(diagnostic.valeur_egalim_autres, 20)
        self.assertEqual(diagnostic.valeur_egalim_autres_dont_commerce_equitable, 15)
        self.assertEqual(diagnostic.valeur_viandes_volailles, 2)
        self.assertEqual(diagnostic.valeur_viandes_volailles_egalim, 1)
        self.assertEqual(diagnostic.valeur_viandes_volailles_france, 1)
        self.assertEqual(diagnostic.valeur_produits_de_la_mer, 3)
        self.assertEqual(diagnostic.valeur_produits_de_la_mer_egalim, 1)
        self.assertEqual(diagnostic.valeur_produits_de_la_mer_france, 1)
        self.assertEqual(diagnostic.valeur_fruits_et_legumes_france, Decimal("1.1"))
        self.assertEqual(diagnostic.valeur_charcuterie_france, Decimal("1.2"))
        self.assertEqual(diagnostic.valeur_produits_laitiers_france, Decimal("1.3"))
        self.assertEqual(diagnostic.valeur_boulangerie_france, Decimal("1.4"))
        self.assertEqual(diagnostic.valeur_boissons_france, Decimal("1.5"))
        self.assertEqual(diagnostic.valeur_autres_france, Decimal("1.6"))
        self.assertEqual(diagnostic.diagnostic_type, Diagnostic.DiagnosticType.SIMPLE)
        self.assertEqual(diagnostic.creation_source, CreationSource.IMPORT)

    @freeze_time(date_in_campaign(2025))
    @authenticate
    def test_update_existing_diagnostic_with_id(self):
        """
        If a diagnostic already exists for the canteen (found by id),
        update the diag with data from import file
        """
        canteen = CanteenFactory(siret="21340172201787", managers=[authenticate.user], id=949)
        diagnostic = DiagnosticFactory(canteen=canteen, year=2025, valeur_totale=1)

        file_path = "./imports/tests/files/diagnostics/diagnostics_simple_good_id.csv"
        with open(file_path) as diag_file:
            response = self.client.post(reverse("diagnostics_simple_import"), {"file": diag_file, "type": "id"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        assert_import_success_created(self, authenticate.user, ImportType.DIAGNOSTIC_SIMPLE_ID, 1, canteen=canteen)
        body = response.json()
        errors = body["errors"]
        self.assertEqual(body["count"], 1)
        self.assertEqual(len(errors), 0, errors)

        diagnostic.refresh_from_db()
        self.assertEqual(diagnostic.valeur_totale, 1000)
        self.assertEqual(diagnostic.valeur_bio, 500)
