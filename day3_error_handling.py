def clean_and_filter_orders(order_list):
    valid_orders=[]
    error_count=0

    for order in order_list:
        raw_status=order.get("status")
        raw_amount=order.get("amount")

        if raw_status is None or raw_status.strip().lower() !="completed":
            continue

        try:
            clean_amount= float(raw_amount)

            valid_orders.append({
                "order_list":order["order_id"],
                "amount":clean_amount,
                "status": "completed"
            })
        except(ValueError,TypeError):
            error_count=error_count+1
            print(f"Skipping corrupted order {order.get('order_id')}:bad amount '{raw_amount}'")

    return{
        "valid_orders": valid_orders,
        "valid_count": len(valid_orders),
        "error_count": error_count
    }

raw_orders=[
    {"order_id":301,"amount":150.50,"status":"COMPLETED"},
    {"order_id":302,"amount":"FREE","status":"completed"},
    {"order_id":303,"amount":80,"status":" completed"},
    {"order_id":304,"amount":None,"status":"completed"},
    {"order_id":305,"amount":200.0,"status":"cancelled"},
    {"order_id":306,"amount":"N/A","status":"completed"},
    {"order_id":307,"amount":"99.85","status":"completed"}
]

result=clean_and_filter_orders(raw_orders)
print("\nClean Records:", result["valid_orders"])
print("Valid Count:", result["valid_count"],"| Error Count:", result["error_count"])
