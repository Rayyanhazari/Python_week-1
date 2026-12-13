def calculate_order_metrics(order_list):
    total_revenue=0
    cancelled_count=0
    invalid_count=0

    for order in order_list:
        raw_status=order.get("status")

        if raw_status is None:
            invalid_count=invalid_count+1
        else:
            clean_status= raw_status.strip().lower()

            if clean_status=="completed":
                total_revenue=total_revenue + order["amount"]
            elif clean_status=="cancelled":
                cancelled_count=cancelled_count+1
            else:
                invalid_count=invalid_count+1

    return {
        "total_revenue": total_revenue,
        "cancelled_count": cancelled_count,
        "invalid_count": invalid_count
    }

raw_orders=[
    {"order_id":201,"amount":100.0,"status":"COMPLETED"},
    {"order_id":202,"amount":50.0,"status":" completed"},
    {"order_id":203,"amount":75.0,"status":"Cancelled"},
    {"order_id":204,"amount":40.0,"status":None},
    {"order_id":205,"amount":90.0},
    {"order_id":206,"amount":60.0,"status":"pending"},
    {"order_id":207,"amount":125.0,"status":" completed "}
]

summary=calculate_order_metrics(raw_orders)
print("Summary Report:",summary)



