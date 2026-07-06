import pandas as pd
df = pd.DataFrame({'Month': [1, 2, 10]})
try:
    print(df['Month'].astype(str).str.zfill(2).tolist())
except Exception as e:
    print(e)
