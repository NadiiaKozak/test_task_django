import json
from datetime import datetime

from django.test import TestCase, Client
from django.urls import reverse

from db.models import Table, Booking


class BookingViewTests(TestCase):

    def setUp(self):
        self.client = Client()
        self.url = reverse("booking")

        self.table1 = Table.objects.create(name="T1")
        self.table2 = Table.objects.create(name="T2")
        self.date = datetime(2023, 7, 1, 20, 0)

    def test_get_all_tables(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(len(response.json()) >= 2)

    def test_get_free_tables_by_date(self):
        Booking.objects.create(
            table=self.table1,
            date=self.date,
            client_name="A",
            client_phone="123"
        )

        response = self.client.get(self.url, {
            "date": "01.07.2023T20:00"
        })

        data = response.json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["id"], self.table2.id)

    def test_create_booking_success(self):
        payload = {
            "client_name": "John",
            "client_phone": "555",
            "table": self.table1.id,
            "date": "01.07.2023T20:00"
        }

        response = self.client.post(
            self.url,
            data=json.dumps(payload),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Booking.objects.count(), 1)

    def test_invalid_json(self):
        response = self.client.post(
            self.url,
            data="not json",
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)

    def test_table_not_found(self):
        payload = {
            "client_name": "John",
            "client_phone": "555",
            "table": 9999,
            "date": "01.07.2023T20:00"
        }

        response = self.client.post(
            self.url,
            data=json.dumps(payload),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 404)

    def test_table_busy(self):
        Booking.objects.create(
            table=self.table1,
            date=self.date,
            client_name="A",
            client_phone="123"
        )

        payload = {
            "client_name": "B",
            "client_phone": "999",
            "table": self.table1.id,
            "date": "01.07.2023T20:00"
        }

        response = self.client.post(
            self.url,
            data=json.dumps(payload),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 409)
