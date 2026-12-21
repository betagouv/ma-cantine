from datetime import datetime, timedelta

import factory

from data.models import WasteMeasurement

from .canteen import CanteenFactory

# waste measurements in 2027 are temporarily blocked (see validators/wastemeasurement.py)
REFERENCE_DATETIME = min(datetime.now(), datetime(2026, 12, 31))


class WasteMeasurementFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = WasteMeasurement

    canteen = factory.SubFactory(CanteenFactory)
    period_start_date = factory.Faker("date", end_datetime=REFERENCE_DATETIME - timedelta(days=31))
    period_end_date = factory.Faker(
        "date_between_dates",
        date_start=REFERENCE_DATETIME - timedelta(days=30),
        date_end=REFERENCE_DATETIME - timedelta(days=1),
    )
    meal_count = factory.Faker("random_int", min=0, max=2000)
