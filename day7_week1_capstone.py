import csv
import json

def load_csv_orders(csv_file):
    records=[]
    with open(csv_file, mode="r",newline="",encoding="utf-8") as file:
        reader=csv.DictReader(file)
        for row in reader:
            try:
                records.append({
                    "source": "csv_orders",
                    "group":row.get("category","unkown").strip().lower(),
                    "amount":float(row["amount"])
                })
            except(ValueError,TypeError,KeyError):
                continue
    return records

def load_json_events(json_file):
    records=[]
    with open(json_file, mode="r", encoding="utf-8",) as file:
        events=json.load(file)
        for item in events:
            try:
                records.append({
                    "source": "json_events",
                    "group":item.get("tier","standard").strip().lower(),
                    "amount": float(item["amount"])
                })
            except(ValueError,TypeError,KeyError):
                continue
    return records

def aggregate_revenue(all_records):
    summary={}
    for rec in all_records:
        grp=rec["group"]
        if grp not in summary :
            summary[grp]={"count":0,"total_revenue":0.0}
        summary[grp]["count"] +=1
        summary[grp]["total_revenue"] = round(summary[grp]["total_revenue"]+ rec["amount"],2)
    return summary

csv_data=load_csv_orders("clean_orders.csv")
json_data=load_json_events("clean_events.json")
combined=csv_data+json_data

report=aggregate_revenue(combined)

assert len(csv_data)==2, f"Expected 2 Csv rows, got {len(csv_data)}"
assert len(json_data)==3, f"Expected 3 JSON rows, got {len(json_data)}"
assert len(combined)==5, f"Expected 5 combined records,got {len(combined)}"
assert report["food"]["total_revenue"]==75.5, "food revenue mismatch!"
assert report["electronics"]["total_revenue"]==120.25,"Electronics revenue mismatch!"
assert report["pro"]["total_revenue"]==149.5, "Pro revenue mismatch!"
assert report["standard"]["total_revenue"]==130.25, "standard revenue mismathc!"

with open("capstone_summary.json",mode="w",encoding="utf-8") as out_file:
    json.dump(report, out_file, indent=4)

print("All assert checks passed! week 1 Capstone Summary:")
for group_name, metrics in report.items():
    print(f"{group_name}: {metrics['count']} orders | ${metrics['total_revenue']:.2f}")