import pandas as pd
import sqlite3

raw_orders=[
    {"order_id":701,"category":" Food ","amount":50.0},
    {"order_id":702,"category":"food","amount":75.0},
    {"order_id":703,"category":"food","amount":75.0},
    {"order_id":704,"category":None,"amount":110.0},
    {"order_id":705,"category":"Electronics","amount":200.0},
    {"order_id":706,"category":"electronics","amount":40.0},
]

category_tax=[
    {"category":"food","tax_rate":0.05},
    {"category":"electronics","tax_rate":0.18},
    {"category":"clothing","tax_rate":0.12},
]

raw_df=pd.DataFrame(raw_orders)
tax_df=pd.DataFrame(category_tax)

clean_df=(
    raw_df.drop_duplicates(subset=["order_id"],keep="first")
    .dropna(subset=["amount"])
    .copy()
)

clean_df["category"]=(
    clean_df["category"].fillna("uncategorized").str.strip().str.lower()
)

merged_df=pd.merge(clean_df, tax_df, on="category",how="left")
merged_df["tax_rate"]=merged_df["tax_rate"].fillna(0.0)
merged_df["tax_amount"]=(merged_df["amount"]*merged_df["tax_rate"]).round(2)

pandas_summary=(
    merged_df.groupby("category",as_index=False)
    .agg(
        prder_count=("amount","count"),
        total_revenue=("amount","sum"),
        total_tax=("tax_amount","sum"),
    )
)
pandas_summary=pandas_summary[pandas_summary["total_revenue"]>=100].copy()

def label_rev_tier(rev):
    if rev>=150:
        return "high"
    return "medium"

pandas_summary["revenue_tier"]=pandas_summary["total_revenue"].apply(label_rev_tier)
pandas_summary=pandas_summary.sort_values(by=["total_revenue","category"],ascending=[False,True]).reset_index(drop=True)
print("---Pandas weeek 2 capstone summary---")
print(pandas_summary)

conn=sqlite3.connect(":memory:")
raw_df.to_sql("raw_orders",conn, index=False, if_exists="replace")
tax_df.to_sql("category_tax",conn,index=False, if_exists="replace")

query_capstone="""
SELECT
    COALESCE(LOWER(TRIM(o.category)), 'uncategorized') AS category,
    COUNT(*) AS order_count,
    SUM(o.amount) AS total_revenue,
    ROUND(SUM(o.amount * COALESCE(t.tax_rate, 0.0)), 2) AS total_tax,
    CASE
        WHEN SUM(o.amount) >= 150 THEN 'high'
        ELSE 'medium'
    END AS revenue_tier
FROM (
    SELECT DISTINCT order_id, category, amount
    FROM raw_orders
    WHERE amount IS NOT NULL
) o
LEFT JOIN category_tax t
    ON COALESCE(LOWER(TRIM(o.category)), 'uncategorized') = t.category
GROUP BY COALESCE(LOWER(TRIM(o.category)), 'uncategorized')
HAVING SUM(o.amount) >= 100
ORDER BY total_revenue DESC, category ASC;
"""

sql_summary=pd.read_sql_query(query_capstone, conn)
print("\n---sqlite Week 2 capstone summary---")
print(sql_summary)

assert len(pandas_summary)==len(sql_summary)==3, f"expected 3 categories, got{len(sql_summary)}"
assert pandas_summary["category"].tolist()==sql_summary["category"].tolist(),"category order mismatch!"
assert pandas_summary["total_revenue"].tolist()==sql_summary["total_revenue"].tolist(), "Revenue mismatch!"
assert pandas_summary["total_tax"].tolist()==sql_summary["total_tax"].tolist(),"Tax mismatch!"
assert pandas_summary["revenue_tier"].tolist()==sql_summary["revenue_tier"].tolist(),"Tier mismatch!"
uncategorized_tax=sql_summary[sql_summary["category"]=="uncategorized"]["total_tax"].values[0]
assert uncategorized_tax==0.0,f"Expected 0.0, got {uncategorized_tax}"

conn.close()
print("\nDay 12 complete: Week 2 Capstone Pandas and SQL outputs match 100%!")
                      