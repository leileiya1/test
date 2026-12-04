def average_price(items):
    """Average unit price shown on the cart page, in cents."""
    total = sum(item["price"] * item["qty"] for item in items)
    count = sum(item["qty"] for item in items)
    if count == 0:
        return 0
    return total // count
