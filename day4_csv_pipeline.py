import csv

def process_orders_csv(input_file, output_file):
    valid_orders=[]
    error_count=0

    with open(input_file, mode="r", newline="", encoding="utf-8") as infile:
        reader=csv.DictReader(infile)

        for row in reader:
            raw_status=row.get("status")
            raw_amount=row.get("amount")

            if raw_status is None or raw_status.strip().lower() !="completed":
                continue

            try:
                clean_amount=float(raw_amount)
                valid_orders.append({
                    "order_id": row["order_id"],
                    "amount": clean_amount,
                    "status": "completed"
                })
            except (ValueError,TypeError):
                error_count=error_count+1
                print(f"Skipping corrupted row {row.get('order_id')}: bad amount '{raw_amount}'")

    fieldnames=["order_id","amount","status"]
    with open(output_file,mode="w",newline="",encoding="utf-8") as outfile:
        writer=csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(valid_orders)

    return{
        "valid_count": len(valid_orders),
        "error_count": error_count
    }

stats=process_orders_csv("raw_orders.csv","clean_orders.csv")
print("\nPipeline Finished!")
print("clean rows saved:", stats["valid_count"])
print("Corrupted rows skipped:", stats["error_count"])



            