import logging

logger = logging.getLogger(__name__)

COUPONS = {"WELCOME": {"percent": 10}}


def discount_percent(code):
    """Discount for a coupon the customer typed in; an unknown coupon gives no discount."""
    if code not in COUPONS:
        logger.warning("Unknown coupon code: %r", code)
        return 0
    return COUPONS[code]["percent"]
