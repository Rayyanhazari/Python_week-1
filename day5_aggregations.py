import csv

def summarize_by_category(filename):
    summary={}

    with open(filename, mode="r", newline="",encoding="utf-8") as file:
        reader=csv.DictReader(file)

        for row in reader:
            category= row.get("category","unknown").strip().lower()
            amount=float(row["amount"])

            if category not in summary:
                summary[category]={"revenue":0.0,"count":0}

            summary[category]["revenue"] +=amount
            summary[category]["count"]+=1

    return summary

results= summarize_by_category("clean_orders.csv")

print("---Revenue Summary by Category---")
for cat, metrics in results.items():
    aov=metrics["revenue"]/metrics["count"]
    print(f"Catgeory:{cat} | Orders:{metrics['count']} | Total Revenue: ${metrics['revenue']:.2f} | AOV: ${aov:.2f}")