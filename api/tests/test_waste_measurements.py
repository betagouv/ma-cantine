import datetime
from decimal import Decimal

from django.urls import reverse
from freezegun import freeze_time
from rest_framework import status
from rest_framework.test import APITestCase

from api.tests.utils import authenticate, get_oauth2_token
from data.factories import CanteenFactory, UserFactory, WasteMeasurementFactory
from data.models import WasteMeasurement
from data.models.creation_source import CreationSource


class WasteMeasurementsListApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.canteen = CanteenFactory(yearly_meal_count=1000)
        cls.url = reverse("canteen_waste_measurements_list", kwargs={"canteen_pk": cls.canteen.id})

    def test_cannot_get_waste_measurements_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_waste_measurements_if_canteen_does_not_exist(self):
        url = reverse("canteen_waste_measurements_list", kwargs={"canteen_pk": 9999})
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_get_waste_measurements_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_can_get_waste_measurements(self):
        self.canteen.managers.add(authenticate.user)
        measurement_july = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 7, 1),
            period_end_date=datetime.date(2024, 7, 5),
        )
        measurement_august = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 8, 1),
            period_end_date=datetime.date(2024, 8, 5),
        )
        WasteMeasurementFactory()  # will not be returned

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body), 2)
        self.assertEqual(body[0]["id"], measurement_august.id)  # ordered by period_start_date desc
        self.assertEqual(body[1]["id"], measurement_july.id)

    def test_can_get_waste_measurements_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)
        measurement_july = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 7, 1),
            period_end_date=datetime.date(2024, 7, 5),
        )
        measurement_august = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 8, 1),
            period_end_date=datetime.date(2024, 8, 5),
        )
        WasteMeasurementFactory()  # will not be returned

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body), 2)
        self.assertEqual(body[0]["id"], measurement_august.id)  # ordered by period_start_date desc
        self.assertEqual(body[1]["id"], measurement_july.id)

    @authenticate
    def test_get_period_day_count(self):
        self.canteen.managers.add(authenticate.user)
        WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 8, 1),
            period_end_date=datetime.date(2024, 8, 5),
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body[0]["daysInPeriod"], 5)

    @authenticate
    def test_get_estimated_total_waste_for_year(self):
        """
        Canteen waste measurements should contain a computed field of total waste for the year in kg
        This is done by taking dividing the total mass by period meal count and multiplying by canteen's
        yearly meal count
        """
        self.canteen.managers.add(authenticate.user)
        WasteMeasurementFactory(canteen=self.canteen, meal_count=10, total_mass=50)

        response = self.client.get(self.url)

        body = response.json()
        self.assertEqual(body[0]["totalYearlyWasteEstimation"], 5000)

    @authenticate
    def test_get_waste_measurements_for_period(self):
        """
        Canteen managers can fetch all the waste measurements for a canteen in a particular time period
        """
        self.canteen.managers.add(authenticate.user)
        measurement_july = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 7, 1),
            period_end_date=datetime.date(2024, 7, 5),
        )
        measurement_august = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 8, 1),
            period_end_date=datetime.date(2024, 8, 5),
        )
        # the following should be filtered out
        WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 9, 1),
            period_end_date=datetime.date(2024, 9, 5),
        )

        query = "?period_start_date_after=2024-07-01&period_end_date_before=2024-09-01"
        response = self.client.get(self.url + query)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(len(body), 2)
        self.assertEqual(body[0]["id"], measurement_august.id)
        self.assertEqual(body[1]["id"], measurement_july.id)


class WasteMeasurementsCreateApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.url = reverse("canteen_waste_measurements_list", kwargs={"canteen_pk": cls.canteen.id})
        cls.WM_PAYLOAD = {"period_start_date": "2024-08-01", "period_end_date": "2024-08-10"}

    def test_cannot_create_waste_measurement_if_unauthenticated(self):
        response = self.client.post(self.url, {})

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_create_waste_measurement_if_canteen_does_not_exist(self):
        payload = {**self.WM_PAYLOAD, "meal_count": 500}

        url = reverse("canteen_waste_measurements_list", kwargs={"canteen_pk": 9999})
        response = self.client.post(url, payload)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_create_waste_measurement_if_not_canteen_manager(self):
        payload = {**self.WM_PAYLOAD, "meal_count": 500}
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_can_create_waste_measurement(self):
        self.canteen.managers.add(authenticate.user)

        payload = {
            **self.WM_PAYLOAD,
            "meal_count": 500,
            "total_mass": 100,
            "is_sorted_by_source": True,
            "preparation_total_mass": 20,
            "preparation_is_sorted": True,
            "preparation_edible_mass": 15,
            "preparation_inedible_mass": 5,
            "unserved_total_mass": 50,
            "unserved_is_sorted": False,
            "unserved_edible_mass": "",
            "unserved_inedible_mass": "",
            "leftovers_total_mass": 30.3,
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        waste_measurement = WasteMeasurement.objects.first()
        self.assertEqual(waste_measurement.period_start_date, datetime.date(2024, 8, 1))
        self.assertEqual(waste_measurement.period_end_date, datetime.date(2024, 8, 10))
        self.assertEqual(waste_measurement.meal_count, 500)
        self.assertEqual(waste_measurement.total_mass, 100)
        self.assertEqual(waste_measurement.is_sorted_by_source, True)
        self.assertEqual(waste_measurement.preparation_total_mass, 20)
        self.assertEqual(waste_measurement.preparation_is_sorted, True)
        self.assertEqual(waste_measurement.preparation_edible_mass, 15)
        self.assertEqual(waste_measurement.preparation_inedible_mass, 5)
        self.assertEqual(waste_measurement.unserved_total_mass, 50)
        self.assertEqual(waste_measurement.unserved_is_sorted, False)
        self.assertEqual(waste_measurement.unserved_edible_mass, None)
        self.assertEqual(waste_measurement.unserved_inedible_mass, None)
        self.assertEqual(waste_measurement.leftovers_total_mass, Decimal("30.3"))
        self.assertEqual(waste_measurement.leftovers_is_sorted, None)
        self.assertEqual(waste_measurement.leftovers_edible_mass, None)
        self.assertEqual(waste_measurement.leftovers_inedible_mass, None)

    def test_can_create_waste_measurement_via_oauth2(self):
        user, token = get_oauth2_token("canteen:write")
        self.canteen.managers.add(user)

        payload = {
            **self.WM_PAYLOAD,
            "meal_count": 500,
            "total_mass": 100,
            "is_sorted_by_source": True,
            "preparation_total_mass": 20,
            "preparation_is_sorted": True,
            "preparation_edible_mass": 15,
            "preparation_inedible_mass": 5,
            "unserved_total_mass": 50,
            "unserved_is_sorted": False,
            "unserved_edible_mass": "",
            "unserved_inedible_mass": "",
            "leftovers_total_mass": 30.3,
        }

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        waste_measurement = WasteMeasurement.objects.first()
        self.assertEqual(waste_measurement.creation_user, user)
        self.assertEqual(waste_measurement.creation_source, CreationSource.API)
        self.assertEqual(waste_measurement.creation_source_api_oauth2_application, token.application)
        waste_measurement_history = waste_measurement.history.first()
        self.assertEqual(waste_measurement_history.history_source, CreationSource.API)
        self.assertEqual(waste_measurement_history.history_source_api_oauth2_application, token.application)

    def test_cannot_create_waste_measurement_via_oauth2_without_canteen_write_scope(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)
        waste_measurement_count = WasteMeasurement.objects.count()

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.post(self.url, {**self.WM_PAYLOAD, "meal_count": 500, "total_mass": 100})

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(WasteMeasurement.objects.count(), waste_measurement_count)

    @authenticate
    def test_create_waste_measurement_creation_user_and_source(self):
        self.canteen.managers.add(authenticate.user)

        # from the APP
        payload = {**self.WM_PAYLOAD, "creation_source": "APP"}
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        self.assertNotIn("creationUser", body)
        self.assertNotIn("creationSource", body)
        self.assertNotIn("creationSourceApiOauth2Application", body)
        waste_measurement = WasteMeasurement.objects.first()
        self.assertEqual(waste_measurement.creation_user, authenticate.user)
        self.assertEqual(waste_measurement.creation_source, CreationSource.APP)
        self.assertEqual(waste_measurement.creation_source_api_oauth2_application, None)
        waste_measurement_history = waste_measurement.history.first()
        self.assertEqual(waste_measurement_history.history_source, CreationSource.APP)
        self.assertEqual(waste_measurement_history.history_source_api_oauth2_application, None)

        # cleanup
        WasteMeasurement.objects.all().delete()

        # defaults to API
        response = self.client.post(self.url, self.WM_PAYLOAD)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        body = response.json()
        self.assertNotIn("creationUser", body)
        self.assertNotIn("creationSource", body)
        self.assertNotIn("creationSourceApiOauth2Application", body)
        waste_measurement = WasteMeasurement.objects.first()
        self.assertEqual(waste_measurement.creation_user, authenticate.user)
        self.assertEqual(waste_measurement.creation_source, CreationSource.API)
        self.assertEqual(waste_measurement.creation_source_api_oauth2_application, None)
        waste_measurement_history = waste_measurement.history.first()
        self.assertEqual(waste_measurement_history.history_source, CreationSource.APP)
        self.assertEqual(waste_measurement_history.history_source_api_oauth2_application, None)

        # cleanup
        WasteMeasurement.objects.all().delete()

        # returns a 404 if the creation_source is not valid
        payload = {**self.WM_PAYLOAD, "creation_source": "UNKNOWN"}
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @authenticate
    def test_create_waste_measurement_single_day(self):
        """
        Same start & end dates (Period of 1 day)
        """
        self.canteen.managers.add(authenticate.user)

        payload = {
            "period_start_date": "2024-08-01",
            "period_end_date": "2024-08-01",
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    @authenticate
    def test_cannot_create_measurement_without_dates(self):
        """
        Period start date and period end date must be given
        """
        self.canteen.managers.add(authenticate.user)

        payload = {}
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        body = response.json()
        self.assertEqual(body["periodStartDate"][0], "Champ requis.")
        self.assertEqual(body["periodEndDate"][0], "Champ requis.")

    @authenticate
    @freeze_time("2024-08-10")
    def test_cannot_create_future_measurement(self):
        """
        The period end date cannot be in the future
        """
        self.canteen.managers.add(authenticate.user)

        payload = {
            "period_start_date": "2024-08-01",
            "period_end_date": "2024-08-20",
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.json()["periodEndDate"][0], "La date de fin ne peut pas être dans le futur")

    @authenticate
    @freeze_time("2027-02-15")
    def test_cannot_create_measurement_in_2027(self):
        """
        Temporarily, measurements cannot be created in 2027 (period end date in 2027 or later)
        """
        self.canteen.managers.add(authenticate.user)

        for period_start_date, period_end_date in [("2027-02-01", "2027-02-10"), ("2026-12-20", "2027-01-10")]:
            with self.subTest(period_start_date=period_start_date, period_end_date=period_end_date):
                payload = {"period_start_date": period_start_date, "period_end_date": period_end_date}
                response = self.client.post(self.url, payload)

                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(
                    response.json()["periodEndDate"][0],
                    "Les évaluations du gaspillage alimentaire 2027 sont temporairement indisponibles, le temps d'effectuer quelques changements.",
                )

        # 2026 measurements can still be created
        payload = {"period_start_date": "2026-12-01", "period_end_date": "2026-12-31"}
        response = self.client.post(self.url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    @authenticate
    def test_start_date_must_be_before_end_date(self):
        """
        The period start date must be before end date
        """
        self.canteen.managers.add(authenticate.user)

        payload = {
            "period_start_date": "2024-08-10",
            "period_end_date": "2024-08-01",
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["periodStartDate"][0], "La date de début ne peut pas être après la date de fin"
        )

    @authenticate
    def test_periods_cannot_overlap(self):
        """
        A new measurement cannot have a period that overlaps with an existing measurement
        """
        self.canteen.managers.add(authenticate.user)
        WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 7, 1),
            period_end_date=datetime.date(2024, 7, 5),
        )

        # check a start date that falls in existing period
        payload = {
            "period_start_date": "2024-07-03",
            "period_end_date": "2024-08-01",
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["_All__"][0],
            "Il existe déjà une autre évaluation dans la période 2024-07-03 à 2024-08-01. Veuillez modifier l'évaluation existante ou corriger les dates de la période.",
        )

        # check an end date that falls in existing period
        payload = {
            "period_start_date": "2024-06-10",
            "period_end_date": "2024-07-03",
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["_All__"][0],
            "Il existe déjà une autre évaluation dans la période 2024-06-10 à 2024-07-03. Veuillez modifier l'évaluation existante ou corriger les dates de la période.",
        )

        # check a start and end date that encapsulate the periods of existing measurements
        WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 7, 10),
            period_end_date=datetime.date(2024, 7, 15),
        )
        payload = {
            "period_start_date": "2024-06-30",
            "period_end_date": "2024-07-16",
        }
        response = self.client.post(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["_All__"][0],
            "Il existe déjà 2 autres évaluations dans la période 2024-06-30 à 2024-07-16. Veuillez modifier les évaluations existantes ou corriger les dates de la période.",
        )

    @authenticate
    def test_ignore_other_canteens_when_validating(self):
        """
        It shouldn't matter when other canteens have created their waste measurements
        """
        WasteMeasurementFactory(period_start_date=datetime.date(2024, 7, 1), period_end_date=datetime.date(2024, 7, 5))
        self.canteen.managers.add(authenticate.user)

        response = self.client.post(
            self.url,
            {
                "period_start_date": "2024-07-01",
                "period_end_date": "2024-07-05",
            },
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


class WasteMeasurementsDetailApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.measurement = WasteMeasurementFactory(
            canteen=cls.canteen,
            period_start_date=datetime.date(2023, 1, 1),
            period_end_date=datetime.date(2023, 1, 5),
            creation_user=cls.user,
            creation_source=CreationSource.APP,
        )
        cls.url = reverse(
            "canteen_waste_measurement_detail", kwargs={"canteen_pk": cls.canteen.id, "pk": cls.measurement.id}
        )

    @authenticate
    def test_cannot_get_waste_measurement_if_unauthenticated(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_waste_measurement_if_canteen_does_not_exist(self):
        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": 9999, "pk": self.measurement.id})
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_get_waste_measurement_if_not_canteen_manager(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_get_waste_measurement_if_not_corresponding_canteen(self):
        canteen2 = CanteenFactory()
        measurement2 = WasteMeasurementFactory(
            canteen=canteen2, period_start_date=datetime.date(2023, 1, 1), period_end_date=datetime.date(2023, 1, 5)
        )
        self.canteen.managers.add(authenticate.user)

        url = reverse(
            "canteen_waste_measurement_detail",
            kwargs={"canteen_pk": self.canteen.id, "pk": measurement2.id},
        )
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

        # even if user manages the canteen of the measurement
        canteen2.managers.add(authenticate.user)

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_get_waste_measurement(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertIn("periodStartDate", body)
        self.assertIn("periodEndDate", body)
        self.assertNotIn("creationUser", body)
        self.assertNotIn("creationSource", body)

    def test_get_waste_measurement_via_oauth2(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertIn("periodStartDate", body)
        self.assertIn("periodEndDate", body)


class WasteMeasurementsUpdateApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.measurement = WasteMeasurementFactory(
            canteen=cls.canteen,
            meal_count=100,
            period_start_date=datetime.date(2023, 1, 1),
            period_end_date=datetime.date(2023, 1, 5),
            creation_user=cls.user,
            creation_source=CreationSource.APP,
        )
        cls.url = reverse(
            "canteen_waste_measurement_detail", kwargs={"canteen_pk": cls.canteen.id, "pk": cls.measurement.id}
        )

    @authenticate
    def test_cannot_update_waste_measurement_if_unauthenticated(self):
        payload = {"mealCount": 200}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_update_waste_measurement_if_canteen_does_not_exist(self):
        payload = {"mealCount": 200}

        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": 9999, "pk": self.measurement.id})
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_update_waste_measurement_if_measurement_does_not_exist(self):
        self.canteen.managers.add(authenticate.user)
        payload = {"mealCount": 200}

        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": 9999})
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_cannot_update_waste_measurement_if_not_canteen_manager(self):
        payload = {"mealCount": 200}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    @authenticate
    def test_cannot_update_waste_measurement_if_not_corresponding_canteen(self):
        canteen_other = CanteenFactory()
        measurement_other = WasteMeasurementFactory(
            canteen=canteen_other,
            period_start_date=datetime.date(2023, 1, 1),
            period_end_date=datetime.date(2023, 1, 5),
        )
        self.canteen.managers.add(authenticate.user)

        payload = {"mealCount": 200}
        response = self.client.patch(
            reverse(
                "canteen_waste_measurement_detail",
                kwargs={"canteen_pk": self.canteen.id, "pk": measurement_other.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

        # even if user manages canteen_other
        canteen_other.managers.add(authenticate.user)

        response = self.client.patch(
            reverse(
                "canteen_waste_measurement_detail",
                kwargs={"canteen_pk": self.canteen.id, "pk": measurement_other.id},
            ),
            payload,
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    @authenticate
    def test_can_update_waste_measurement(self):
        self.canteen.managers.add(authenticate.user)

        payload = {"mealCount": 200}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["mealCount"], 200)

    def test_can_update_waste_measurement_via_oauth2(self):
        user, token = get_oauth2_token("canteen:write")
        self.canteen.managers.add(user)
        payload = {"mealCount": 200}

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertEqual(body["mealCount"], 200)

    def test_cannot_update_waste_measurement_via_oauth2_without_canteen_write_scope(self):
        user, token = get_oauth2_token("canteen:read")
        self.canteen.managers.add(user)
        meal_count = self.measurement.meal_count
        payload = {"mealCount": meal_count + 1}

        self.client.credentials(Authorization=f"Bearer {token.token}")
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.measurement.refresh_from_db()
        self.assertEqual(self.measurement.meal_count, meal_count)

    @authenticate
    def test_update_waste_measurement_does_not_update_creation_user_and_source(self):
        self.canteen.managers.add(authenticate.user)
        self.assertEqual(self.measurement.creation_user, self.user)
        self.assertEqual(self.measurement.creation_source, CreationSource.APP)
        self.assertEqual(self.measurement.creation_source_api_oauth2_application, None)
        waste_measurement_history = self.measurement.history.first()
        self.assertEqual(waste_measurement_history.history_source, None)
        self.assertEqual(waste_measurement_history.history_source_api_oauth2_application, None)

        payload = {"mealCount": 200, "creationSource": CreationSource.API}
        response = self.client.patch(self.url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        body = response.json()
        self.assertNotIn("creationUser", body)
        self.assertNotIn("creationSource", body)
        self.assertNotIn("creationSourceApiOauth2Application", body)
        self.measurement.refresh_from_db()
        self.assertEqual(self.measurement.creation_user, self.user)  # unchanged
        self.assertEqual(self.measurement.creation_source, CreationSource.APP)  # unchanged
        self.assertEqual(self.measurement.creation_source_api_oauth2_application, None)  # unchanged
        waste_measurement_history = self.measurement.history.first()
        self.assertEqual(waste_measurement_history.history_source, CreationSource.APP)  # filled
        self.assertEqual(waste_measurement_history.history_source_api_oauth2_application, None)  # filled

    @authenticate
    @freeze_time("2024-08-10")
    def test_cannot_update_date_to_future(self):
        """
        The period end date cannot be updated to be in the future
        """
        self.canteen.managers.add(authenticate.user)
        measurement = WasteMeasurementFactory(
            canteen=self.canteen, period_start_date="2024-08-01", period_end_date="2024-08-05"
        )

        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})
        payload = {"period_end_date": "2024-08-20"}
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.json()["periodEndDate"][0], "La date de fin ne peut pas être dans le futur")

    @authenticate
    @freeze_time("2027-02-15")
    def test_cannot_update_date_to_2027(self):
        """
        Temporarily, measurements cannot be moved to 2027, but 2026 measurements can still be updated
        """
        self.canteen.managers.add(authenticate.user)
        measurement = WasteMeasurementFactory(
            canteen=self.canteen, period_start_date="2026-12-01", period_end_date="2026-12-15"
        )
        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})

        response = self.client.patch(url, {"period_end_date": "2027-01-10"})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["periodEndDate"][0],
            "Les évaluations du gaspillage alimentaire 2027 sont temporairement indisponibles, le temps d'effectuer quelques changements.",
        )

        response = self.client.patch(url, {"period_end_date": "2026-12-31", "total_mass": 100})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        measurement.refresh_from_db()
        self.assertEqual(measurement.period_end_date, datetime.date(2026, 12, 31))
        self.assertEqual(measurement.total_mass, 100)

    @authenticate
    def test_start_date_must_be_before_end_date_in_update(self):
        """
        The period start date must be before end date in update
        """
        self.canteen.managers.add(authenticate.user)
        measurement = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 8, 1),
            period_end_date=datetime.date(2024, 8, 5),
        )

        # change start_date to after end_date
        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})
        payload = {"period_start_date": "2024-08-10"}
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["periodStartDate"][0], "La date de début ne peut pas être après la date de fin"
        )

        # change end_date to before start_date
        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})
        payload = {"period_end_date": "2024-07-31"}
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["periodStartDate"][0], "La date de début ne peut pas être après la date de fin"
        )

    @authenticate
    def test_periods_cannot_overlap_in_update(self):
        """
        A measurement update cannot have a period that overlaps with an existing measurement
        """
        self.canteen.managers.add(authenticate.user)
        WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 7, 1),
            period_end_date=datetime.date(2024, 7, 5),
        )

        # check a start date that falls in existing period
        measurement = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 8, 1),
            period_end_date=datetime.date(2024, 8, 5),
        )

        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})
        payload = {"period_start_date": "2024-07-03"}
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["_All__"][0],
            "Il existe déjà une autre évaluation dans la période 2024-07-03 à 2024-08-05. Veuillez modifier l'évaluation existante ou corriger les dates de la période.",
        )

        # check an end date that falls in existing period
        measurement = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 6, 1),
            period_end_date=datetime.date(2024, 6, 5),
        )

        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})
        payload = {"period_end_date": "2024-07-03"}
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["_All__"][0],
            "Il existe déjà une autre évaluation dans la période 2024-06-01 à 2024-07-03. Veuillez modifier l'évaluation existante ou corriger les dates de la période.",
        )

        # check a start and end date that encapsulate the periods of existing measurements
        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})
        payload = {
            "period_start_date": "2024-01-30",
            "period_end_date": "2024-08-10",
        }
        response = self.client.patch(url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.json()["_All__"][0],
            "Il existe déjà 2 autres évaluations dans la période 2024-01-30 à 2024-08-10. Veuillez modifier les évaluations existantes ou corriger les dates de la période.",
        )

    @authenticate
    def test_cannot_delete_dates(self):
        """
        The period dates cannot be removed
        """
        self.canteen.managers.add(authenticate.user)
        measurement = WasteMeasurementFactory(
            canteen=self.canteen,
            period_start_date=datetime.date(2024, 7, 1),
            period_end_date=datetime.date(2024, 7, 5),
        )

        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": self.canteen.id, "pk": measurement.id})
        payload = {
            "period_start_date": None,
            "period_end_date": "",
        }
        response = self.client.patch(url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.json()["periodStartDate"][0], "Ce champ ne peut être nul.")
        self.assertEqual(
            response.json()["periodEndDate"][0],
            "La date n'a pas le bon format. Utilisez un des formats suivants\xa0: YYYY-MM-DD.",
        )

    @authenticate
    def test_can_update_period(self):
        """
        Given valid dates, it it possible to update the dates of a measurement even when the new dates "overlap" the existing ones
        """
        canteen = CanteenFactory(managers=[authenticate.user])
        measurement = WasteMeasurementFactory(
            canteen=canteen, period_start_date=datetime.date(2024, 5, 1), period_end_date=datetime.date(2024, 5, 10)
        )

        url = reverse("canteen_waste_measurement_detail", kwargs={"canteen_pk": canteen.id, "pk": measurement.id})
        payload = {"period_start_date": "2024-04-01", "period_end_date": "2024-07-01"}
        response = self.client.patch(url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        measurement.refresh_from_db()
        self.assertEqual(measurement.period_start_date, datetime.date(2024, 4, 1))
        self.assertEqual(measurement.period_end_date, datetime.date(2024, 7, 1))


class WasteMeasurementsDeleteApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory()
        cls.canteen = CanteenFactory(managers=[cls.user])
        cls.measurement = WasteMeasurementFactory(
            canteen=cls.canteen,
            meal_count=100,
            period_start_date=datetime.date(2023, 1, 1),
            period_end_date=datetime.date(2023, 1, 5),
            creation_user=cls.user,
            creation_source=CreationSource.APP,
        )
        cls.url = reverse(
            "canteen_waste_measurement_detail", kwargs={"pk": cls.measurement.id, "canteen_pk": cls.canteen.id}
        )

    @authenticate
    def test_cannot_delete_waste_measurement(self):
        self.canteen.managers.add(authenticate.user)

        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
