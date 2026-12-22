import pandas as pd
import sqlite3

raw_orders = [
    {"order_id": 801, "category": " Food ", "amount": 60.0},
    {"order_id": 802, "category": "food", "amount": 80.0},
    {"order_id": 802, "category": "food", "amount": 80.0},          # duplicate
    {"order_id": 803, "category": "electronics", "amount": 180.0},
    {"order_id": 804, "category": None, "amount": 50.0},            # missing category
    {"order_id": 805, "category": "books", "amount": None},         # missing amount
    {"order_id": 806, "category": "electronics", "amount": 120.0},
]

df=pd.DataFrame(raw_orders)
print("--Raw Data Frame with duplicates---")
print(df)

dedup_df=(
    df.drop_duplicates(subset=["order_id"],keep="first")
    .dropna(subset="amount")
    .copy()
)
dedup_df["category"]=(
    dedup_df["category"].fillna("uncategorized").str.strip().str.lower()
)

pandas_summary=(
    dedup_df.groupby("category",as_index=False)
    .agg(
        order_count=("amount","count"),
        total_revenue=("amount","sum"),
    )
)

high_rev=pandas_summary[pandas_summary["total_revenue"]>=100]

high_rev=high_rev.sort_values(by=["total_revenue"],ascending=False)

print("\n---Pandas CTE Equivalent---")
print(high_rev)

conn=sqlite3.connect(":memory:")
df.to_sql("dedup_orders",conn, index=False, if_exists="replace")

query_ctes="""
WITH Cleaned_orders AS(
SELECT DISTINCT
order_id,
COALESCE(LOWER(TRIM(category)),'uncategorized') AS category,
amount

FROM dedup_orders
WHERE amount IS NOT NULL
)
SELECT
category,
COUNT(order_id) AS order_count,
SUM(amount) AS total_revenue
FROM cleaned_orders 
GROUP BY category
HAVING SUM(amount)>=100
ORDER BY total_revenue DESC
"""
sql_summary=pd.read_sql_query(query_ctes, conn)
print("\n---sqlite day 13 ctes summary---")
print(sql_summary)