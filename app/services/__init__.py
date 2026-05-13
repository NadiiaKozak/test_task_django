
from datetime import datetime

def parse_booking_datetime(date_str):
    try:
        return datetime.strptime(date_str, "%d.%m.%YT%H:%M")
    except (TypeError, ValueError):
        return None