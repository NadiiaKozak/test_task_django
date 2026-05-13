from datetime import datetime


def parse_dot_datetime(value: str) -> datetime:
    return datetime.strptime(value, "%d.%m.%YT%H:%M")
