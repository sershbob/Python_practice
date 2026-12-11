from datetime import date
from datetime import datetime
from datetime import timedelta

def period_bounds(date_from='', date_to='', today=None):
    if today == None:
        today = date.today()
    start = date.fromisoformat(date_from) if date_from else today - timedelta(days=1)
    end = date.fromisoformat(date_to) if date_to else today

    if start > end:
        raise ValueError('Верхняя граница даты не может быть раньше нижней')
    if end > today:
        raise ValueError('Верхняя граница не может быть позже сегодняшней даты')

    end_str = end + timedelta(days = 1)

    return (start, end_str)


print(period_bounds(today=date(2026, 10,12)))