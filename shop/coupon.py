COUPONS = {"WELCOME": {"percent": 10}}


def discount_percent(code):
    """Discount for a coupon the customer typed in; an unknown coupon gives no discount."""
    return COUPONS.get(code, {"percent": 0})["percent"]
