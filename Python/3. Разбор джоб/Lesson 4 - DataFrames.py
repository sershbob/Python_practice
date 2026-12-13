import pandas as pd

data = [
        {'event_id': 'e1', 'order_id': 'ord-1', 'client_id':101}, 
        {'event_id': 'e2', 'order_id': None, 'client_id':102},
        {'event_id': 'e3', 'order_id': 'ord-3', 'client_id':None},
        {'event_id': 'e4', 'order_id': 'ord-4', 'client_id':104},
        ]

frame = pd.DataFrame(data=data)
missing = frame['order_id'].isna() | frame['client_id'].isna()
clean_frame = frame.loc[~ missing].copy()

print(clean_frame)