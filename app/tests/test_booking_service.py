from django.test import TestCase
from datetime import datetime

from db.models import Table, Booking

from app.services.booking_service import create_booking


class BookingServiceTests(TestCase):

    def setUp(self):
        self.table = Table.objects.create(name="T1")
        self.date = datetime(2023, 7, 1, 20, 0)

    def test_create_booking_success(self):
        booking = create_booking(
            table=self.table,
            date=self.date,
            client_name="A",
            client_phone="1"
        )

        self.assertIsNotNone(booking)
        self.assertEqual(Booking.objects.count(), 1)

    def test_create_booking_table_busy(self):
        Booking.objects.create(
            table=self.table,
            date=self.date,
            client_name="A",
            client_phone="1"
        )

        booking = create_booking(
            table=self.table,
            date=self.date,
            client_name="B",
            client_phone="2"
        )

        self.assertIsNone(booking)
        self.assertEqual(Booking.objects.count(), 1)
