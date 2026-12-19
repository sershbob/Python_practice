import pandas as pd

data = [
        {'event_id': 'e1', 'order_id': 'ord-1', 'client_id':101, 'amount':1200}, 
        {'event_id': 'e2', 'order_id': None, 'client_id':102, 'amount':800},
        {'event_id': 'e3', 'order_id': 'ord-3', 'client_id':None, 'amount':2500},
        {'event_id': 'e5', 'order_id': 'ord-4', 'client_id':104, 'amount': 400},
        {'event_id': 'e6', 'order_id': 'ord-5', 'client_id':101, 'amount': 400},
        {'event_id': 'e7', 'order_id': 'ord-6', 'client_id':104, 'amount': 900},
        ]

frame = pd.DataFrame(data=data)
missing = frame['order_id'].isna() | frame['client_id'].isna()
clean_frame = frame.loc[~ missing].copy()

empty_values_cnt = frame.isna().sum()

large_orders = frame.loc[frame['amount'] > 1000]

large_known_clients_orders = large_orders[large_orders['client_id'].notna()]

orders_per_client = frame.groupby('client_id')['event_id'].count()

client_report = frame.groupby('client_id').agg({'event_id':'count', 'amount':'sum'})

client_report = client_report.rename(columns={'event_id':'order_count', 'amount':'total_amount'})

client_report_sorted = client_report.sort_values(by='total_amount', ascending=False)

client_report_sorted.to_csv('client_report.csv', index=False)

loaded_report = pd.read_csv('client_report.csv')

high_value_clients = loaded_report.loc[loaded_report['total_amount'] > 1000]

pivoted_frame = frame.groupby('client_id', dropna=False).agg({'event_id':'count', 'amount':'sum'}).sort_values(by='amount', ascending=False)

pivoted_frame.to_csv('pivoted_frame.csv', index=False)

loaded_report = pd.read_csv('pivoted_frame.csv')

loaded_report = loaded_report.loc[loaded_report['amount'] > 1000]

print(loaded_report)