from datetime import datetime, timedelta

def resolve_day_range(date: datetime | None = None) -> tuple[datetime, datetime]:
    if not date:
        date = datetime.now()

    start = datetime(year=date.year, month=date.month, day=date.day)

    end = start + timedelta(days=1)

    return (start, end)
