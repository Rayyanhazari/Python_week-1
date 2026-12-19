import pandas as pd
import sqlite3

raw_orders= [
    {"order_id": 601, "category":"food", "amount":45.0},
    {"order_id":602, "category":"electronics","amount":250.0},
    {"order_id":603,"category":"books","amount":90.0},
    {"order_id": 604, "category": "food", "amount": 120.0},
    {"order_id": 605, "category": "books", "amount": 30.0},
    {"order_id": 605, "category": "books", "amount": 30.0},
]

df=pd.DataFrame(raw_orders)
print("---Raw Dataframe (with duplicates)---")
print(df)

dedup_df=df.drop_duplicates(subset=["order_id"],keep="first").copy()

dedup_df=dedup_df.sort_values(by=["amount","order_id"], ascending=[False,True])

def label_tier(amount):
    if amount>=150:
        return "high"
    elif amount>=60:
        return "medium"
    else:
        return "low"

dedup_df["order_tier"]=dedup_df["amount"].apply(label_tier)
print("\n---pandas Deduplicated, sorted & tiered---")
print(dedup_df)

conn=sqlite3.connect(":memory:")
df.to_sql("raw_orders", conn, index=False, if_exists="replace")

query_case= """
SELECT DISTINCT
order_id,
category,
amount,
CASE 
    WHEN amount>=150 THEN 'high'
    WHEN amount>=60 THEN 'medium'
    ELSE 'low'
END AS order_tier     
FROM raw_orders
ORDER BY amount DESC, order_id ASC
"""
sql_tiered=pd.read_sql_query(query_case, conn)
print(sql_tiered)

assert len(dedup_df) == len(sql_tiered) == 5, f"expected 5 unique orders, got {len(sql_tiered)}"
assert sql_tiered.iloc[0]["order_tier"] == "high", "top order should be 'high' tier!"
order_603_tier = sql_tiered[sql_tiered["order_id"] == 603]["order_tier"].values[0]
assert order_603_tier == "medium", f"Expected 'medium', got {order_603_tier}"



conn.close()
print("\nDay 11 complete: Pandas dedun/tiers and sql distinct/case when match 100%!")