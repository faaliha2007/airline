import pandas as pd
import numpy as np

# Load local CSV 
df = pd.read_csv('data/complaints.csv').replace({np.nan: 0})
df['Year'] = df['Year'].astype(int)
df['Month'] = df['Month'].astype(int)

# Let's say user selects Hawaiian, 2026, Month 4
req_airline = 'Hawaiian'
req_year = 2026
req_month = 4

df_filtered = df[(df['Airline'] == req_airline) & (df['Year'] == req_year) & (df['Month'] == req_month)]
print("FILTERED LENGTH:", len(df_filtered))
print("CANCELLED:", df_filtered['Cancelled'].sum())

# What about scheduled
print("SCHEDULED:", df_filtered['Scheduled'].sum())
