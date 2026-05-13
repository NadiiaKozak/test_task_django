import json

from django.http import JsonResponse

from app.utils import parse_dot_datetime
from django.db import transaction, IntegrityError

from db.models import Booking


def parse_booking_payload(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return None, None, JsonResponse({"error": "Invalid JSON"}, status=400)

    required = ["client_name", "client_phone", "date", "table"]
    for f in required:
        if f not in data:
            return None, None, JsonResponse({"error": f"{f} is required"}, status=400)

    booking_dt = parse_dot_datetime(data["date"])
    if not booking_dt:
        return None, None, JsonResponse({"error": "Invalid date format"}, status=400)

    return data, booking_dt, None


def create_booking(*, table, date, client_name, client_phone):
    try:
        with transaction.atomic():
            exists = Booking.objects.filter(
                table=table,
                date=date,
            ).exists()
            if exists:
                return None
            return Booking.objects.create(
                table=table,
                date=date,
                client_name=client_name,
                client_phone=client_phone,
            )
    except IntegrityError:
        return None
