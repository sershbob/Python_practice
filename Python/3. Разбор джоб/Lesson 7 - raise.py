import logging
from pathlib import Path

import pandas as pd

logging.basicConfig(level=logging.INFO)


csv_path = Path(__file__).parent / 'client_report.csv'

def load_report(csv_path):
    try:
        logging.info(f'Читаю файл {csv_path}')
        report = pd.read_csv(csv_path)
    except FileNotFoundError:
        logging.error(f'Файл не найден: {csv_path}')
        return None
    except pd.errors.EmptyDataError:
        logging.error(f'Файл пустой: {csv_path}')
        return None
    except pd.errors.ParserError:
        logging.exception(f'Некорректная структура CSV: {csv_path}')
        return None
    except PermissionError:
        logging.error(f'Доступ запрещен: {csv_path}')
        return None
    else:
        logging.info(f'CSV прочитан: {csv_path}')
        logging.info(f'Проверка CSV завершена: {csv_path}')
        print(f'Количество строк: {report.shape[0]}')
        print(report.columns)
        return report
    finally:
        logging.info('Проверка завершена')

def validate_report(report):
    required_columns = ['order_id', 'client_id', 'amount']
    missing_columns = [x for x in required_columns if x not in report]
    if missing_columns:
        raise ValueError(f'Отсутствуют колонки: {missing_columns}')
    elif report.empty:
        raise ValueError('Отчет не содержит данных')
    empty_amount = report['amount'].isna().sum()
    if empty_amount > 0:
        logging.warning(f'Количество пропущенных значений в amount: {empty_amount}')
    return True

def calculate_metrics(report):
    orders_count = report.shape[0]
    total_amount = report['amount'].sum(min_count=1)
    missing_amount_count = report['amount'].isna().sum()
    avg_amount = report['amount'].mean()
    known_amount_count = report['amount'].notna().sum()
    if orders_count == 0:
        amount_coverage_pct = None
    else:
        amount_coverage_pct = known_amount_count/orders_count * 100
    result = {
              'orders_count':orders_count,
              'total_amount':total_amount,
              'missing_amount_count': missing_amount_count,
              'avg_amount':avg_amount,
              'known_amount_count':known_amount_count,
              'amount_coverage_pct':amount_coverage_pct
              }
    return result

def check_data_quality(metrics):
    coverage = metrics['amount_coverage_pct']
    if coverage is None:
        logging.warning('Отчет не содержит строк')
    elif coverage < 90:
        logging.warning(f'Низкая заполненность данных, текущая заполненность: {coverage}%')
    else:
        logging.info(f'Качество данных удовлетворительное, текущая заполненность: {coverage}%')


missing_path = Path(__file__).parent / 'missing.csv'

missing_report = load_report(csv_path=missing_path)

print(missing_report)

report = load_report(csv_path)

if report is None:
    logging.error('Загрузка не удалась')
try:
    validate_report(report)
except ValueError as error:
    logging.error(f'{error}')
else:        
    metrics = calculate_metrics(report)
    logging.info(metrics)
    check_data_quality(metrics)
