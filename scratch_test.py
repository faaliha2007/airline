import pandas as pd
import numpy as np
import pymongo

client = pymongo.MongoClient('mongodb://localhost:27017/')
db = client['airline_db']
collection = db['complaints']
data = list(collection.find({}, {'_id': 0}))

df = pd.DataFrame(data)
df = df.replace({np.nan: 0})

print("Before filter:", len(df))
df = df[df['Year'] == 2026]
print("After year 2026 filter:", len(df))

if not df.empty:
    df['YearMonth'] = df['Year'].astype(str) + '-' + df['Month'].astype(str).str.zfill(2)
    monthly = df.groupby('YearMonth')['Cancelled'].sum().reset_index()
    monthly = monthly.sort_values('YearMonth')
    
    trend_data = {
        "labels": monthly['YearMonth'].tolist(),
        "values": np.array(monthly['Cancelled']).tolist() 
    }
    print("Trend Data:", trend_data)
else:
    print("Empty df after filter!")
