orders= [
    {"order_id": 101, "amount": 50.0, "status": "completed"},
    {"order_id": 102, "amount": 120.0, "status": "cancelled"},
    {"order_id": 103, "amount": 30.0, "status": "completed"},
    {"order_id": 104, "amount": 200.0, "status": "completed"},
    {"order_id": 105, "amount": 75.0, "status": "completed"},
]

total_revenue=0
cancelled_count=0

for order in orders:
    if order["status"]=="completed":
        total_revenue = total_revenue + order["amount"]
    else:
        cancelled_count= cancelled_count + 1

print("total_revenue:", total_revenue)
print("cancelled_orders:", cancelled_count)