from datetime import datetime


def parse_dot_datetime(value: str) -> datetime:
    try:
        return datetime.strptime(value, "%d.%m.%YT%H:%M")
    except ValueError:
        return None

