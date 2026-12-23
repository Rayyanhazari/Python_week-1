import pandas as pd
import sqlite3 
orders = [
    {"order_id": 701, "category": "electronics", "amount": 200.0},
    {"order_id": 702, "category": "electronics", "amount": 150.0},
    {"order_id": 703, "category": "electronics", "amount": 200.0},
    {"order_id": 704, "category": "food", "amount": 60.0},
    {"order_id": 705, "category": "food", "amount": 90.0},
    {"order_id": 706, "category": "food", "amount": 60.0},
]

df=pd.DataFrame(orders)
print("---Orders---")
print(df)
sup_gang=df.copy()

sup_gang = sup_gang.sort_values(
    by=["category", "amount", "order_id"],
    ascending=[True, False, True]
)

sup_gang["row_num"]=sup_gang.groupby("category").cumcount()+1
sup_gang["rank"]= sup_gang.groupby("category")["amount"].rank(method="min",ascending=False).astype(int)
print("\n---Pandas Ranked---")
print(sup_gang)

conn=sqlite3.connect(":memory:")
df.to_sql("orders",conn,index=False,if_exists="replace")

query_windowfuc="""
SELECT
order_id,
category,
amount,
ROW_NUMBER() OVER(PARTITION BY category ORDER BY amount DESC, order_id ASC) AS row_num,
RANK() OVER(PARTITION BY category ORDER BY amount DESC) AS rank
FROM orders
ORDER BY category ASC,row_num ASC
"""
sql_df=pd.read_sql_query(query_windowfuc,conn)
print("\n---SQLite Ranked---")
print(sql_df)

conn.close()