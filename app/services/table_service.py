from datetime import timedelta

from db.models import Table, Booking


def get_all_tables():
    return Table.objects.only("id", "name")


def get_busy_table_ids(booking_dt):
    start_booking = booking_dt - timedelta(hours=2)
    end_booking = booking_dt + timedelta(hours=2)

    return Booking.objects.filter(
        date__range=(start_booking, end_booking)
    ).values_list("table_id", flat=True)


def is_table_busy(table_id, booking_dt):
    start_booking = booking_dt - timedelta(hours=2)
    end_booking = booking_dt + timedelta(hours=2)

    return Booking.objects.filter(
        table_id=table_id,
        date__range=(start_booking, end_booking)
    ).exists()
