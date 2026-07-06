import pandas as pd
import numpy as np
import pymongo

client = pymongo.MongoClient('mongodb://localhost:27017/')
db = client['airline_db']
collection = db['complaints']
data = list(collection.find({}, {'_id': 0}))

df = pd.DataFrame(data)

# Print types
print("Types before processing:", df.dtypes)

# Handle null values using numpy
df = df.replace({np.nan: 0})

years = sorted(df['Year'].unique().tolist())
print("Unique Years:", years)

# Test casting logic
req_year = '2026.0'
try:
    int(req_year)
except Exception as e:
    print("Error parsing year:", e)
    
req_year = '2026'
df = df[df['Year'] == int(req_year)]
print("After string filter:", len(df))
