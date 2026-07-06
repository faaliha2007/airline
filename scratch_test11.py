import pandas as pd
df = pd.read_csv('data/complaints.csv')

# check 2004 vs 2005 vs 2006 for Hawaiian Month 4 cancelled
for y in [2004, 2005, 2006, 2015, 2026]:
    subset = df[(df['Airline'] == 'Hawaiian') & (df['Year'] == y) & (df['Month'] == 4)]
    if not subset.empty:
        print(f"Hawaiian {y} Month 4 Cancelled: {subset['Cancelled'].sum()}")
    else:
        print(f"Hawaiian {y} Month 4: NO DATA")

# check Month 1 vs Month 2 vs Month 3 for 2026 Hawaiian
for m in [1, 2, 3, 4, 5]:
    subset = df[(df['Airline'] == 'Hawaiian') & (df['Year'] == 2026) & (df['Month'] == m)]
    if not subset.empty:
        print(f"Hawaiian 2026 Month {m} Cancelled: {subset['Cancelled'].sum()}")
    else:
        print(f"Hawaiian 2026 Month {m}: NO DATA")
