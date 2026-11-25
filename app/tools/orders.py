
from sqlalchemy import text
from app.db.database import engine


def get_order_status(order_id: int):
    """Retrieve order details using an order ID."""

    query = text("""
        SELECT
            order_id,
            customer_id,
            order_date,
            status,
            total_amount
        FROM orders
        WHERE order_id = :order_id
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"order_id": order_id}
        ).mappings().first()

    if result is None:
        return {"error": "Order not found"}

    return dict(result)


def get_customer_orders(customer_id: int):
    """Retrieve all orders belonging to a customer."""

    query = text("""
        SELECT
            order_id,
            customer_id,
            order_date,
            status,
            total_amount
        FROM orders
        WHERE customer_id = :customer_id
        ORDER BY order_date DESC
    """)

    with engine.connect() as connection:
        results = connection.execute(
            query,
            {"customer_id": customer_id}
        ).mappings().all()

    return [dict(row) for row in results]
