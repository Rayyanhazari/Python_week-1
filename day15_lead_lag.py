import pandas as pd
import sqlite3

orders = [
    {"order_id": 801, "category": "electronics", "order_date": "2026-12-01", "amount": 100.0},
    {"order_id": 802, "category": "electronics", "order_date": "2026-12-02", "amount": 150.0},
    {"order_id": 803, "category": "electronics", "order_date": "2026-12-03", "amount": 120.0},
    {"order_id": 804, "category": "food", "order_date": "2026-12-01", "amount": 40.0},
    {"order_id": 805, "category": "food", "order_date": "2026-12-02", "amount": 75.0},
    {"order_id": 806, "category": "food", "order_date": "2026-12-03", "amount": 60.0},
]

df=pd.DataFrame(orders)
print("---Orders---")
print(df)

mango=df.copy()

mango=mango.sort_values(
    by=["category","order_date"],
    ascending=[True,True]
)
mango["prev_amount"]=mango.groupby("category")["amount"].shift(1)
mango["next_amount"]=mango.groupby("category")["amount"].shift(-1)

print("\n---pandas lead/lag---")
print(mango)

conn=sqlite3.connect(":memory:")
df.to_sql("orders",conn,index=False,if_exists="replace")

query_lead_lag="""
SELECT
order_id,
category,
order_date,
amount,
LAG(amount,1) OVER(PARTITION BY category ORDER BY order_date ASC) AS prev_amount,
LEAD(amount,1) OVER(PARTITION BY category ORDER BY order_date ASC) AS next_amount
FROM orders
ORDER BY category ASC, order_date ASC
"""

sql_df=pd.read_sql_query(query_lead_lag, conn)
print("\n---SQLite lead/lag---")
print(sql_df)
conn.close()
                    

