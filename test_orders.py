from app.tools.orders import (
    get_order_status,
    get_customer_orders
)

print("\n--- TEST 1: GET ORDER STATUS ---")

try:
    order = get_order_status(1)
    print(order)
except Exception as error:
    print("ORDER TEST FAILED:", error)


print("\n--- TEST 2: GET CUSTOMER ORDERS ---")

try:
    orders = get_customer_orders(1)
    print(orders)
    print("Total orders for customer 1:", len(orders))
except Exception as error:
    print("CUSTOMER ORDERS TEST FAILED:", error)