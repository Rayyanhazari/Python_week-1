import pandas as pd
import sqlite3

df=pd.read_csv("clean_orders.csv")

print("---Raw DataFrame---")
print(df)

df["category"]= df["category"].str.strip().str.lower()

high_value_df=df[df["amount"]>80]
print("\n---Orders>$80---")
print(high_value_df)

pandas_summary=(
    df.groupby("category", as_index=False)
    .agg(
        order_count=("amount","count"),
        total_revenue=("amount","sum")
    )
)
print("\n---Pandas Groupby Summary---")
print(pandas_summary)

conn=sqlite3.connect(":memory:")
df.to_sql("orders", conn, index=False, if_exists="replace")

query_where="""
SELECT
order_id,category,amount
FROM orders
WHERE amount>80;
"""
sql_filtered = pd.read_sql_query(query_where, conn)
print("\n--- SQL WHERE amount>80---")
print(sql_filtered)

query_groupby="""
SELECT
category,
COUNT(*) AS order_count,
SUM(amount) AS total_revenue,
AVG(amount) AS Avg_order_value
FROM orders
GROUP BY category
ORDER BY total_revenue DESC;
"""
sql_summary=pd.read_sql_query(query_groupby, conn)
print("\n---SQL GROUP BY Summary---")
print(sql_summary)

assert len(sql_filtered)== len(high_value_df), "pandas and sql filter counts do not match"
assert len(sql_summary)==2, f"Expected 2 categories, got {len(sql_summary)}"
food_revenue=sql_summary[sql_summary["category"]== "food"]["total_revenue"].values[0]
assert food_revenue==75.5, f"Expected 75.5, got {food_revenue}"
conn.close()
print("\nDay 8 complete: Pandas and sql outputs match 100%!")