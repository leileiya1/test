from shop.cart import average_price
from shop.coupon import discount_percent
from shop.payment import refund_cents


def cart_page(items):
    return {"items": len(items), "average": average_price(items)}


def apply_coupon(total, code):
    return total * (100 - discount_percent(code)) // 100


def refund(order):
    return {"refund": refund_cents(order)}
