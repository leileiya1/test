import unittest

from shop.cart import average_price
from shop.service import cart_page


class EmptyCartTest(unittest.TestCase):
    def test_empty_cart(self):
        self.assertEqual(cart_page([]), {"items": 0, "average": 0})

    def test_zero_qty(self):
        self.assertEqual(average_price([{"price": 100, "qty": 0}]), 0)


if __name__ == "__main__":
    unittest.main()
