
"""
demo_orders.py
Simulated local order records for the offline ZenithMart chatbot demo.

These are demonstration records, not real customer orders.
"""

DEMO_ORDERS = {
    "ZM26121200001": {
        "order_id": "ZM26121200001",
        "status": "Pending"
    },
    "ZM26121200002": {
        "order_id": "ZM26121200002",
        "status": "Shipped"
    },
    "ZM26121200003": {
        "order_id": "ZM26121200003",
        "status": "Delivered"
    }
}


def get_order(order_id):
    """
    Retrieve an order using its Order ID.

    Returns:
        Order dictionary if found.
        None if the Order ID does not exist.
    """
    if not isinstance(order_id, str):
        return None

    order_id = order_id.strip().upper()

    order = DEMO_ORDERS.get(order_id)

    if order is None:
        return None

    return order.copy()


if __name__ == "__main__":
    print("Testing simulated order records:\n")

    test_ids = [
        "ZM26121200001",
        "ZM26121200002",
        "ZM26121200003",
        "ZM99999999999"
    ]

    for order_id in test_ids:
        print(order_id, "->", get_order(order_id))
