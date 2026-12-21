import pandas as pd

from pathlib import Path

order = [
    {'order_id': 1, 'amount': 2000, 'status':'confirmed'},
    {'order_id': 2, 'amount': 1000, 'status':''},
    {'order_id':3, 'amount': None, 'status':'cancelled'}
]

client = [
    {'client_id': 'c1', 'order_id': 2, 'status': 'waiting'},
    {'client_id': 'c2', 'order_id': 1, 'status': None},
    {'client_id':'c3', 'order_id':4, 'status': 'marked'}
]

orders = pd.DataFrame(data=order)
clients = pd.DataFrame(data=client)

orders_with_clients = pd.merge(left=orders, right=clients, how='outer', on='order_id', suffixes=('_order', '_client'))

reports_dir = Path(__file__).parent / 'reports'
reports_dir.mkdir(exist_ok=True)
output_path = reports_dir / 'client_report.csv'

orders_with_clients.to_csv(output_path, index=False)

loaded_report = pd.read_csv(output_path,dtype={'client_id':'string'}, usecols=['order_id', 'client_id'])

# print(loaded_report.dtypes)

print(loaded_report)

