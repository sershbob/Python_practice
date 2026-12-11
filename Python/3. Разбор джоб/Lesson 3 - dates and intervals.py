from datetime import date
from datetime import datetime
from datetime import timedelta

def period_bounds(date_from, date_to):
    date_from_str = date.fromisoformat(date_from)
    date_to_str = date.fromisoformat(date_to)

    if date_from_str > date_to_str:
        raise ValueError('Верхняя граница даты не может быть раньше верхней')

    date_to_result = date_to_str + timedelta(days = 1)

    return (date_from_str, date_to_result)


print(period_bounds('2026-10-10', '2026-10-09'))