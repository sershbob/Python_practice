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
    except pd.errors.EmptyDataError:
        logging.error(f'Файл пустой: {csv_path}')
    except pd.errors.ParserError:
        logging.exception(f'Некорректная структура CSV: {csv_path}')
    except PermissionError:
        logging.error(f'Доступ запрещен: {csv_path}')
    else:
        logging.info(f'CSV прочитан: {csv_path}')
        logging.info(f'Проверка CSV завершена: {csv_path}')
        print(f'Количество строк: {report.shape[0]}')
        print(report.columns)
        return report
    finally:
        logging.info('Проверка завершена')
    return None
    
report = load_report(csv_path=csv_path)


if report is not None:
    print(report.shape[0])
else:
    print('Отчет загрузить не удалось')

missing_path = Path(__file__).parent / 'missing.csv'

missing_report = load_report(csv_path=missing_path)

print(missing_report)