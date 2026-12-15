import pandas as pd
import sqlite3

orders_df=pd.read_csv("clean_orders.csv")
orders_df["category"]=orders_df["category"].str.strip().str.lower()

extra_order=pd.DataFrame([
    {"order_id":409,"amount":40.0,"status":"completed","category":"books"}
])
orders_df=pd.concat([orders_df, extra_order],ignore_index=True)

tax_df=pd.DataFrame([
    {"category":"food","tax_rate":0.05},
    {"category":"electronics","tax_rate":0.18},
    {"category":"clothing","tax_rate":0.12}
])

pandas_inner=pd.merge(orders_df, tax_df, on="category", how="inner")
print("---Pandas INNER JOIN---")
print(pandas_inner)

pandas_left=pd.merge(orders_df, tax_df, on="category",how="left")
print("\n---Pandas LEFT JOIN---")
print(pandas_left)

conn=sqlite3.connect(":memory:")
orders_df.to_sql("orders", conn, index=False, if_exists="replace")
tax_df.to_sql("category_tax", conn, index=False, if_exists="replace")

query_inner = """
SELECT
    o.order_id,
    o.category,
    o.amount,
    t.tax_rate
FROM orders o
INNER JOIN category_tax t
    ON o.category = t.category;
"""
sql_inner = pd.read_sql_query(query_inner, conn)
print("\n--- SQL INNER JOIN ---")
print(sql_inner)

query_left = """
SELECT
    o.order_id,
    o.category,
    o.amount,
    t.tax_rate,
    ROUND(o.amount* COALESCE(t.tax_rate, 0.0),2) AS tax_amount
FROM orders o
LEFT JOIN category_tax t
    ON o.category = t.category;
"""
sql_left = pd.read_sql_query(query_left, conn)
print("\n--- SQL LEFT JOIN ---")
print(sql_left)

assert len(pandas_inner) == len(sql_inner) == 2, "INNER JOIN row counts do not match!"
assert len(pandas_left) == len(sql_left) == 3, "LEFT JOIN row counts do not match!"
books_tax=sql_left[sql_left["order_id"]==409]["tax_amount"].values[0]
assert books_tax==0.0,f"Expected 0.0, got {books_tax}"

conn.close()
print("\nDay 9 complete: Pandas merges and SQL JOINs match 100%!")
