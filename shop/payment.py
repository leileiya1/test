def refund_cents(order):
    """What to pay back. The handling fee is kept; an order without a fee is refunded in full."""
    return sum(item["price"] * item["qty"] for item in order["items"]) - order.get("fee", 0)
