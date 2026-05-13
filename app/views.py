from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from app.serializers.table_serializer import serialize_table
from app.services.booking_service import parse_booking_payload, create_booking
from app.services.table_service import get_all_tables, get_busy_table_ids, is_table_busy
from app.utils import parse_dot_datetime
from db.models import *


def index(request):
    return render(request, "index.html", {"data": 123})


@csrf_exempt
def booking(request):
    """
    GET: return all tables
    GET + querry param: returns a list of available tables for a given date ± 2 hours. "date": "01.07.2023T20:00"

    POST: Create new booking
    """
    if request.method == "GET":
        date_str = request.GET.get("date")
        if not date_str:
            tables = get_all_tables()
            data = [serialize_table(t) for t in tables]
            return JsonResponse(data, safe=False)

        date_booking = parse_dot_datetime(date_str)
        if not date_booking:
            return JsonResponse({"error": "Invalid date format"}, status=400)

        busy_ids = get_busy_table_ids(date_booking)
        free_tables = Table.objects.exclude(id__in=busy_ids)
        data = [serialize_table(t) for t in free_tables]
        return JsonResponse(data, safe=False)
    if request.method == "POST":
        """Create new booking"""
        data, date_booking, error = parse_booking_payload(request)
        if error:
            return JsonResponse({"error": "Invalid data format"}, status=400)

        table = Table.objects.filter(id=data["table"]).first()
        if not table:
            return JsonResponse({"error": "Table not found"}, status=404)

        is_table_busy(table.id, date_booking)
        if is_table_busy(table.id, date_booking):
            return JsonResponse({"error": "Table is busy"}, status=409)

        booking = create_booking(
            table=table,
            date=date_booking,
            client_name=data["client_name"],
            client_phone=data["client_phone"],
        )
        return JsonResponse({
            "id": booking.id,
            "table": booking.table.id,
            "date": booking.date.isoformat(),
        }, status=201)
