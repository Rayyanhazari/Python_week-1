import json

def process_events(input_file,output_file):
    with open(input_file, mode="r",encoding="utf-8") as file:
        payload=json.load(file)

    raw_events=payload.get("events",[])
    clean_records=[]
    skipped_count=0

    for item in raw_events:
        user_info=item.get("user",{})
        order_info=item.get("order",{})

        status=order_info.get("status","".strip().lower())
        if status !="completed":
            skipped_count+=1
            continue

        try:
            amount=float(order_info.get("amount"))
        except (ValueError,TypeError):
            skipped_count+=1
            continue

        clean_records.append({
            "event_id": item.get("event_id"),
            "user_id":user_info.get("id"),
            "tier":user_info.get("tier","standard").strip().lower(),
            "amount":amount
        })

    with open(output_file,mode="w", encoding="utf-8") as out_file:
        json.dump(clean_records, out_file,indent=4)

    return clean_records, skipped_count

cleaned, skipped = process_events("raw_events.json","clean_events.json")
print(f"Valid Events Saved:{len(cleaned)} | Skipped/Errors: {skipped}")
for record in cleaned:
    print(record)