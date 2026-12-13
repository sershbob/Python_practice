from datetime import date, timedelta, datetime
from zoneinfo import ZoneInfo 


def period_bounds(date_from='', date_to='', today=None):
    MSK = ZoneInfo('Europe/Moscow')

    now_msk = datetime.now(MSK)

    now_ts = int(now_msk.timestamp())

    today_msk = now_msk.date()

    if today == None:
        today = today_msk
    start = date.fromisoformat(date_from) if date_from else today - timedelta(days=1)
    end = date.fromisoformat(date_to) if date_to else today

    if start > end:
        raise ValueError('Верхняя граница даты не может быть раньше нижней')
    if end > today:
        raise ValueError('Верхняя граница не может быть позже сегодняшней даты')

    end_str = end + timedelta(days = 1)

    return (start, end_str)

try:
    print(period_bounds(date_from='2026-02-30', today=date(2026, 3, 1)))
except ValueError:
    print('Некорректная дата')
