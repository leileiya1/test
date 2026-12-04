import unittest
from shop.coupon import discount_percent


class TestCoupon(unittest.TestCase):
    def test_known(self):
        self.assertEqual(discount_percent("WELCOME"), 10)

    def test_unknown_gives_no_discount(self):
        with self.assertLogs("shop.coupon", level="WARNING") as cm:
            self.assertEqual(discount_percent("NOPE"), 0)
        self.assertEqual(len(cm.records), 1)
        self.assertIn("NOPE", cm.output[0])


if __name__ == "__main__":
    unittest.main()
