from django.core.cache import cache
from django.core.management import call_command
from django.urls import reverse
from freezegun import freeze_time
from rest_framework import status
from rest_framework.test import APITestCase

from common.cache.utils import CACHE_GET_QUERY_COUNT, CACHE_SET_QUERY_COUNT
from common.tests.utils import date_after_campaign, date_in_campaign
from data.factories import CanteenFactory, DiagnosticFactory, UserFactory
from data.models import Canteen, Diagnostic, Sector, SectorCategory
from macantine.tests.test_etl_common import setUpTestData as ETLCommonSetUpTestData

year_data = 2023
STATS_ENDPOINT_QUERY_COUNT = 6
# The "region" filter changes the queryset shape (an extra query), so the filtered,
# never-cached path has a different query count than the cacheable year-only path above.
STATS_ENDPOINT_FILTERED_QUERY_COUNT = 7


class CanteenStatsApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        user = UserFactory()
        with freeze_time(date_in_campaign(2023)):
            cls.canteen_1 = CanteenFactory(
                siret="21010034300016",
                city_insee_code="01034",
                epci="243400017",
                pat_list=["1"],
                department="01",
                region="84",
                sector_list=[],
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.CENTRAL,
                economic_model=Canteen.EconomicModel.PUBLIC,
                managers=[user],
                skip_validations=True,
            )
            canteen_diagnostic_1 = DiagnosticFactory(
                canteen=cls.canteen_1,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                year=year_data,
                valeur_totale=100,
                valeur_bio=20,
                valeur_siqo=30,
                valeur_externalites_performance=None,
                valeur_egalim_autres=None,
                diagnostic_gaspillage_realise=False,
                actions_gaspillage_realisees=[],
                menu_vegetarien_frequence=Diagnostic.MenuVegetarienFrequence.QUOTIDIEN,
                plastique_ustensile_remplace=False,
                information_qualite_durable=False,
            )
            canteen_diagnostic_1.teledeclare(
                applicant=user, skip_validations=True
            )  # legacy production_type: not valid anymore
            cls.canteen_2 = CanteenFactory(
                siret="40419443300078",
                city_insee_code="69123",
                epci="243400017",
                pat_list=["1", "2"],
                department="69",
                region="84",
                sector_list=[Sector.ENTERPRISE_ENTREPRISE],
                management_type=Canteen.ManagementType.DIRECT,
                production_type=Canteen.ProductionType.CENTRAL_SERVING,
                economic_model=Canteen.EconomicModel.PUBLIC,
                managers=[user],
                skip_validations=True,
            )
            canteen_diagnostic_2 = DiagnosticFactory(
                canteen=cls.canteen_2,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                year=year_data,
                valeur_totale=1000,
                valeur_bio=400,
                valeur_siqo=500,
                valeur_externalites_performance=0,
                valeur_egalim_autres=0,
                diagnostic_gaspillage_realise=True,
                actions_gaspillage_realisees=[
                    Diagnostic.ActionsGaspillage.INSCRIPTION,
                    Diagnostic.ActionsGaspillage.SENSIBILISATION,
                ],
                dons_convention=True,
                menu_vegetarien_frequence=Diagnostic.MenuVegetarienFrequence.MOINS_HEBDO,
                plastique_contenant_cuisson_remplace=True,
                plastique_contenant_service_remplace=True,
                plastique_bouteille_remplace=True,
                plastique_ustensile_remplace=True,
                information_qualite_durable=True,
            )
            canteen_diagnostic_2.teledeclare(
                applicant=user, skip_validations=True
            )  # legacy production_type: not valid anymore
            cls.canteen_3 = CanteenFactory(
                siret="21380185500015",
                city_insee_code="38185",
                epci="200040715",
                pat_list=["2"],
                department="38",
                region="84",
                sector_list=[Sector.ENTERPRISE_ENTREPRISE, Sector.SOCIAL_CRECHE, Sector.EDUCATION_PRIMAIRE],
                management_type=Canteen.ManagementType.CONCEDED,
                production_type=Canteen.ProductionType.ON_SITE,
                economic_model=Canteen.EconomicModel.PRIVATE,
                managers=[user],
            )
            canteen_diagnostic_3 = DiagnosticFactory(
                canteen=cls.canteen_3,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                year=year_data,
                valeur_totale=100,
                valeur_bio=100,
                valeur_siqo=0,
                valeur_externalites_performance=0,
                valeur_egalim_autres=0,
                plastique_contenant_cuisson_remplace=True,
                plastique_contenant_service_remplace=True,
                plastique_bouteille_remplace=True,
                plastique_ustensile_remplace=True,
                information_qualite_durable=True,
            )
            canteen_diagnostic_3.teledeclare(applicant=user)
            cls.canteen_4 = CanteenFactory(
                siret="21590350100017",
                city_insee_code="59350",
                epci="200093201",
                pat_list=["3"],
                department="59",
                region="32",
                sector_list=[Sector.SOCIAL_CRECHE],
                management_type=Canteen.ManagementType.CONCEDED,
                production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
                economic_model=Canteen.EconomicModel.PRIVATE,
                central_producer_siret=cls.canteen_1.siret,
            )
            cls.canteen_5_empty = CanteenFactory(
                siret="21670482500019",
                city_insee_code="67048",
                epci="200070023",
                pat_list=[],
                department="67",
                region="44",
                sector_list=[],
                management_type=None,
                production_type=None,
                economic_model=None,
                skip_validations=True,
            )
        with freeze_time("1990-01-01"):
            cls.canteen_old_armee = CanteenFactory(
                siret="21730065600014",
                city_insee_code="00002",
                epci=None,
                sector_list=[Sector.ADMINISTRATION_PRISON],
                management_type=Canteen.ManagementType.CONCEDED,
                production_type=Canteen.ProductionType.ON_SITE_CENTRAL,
                economic_model=Canteen.EconomicModel.PUBLIC,
                line_ministry=Canteen.Ministries.ARMEE,
                central_producer_siret=cls.canteen_1.siret,
            )
            DiagnosticFactory(
                canteen=cls.canteen_old_armee,
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                year=1990,
            )
        cls.url = reverse("canteen_statistics")

    def setUp(self):
        cache.clear()  # clear cache before each test

    def test_query_count(self):
        self.assertEqual(Canteen.objects.count(), 6)
        self.assertEqual(Diagnostic.objects.count(), 4)
        self.assertEqual(Diagnostic.objects.teledeclared().count(), 3)
        with self.assertNumQueries(STATS_ENDPOINT_QUERY_COUNT + CACHE_GET_QUERY_COUNT + CACHE_SET_QUERY_COUNT):
            response = self.client.get(self.url, {"year": year_data})
            self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_canteen_count_include_deletion_and_creation_dates(self):
        with freeze_time(date_in_campaign(2023)):
            self.canteen_1.delete(skip_validations=True)  # legacy CENTRAL

        with freeze_time(date_after_campaign(2023)):
            self.canteen_3.delete()
            CanteenFactory()

        # We have :
        # - 5 canteens created before or during the campaign in the setup
        # - 1 canteen deleted during the campaign
        # - 1 canteen deleted after the campaign
        # - 1 canteen created after the campaign
        response = self.client.get(self.url, {"year": year_data})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 4)  # 5 - 1

        response = self.client.get(self.url, {"year": 2025})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 4)  # 5 - 1 - 1 + 1

    def test_canteen_statistics(self):
        response = self.client.get(self.url, {"year": year_data})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 5)
        self.assertEqual(body["teledeclarationsCount"], 3)
        self.assertEqual(body["bioPercent"], 43)
        self.assertEqual(body["sustainablePercent"], 44)
        self.assertEqual(body["egalimPercent"], 87)  # 43 + 44
        self.assertEqual(body["approPercent"], 100)
        sector_categories = body["sectorCategories"]
        self.assertEqual(sector_categories[SectorCategory.EDUCATION], 1)
        self.assertEqual(sector_categories[SectorCategory.ENTERPRISE], 2)
        self.assertEqual(sector_categories[SectorCategory.SOCIAL], 2)
        self.assertEqual(sector_categories["inconnu"], 0)
        management_types = body["managementTypes"]
        self.assertEqual(management_types[Canteen.ManagementType.DIRECT], 2)
        self.assertEqual(management_types[Canteen.ManagementType.CONCEDED], 2)
        self.assertEqual(management_types["inconnu"], 1)
        production_types = body["productionTypes"]
        self.assertEqual(production_types[Canteen.ProductionType.CENTRAL], 1)
        self.assertEqual(production_types["centralServing"], 1)  # Canteen.ProductionType.CENTRAL_SERVING
        self.assertEqual(production_types[Canteen.ProductionType.ON_SITE], 1)
        self.assertEqual(production_types["siteCookedElsewhere"], 1)  # Canteen.ProductionType.ON_SITE_CENTRAL
        self.assertEqual(production_types["inconnu"], 1)
        economic_models = body["economicModels"]
        self.assertEqual(economic_models[Canteen.EconomicModel.PUBLIC], 2)
        self.assertEqual(economic_models[Canteen.EconomicModel.PRIVATE], 2)
        self.assertEqual(economic_models["inconnu"], 1)

    def test_stats_diagnostic_simple(self):
        """
        The endpoint must take into consideration the simplified diagnostic
        fields for EGalim stats
        """
        past_year = 2021
        with freeze_time(date_in_campaign(2021)):
            user = UserFactory()
            canteen = CanteenFactory(siret="11007001800012", managers=[user])
            # Diagnostic that should display 20% Bio and 45% other EGalim
            canteen_diagnostic = DiagnosticFactory(
                diagnostic_type=Diagnostic.DiagnosticType.SIMPLE,
                canteen=canteen,
                year=past_year,
                creation_date=date_in_campaign(2021),
                valeur_totale=1000,
                valeur_bio=200,
                valeur_siqo=150,
                valeur_externalites_performance=150,
                valeur_egalim_autres=150,
                valeur_viandes_volailles=200,
                valeur_viandes_volailles_egalim=100,
                valeur_viandes_volailles_france=50,
                valeur_produits_de_la_mer=10,
                valeur_produits_de_la_mer_egalim=8,
            )
            canteen_diagnostic.teledeclare(applicant=user)

        response = self.client.get(self.url, {"year": past_year})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 1)  # canteens created in 2024 are not returned
        self.assertEqual(body["teledeclarationsCount"], 1)
        self.assertEqual(body["bioPercent"], 20)
        self.assertEqual(body["sustainablePercent"], 45)  # 15 + 15 + 15
        self.assertEqual(body["egalimPercent"], 65)  # 20 + 45
        self.assertEqual(body["viandesVolaillesEgalimPercent"], 50)
        self.assertEqual(body["viandesVolaillesFrancePercent"], 25)
        self.assertEqual(body["produitsDeLaMerEgalimPercent"], 80)
        self.assertEqual(body["approPercent"], 100)

    def test_stats_viandes_poissons_egalim_sample(self):
        """
        viandesVolaillesProduitsDeLaMerEgalimPercent: only the diagnostics with both families > 0
        and both EGalim values filled (same sample as the report & the open data)
        """
        past_year = 2021
        with freeze_time(date_in_campaign(2021)):
            user = UserFactory()
            common = {
                "diagnostic_type": Diagnostic.DiagnosticType.SIMPLE,
                "year": past_year,
                "creation_date": date_in_campaign(2021),
                "valeur_totale": 10000,
                "valeur_bio": 2000,
            }
            # in the sample: (100 + 8) / (200 + 10) = 51%
            diagnostic_in_sample = DiagnosticFactory(
                canteen=CanteenFactory(managers=[user]),
                valeur_viandes_volailles=200,
                valeur_viandes_volailles_egalim=100,
                valeur_produits_de_la_mer=10,
                valeur_produits_de_la_mer_egalim=8,
                **common,
            )
            # not in the sample: produits de la mer not filled
            diagnostic_not_in_sample = DiagnosticFactory(
                canteen=CanteenFactory(managers=[user]),
                valeur_viandes_volailles=1000,
                valeur_viandes_volailles_egalim=0,
                valeur_produits_de_la_mer=None,
                valeur_produits_de_la_mer_egalim=None,
                **common,
            )
            diagnostic_in_sample.teledeclare(applicant=user)
            diagnostic_not_in_sample.teledeclare(applicant=user)

        response = self.client.get(self.url, {"year": past_year})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["teledeclarationsCount"], 2)
        self.assertEqual(body["viandesVolaillesProduitsDeLaMerEgalimPercent"], 51)  # 9% with all the diagnostics
        self.assertEqual(body["viandesVolaillesEgalimPercent"], 8)  # all the diagnostics: 100 / 1200

    def test_stats_viandes_volailles_france_sample(self):
        """
        viandesVolaillesFrancePercent: only the diagnostics with viandes & volailles > 0
        and the France value filled (same sample as the report)
        """
        past_year = 2021
        with freeze_time(date_in_campaign(2021)):
            user = UserFactory()
            common = {
                "diagnostic_type": Diagnostic.DiagnosticType.SIMPLE,
                "year": past_year,
                "creation_date": date_in_campaign(2021),
                "valeur_totale": 10000,
                "valeur_bio": 2000,
            }
            # in the sample: 150 / 200 = 75%
            diagnostic_in_sample = DiagnosticFactory(
                canteen=CanteenFactory(managers=[user]),
                valeur_viandes_volailles=200,
                valeur_viandes_volailles_egalim=100,
                valeur_viandes_volailles_france=150,
                **common,
            )
            # not in the sample: France value not filled
            diagnostic_not_in_sample = DiagnosticFactory(
                canteen=CanteenFactory(managers=[user]),
                valeur_viandes_volailles=1000,
                valeur_viandes_volailles_egalim=0,
                valeur_viandes_volailles_france=None,
                **common,
            )
            diagnostic_in_sample.teledeclare(applicant=user)
            diagnostic_not_in_sample.teledeclare(applicant=user)

        response = self.client.get(self.url, {"year": past_year})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["teledeclarationsCount"], 2)
        self.assertEqual(body["viandesVolaillesFrancePercent"], 75)  # 13% with all the diagnostics
        self.assertEqual(body["viandesVolaillesEgalimPercent"], 8)  # all the diagnostics: 100 / 1200

    def test_stats_diagnostic_complete(self):
        """
        The endpoint must take into consideration the complete diagnostic
        fields for EGalim stats
        """
        past_year = 2021
        with freeze_time(date_in_campaign(2021)):
            user = UserFactory()
            canteen = CanteenFactory(siret="11007001800012", managers=[user])
            # Diagnostic that should display 20% Bio and 45% other EGalim
            canteen_diagnostic = DiagnosticFactory(
                diagnostic_type=Diagnostic.DiagnosticType.COMPLETE,
                canteen=canteen,
                year=past_year,
                creation_date=date_in_campaign(2021),
                valeur_totale=1000,
                valeur_viandes_volailles_bio=100,  # valeur_bio (part 1/2)
                valeur_boissons_bio=100,  # valeur_bio (part 2/2)
                valeur_fruits_et_legumes_label_rouge=150,  # valeur_siqo
                valeur_fruits_et_legumes_externalites=150,  # valeur_externalites_performance
                valeur_charcuterie_hve=142,  # valeur_egalim_autres (part 1/2)
                valeur_produits_de_la_mer_hve=8,  # valeur_egalim_autres (part 2/2)
                valeur_viandes_volailles=200,
                valeur_viandes_volailles_france=50,
                valeur_produits_de_la_mer=10,
            )
            canteen_diagnostic.teledeclare(applicant=user)

        response = self.client.get(self.url, {"year": past_year})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 1)  # canteens created in 2024 are not returned
        self.assertEqual(body["teledeclarationsCount"], 1)
        self.assertEqual(body["bioPercent"], 20)
        self.assertEqual(body["sustainablePercent"], 45)  # 15 + 15 + 15 (same denominator)
        self.assertEqual(body["egalimPercent"], 65)  # 20 + 45 (same denominator)
        self.assertEqual(body["viandesVolaillesEgalimPercent"], 50)
        self.assertEqual(body["viandesVolaillesFrancePercent"], 25)
        self.assertEqual(body["produitsDeLaMerEgalimPercent"], 80)
        self.assertEqual(body["viandesVolaillesProduitsDeLaMerEgalimPercent"], 51)
        self.assertEqual(body["approPercent"], 100)

    def test_filter_out_armee(self):
        # Database
        self.assertEqual(Canteen.objects.count(), 6)
        # API endpoint
        response = self.client.get(self.url, {"year": year_data})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 5)  # canteen_old_armee filtered out

    def test_filter_by_year(self):
        # without year: 400
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        # year with campaign and report published
        response = self.client.get(self.url, {"year": year_data})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 5)
        self.assertEqual(body["teledeclarationsCount"], 3)
        self.assertFalse("campaignInfo" in body["notes"])
        # year without campaign (past)
        response = self.client.get(self.url, {"year": year_data - 100})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 0)
        self.assertEqual(body["teledeclarationsCount"], None)
        self.assertTrue("campaignInfo" in body["notes"])
        # year without campaign (future)
        response = self.client.get(self.url, {"year": year_data + 100})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 5)
        self.assertEqual(body["teledeclarationsCount"], None)
        self.assertTrue("campaignInfo" in body["notes"])
        # year with campaign but report not published yet
        response = self.client.get(self.url, {"year": "2025"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 5)
        self.assertEqual(body["teledeclarationsCount"], 0)
        self.assertTrue("campaignInfo" in body["notes"])

    def test_filter_by_region(self):
        response = self.client.get(self.url, {"year": year_data, "region": ["84"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 3)
        self.assertEqual(body["teledeclarationsCount"], 3)

        response = self.client.get(self.url, {"year": year_data, "region": ["84", "32"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 3 + 1)
        self.assertEqual(body["teledeclarationsCount"], 3 + 0)

    def test_filter_by_department(self):
        response = self.client.get(self.url, {"year": year_data, "department": ["01"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 1)
        self.assertEqual(body["teledeclarationsCount"], 1)

        response = self.client.get(self.url, {"year": year_data, "department": ["01", "38"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 1 + 1)
        self.assertEqual(body["teledeclarationsCount"], 1 + 1)

    def test_filter_by_epci(self):
        response = self.client.get(self.url, {"year": year_data, "epci": ["243400017"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2)
        self.assertEqual(body["teledeclarationsCount"], 2)

        response = self.client.get(self.url, {"year": year_data, "epci": ["243400017", "200040715"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2 + 1)
        self.assertEqual(body["teledeclarationsCount"], 2 + 1)

    def test_filter_by_pat(self):
        response = self.client.get(self.url, {"year": year_data, "pat": ["1"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2)
        self.assertEqual(body["teledeclarationsCount"], 2)

        response = self.client.get(self.url, {"year": year_data, "pat": ["1", "2"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2 + 1)
        self.assertEqual(body["teledeclarationsCount"], 2 + 1)

    def test_filter_by_city(self):
        response = self.client.get(self.url, {"year": year_data, "city": ["01034"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 1)
        self.assertEqual(body["teledeclarationsCount"], 1)

        response = self.client.get(self.url, {"year": year_data, "city": ["01034", "38185"]})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 1 + 1)
        self.assertEqual(body["teledeclarationsCount"], 1 + 1)

    def test_filter_by_sectors(self):
        response = self.client.get(
            self.url,
            {"year": year_data, "sector": [Sector.EDUCATION_PRIMAIRE, Sector.ENTERPRISE_ENTREPRISE]},
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2)
        self.assertEqual(body["teledeclarationsCount"], 2)
        sector_categories = body["sectorCategories"]
        self.assertEqual(sector_categories[SectorCategory.EDUCATION], 1)
        self.assertEqual(sector_categories[SectorCategory.ENTERPRISE], 2)
        self.assertEqual(sector_categories["inconnu"], 0)  # because we filtered on sectors beforehand...

    def test_filter_by_management_type(self):
        response = self.client.get(
            self.url,
            {
                "year": year_data,
                "management_type": [Canteen.ManagementType.DIRECT],
            },
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2)
        self.assertEqual(body["teledeclarationsCount"], 2)
        management_types = body["managementTypes"]
        self.assertEqual(management_types[Canteen.ManagementType.DIRECT], 2)
        self.assertEqual(management_types[Canteen.ManagementType.CONCEDED], 0)
        self.assertEqual(management_types["inconnu"], 0)

    def test_filter_by_production_type(self):
        response = self.client.get(
            self.url,
            {
                "year": year_data,
                "production_type": [Canteen.ProductionType.CENTRAL, Canteen.ProductionType.CENTRAL_SERVING],
            },
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2)
        self.assertEqual(body["teledeclarationsCount"], 2)
        production_types = body["productionTypes"]
        self.assertEqual(production_types[Canteen.ProductionType.CENTRAL], 1)
        self.assertEqual(production_types["centralServing"], 1)  # Canteen.ProductionType.CENTRAL_SERVING
        self.assertEqual(production_types[Canteen.ProductionType.ON_SITE], 0)
        self.assertEqual(production_types["siteCookedElsewhere"], 0)  # Canteen.ProductionType.ON_SITE_CENTRAL
        self.assertEqual(production_types["inconnu"], 0)

    def test_filter_by_economic_model(self):
        response = self.client.get(
            self.url,
            {
                "year": year_data,
                "economic_model": [Canteen.EconomicModel.PUBLIC],
            },
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 2)
        self.assertEqual(body["teledeclarationsCount"], 2)
        economic_models = body["economicModels"]
        self.assertEqual(economic_models[Canteen.EconomicModel.PUBLIC], 2)
        self.assertEqual(economic_models[Canteen.EconomicModel.PRIVATE], 0)
        self.assertEqual(economic_models["inconnu"], 0)

    def test_notes(self):
        response = self.client.get(self.url, {"year": year_data})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["canteenCount"], 5)
        self.assertEqual(body["teledeclarationsCount"], 3)
        self.assertEqual(len(body["notes"]["warnings"]), 1)
        self.assertFalse("campaignInfo" in body["notes"])

    def test_notes_canteen_count_description_during_campaign(self):
        with freeze_time(date_in_campaign(2023)):
            response = self.client.get(self.url, {"year": year_data})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            body = response.json()
            self.assertEqual(body["notes"]["canteenCountDescription"], "Au 11 juin 2024")  # end of campaign

    def test_notes_canteen_count_description_after_campaign(self):
        with freeze_time(date_after_campaign(2023)):
            response = self.client.get(self.url, {"year": year_data})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            body = response.json()
            self.assertEqual(body["notes"]["canteenCountDescription"], "Au 11 juin 2024")

    def test_notes_canteen_count_description_campaign_not_found(self):
        with freeze_time(date_in_campaign(2023)):
            response = self.client.get(self.url, {"year": 9999})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            body = response.json()
            self.assertEqual(body["notes"]["canteenCountDescription"], "Au 9 janvier 2024")

    def test_notes_alert(self):
        response_2023 = self.client.get(self.url, {"year": year_data})
        self.assertEqual(response_2023.status_code, status.HTTP_200_OK)
        body_2023 = response_2023.json()
        self.assertEqual(
            body_2023["notes"]["alert"]["title"],
            "Les chiffres indiqués sont légèrement inexacts en raison de l’évolution récente de la plateforme ma cantine.",
        )  # en 2023
        response_2024 = self.client.get(self.url, {"year": 2024})
        self.assertEqual(response_2024.status_code, status.HTTP_200_OK)
        body_2024 = response_2024.json()
        self.assertNotIn("alert", body_2024["notes"])

    def test_cache_mechanism(self):
        # first time: no cache
        self.assertEqual(Canteen.objects.count(), 6)
        with self.assertNumQueries(STATS_ENDPOINT_QUERY_COUNT + CACHE_GET_QUERY_COUNT + CACHE_SET_QUERY_COUNT):
            response = self.client.get(self.url, {"year": year_data})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
        # second time: cache hit
        with self.assertNumQueries(0 + CACHE_GET_QUERY_COUNT):
            response = self.client.get(self.url, {"year": year_data})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
        # another year: no cache
        with self.assertNumQueries(STATS_ENDPOINT_QUERY_COUNT + CACHE_GET_QUERY_COUNT + CACHE_SET_QUERY_COUNT):
            response = self.client.get(self.url, {"year": year_data - 1})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
        # another year again: cache hit
        with self.assertNumQueries(0 + CACHE_GET_QUERY_COUNT):
            response = self.client.get(self.url, {"year": year_data - 1})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
        # same year, but with extra filters: no cache
        with self.assertNumQueries(STATS_ENDPOINT_FILTERED_QUERY_COUNT):
            response = self.client.get(self.url, {"year": year_data, "region": "84"})
            self.assertEqual(response.status_code, status.HTTP_200_OK)
        # same year, but with extra filters: still no cache
        with self.assertNumQueries(STATS_ENDPOINT_FILTERED_QUERY_COUNT):
            response = self.client.get(self.url, {"year": year_data, "region": "84"})
            self.assertEqual(response.status_code, status.HTTP_200_OK)


class CanteenStats1Td1SiteApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        ETLCommonSetUpTestData(cls, with_diagnostics=True)
        call_command("teledeclaration_generate_1td1site", year=2025, apply=True)
        call_command("teledeclaration_generate_1td1site", year=2024, apply=True)
        call_command("teledeclaration_generate_1td1site", year=2023, apply=True)
        cls.url = reverse("canteen_statistics")

    def test_user_1td1site_diagnostics_for_2025(self):
        """
        - 1 groupe teledeclared (has 1 satellite)
        """
        self.assertEqual(Diagnostic.objects.teledeclared_for_year(2025).count(), 1)
        self.assertEqual(Diagnostic.all_objects.teledeclared_for_year(2025).count(), 1 + 1)

        payload = {"year": 2025}
        response = self.client.get(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["teledeclarationsCount"], 1)  # 1 satellite

    def test_use_1td1site_diagnostics_for_2024(self):
        """
        - 1 groupe teledeclared (has 1 satellite)
        - 2 sites teledeclared
        """
        self.assertEqual(Diagnostic.objects.teledeclared_for_year(2024).count(), 3)
        self.assertEqual(Diagnostic.all_objects.teledeclared_for_year(2024).count(), 3 + 1)

        payload = {"year": 2024}
        response = self.client.get(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["teledeclarationsCount"], 3)  # 1 satellite + 2 sites

    def test_not_use_1td1site_diagnostics_for_2023(self):
        """
        - 1 groupe teledeclared (has 1 satellite)
        - 1 site teledeclared (armée)
        """
        self.assertEqual(Diagnostic.objects.teledeclared_for_year(2023).count(), 2)
        self.assertEqual(Diagnostic.all_objects.teledeclared_for_year(2023).count(), 2 + 1)

        payload = {"year": 2023}
        response = self.client.get(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["teledeclarationsCount"], 1)  # 1 groupe
