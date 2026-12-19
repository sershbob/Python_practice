import pandas as pd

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

print(orders_with_clients)
