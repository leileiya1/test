import unittest

from shop.coupon import discount_percent


class CouponTest(unittest.TestCase):
    def test_known(self):
        self.assertEqual(discount_percent("WELCOME"), 10)

    def test_unknown_coupon_gives_no_discount(self):
        self.assertEqual(discount_percent("BOGUS"), 0)


if __name__ == "__main__":
    unittest.main()
