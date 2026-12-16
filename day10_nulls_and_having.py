import pandas as pd
import sqlite3

raw_data=[
    {"order_id":501,"category":"food","amount":45.0},
    {"order_id":502,"category":"food","amount":60.0},
    {"order_id":503,"category":None,"amount":90.0},
    {"order_id":504,"category":"electronics","amount":None},
    {"order_id":505,"category":"electronics","amount":150.0},
    {"order_id":506,"category":"books","amount":30.0},
]

df=pd.DataFrame(raw_data)
print("---Raw DataFrame with Missing Values---")
print(df)

print("\n---Misssing Value Counts---")
print(df.isna().sum())

df_valid_amounts=df.dropna(subset=["amount"]).copy()

df_valid_amounts["category"]=df_valid_amounts["category"].fillna("uncategorized")
print("\n--Cleaned Pandas DataFrame---")
print(df_valid_amounts)

pandas_grouped=(
    df_valid_amounts.groupby("category",as_index=False)
    .agg(
        prder_count=("amount","count"),
        total_revenue=("amount","sum")
    )
)
pandas_high_rev=pandas_grouped[pandas_grouped["total_revenue"]>=100]
print("\n---Pandas Categories with Revenue>=$100---")
print(pandas_high_rev)

#------------------------------------------------

conn=sqlite3.connect(":memory:")
df.to_sql("raw_orders",conn, index=False, if_exists="replace")

query_null_audit="""
SELECT order_id,category,amount
FROM raw_orders
WHERE category IS NULL OR amount IS NULL;
"""
sql_nulls=pd.read_sql_query(query_null_audit,conn)
print("\n---SQL NULL Audit Rows---")
print(sql_nulls)

query_having="""
SELECT
COALESCE(category,'uncategorized') AS category,
COUNT(*) AS order_count,
SUM(amount) AS total_revenue
FROM raw_orders
WHERE amount IS NOT NULL
GROUP BY COALESCE(category,'uncategorzed')
HAVING SUM(amount)>=100
ORDER BY total_revenue DESC;
"""
sql_high_rev=pd.read_sql_query(query_having, conn)
print("\n---SQL HAVING Revenue>=$100---")
print(sql_high_rev)

assert len(sql_nulls)== 2, f"Expected 2 NULL audit rows, go {len(sql_nulls)}"
assert len(pandas_high_rev)== len(sql_high_rev)==2, "Pandas and SQL HAVING counts do not match!"
electronics_revenue=sql_high_rev[sql_high_rev["category"]=="electronics"]["total_revenue"].values[0]
assert electronics_revenue==150.0, f"Expected 150.0, got {electronics_revenue}"
conn.close()
print("\nDay 10 complete: Pandas missing data and SQL NULL/HAVING match 100%!")