import unittest

from shop.payment import refund_cents


class RefundTest(unittest.TestCase):
    def test_order_without_fee_refunded_in_full(self):
        order = {"items": [{"price": 100, "qty": 2}]}
        self.assertEqual(refund_cents(order), 200)

    def test_fee_is_kept(self):
        order = {"items": [{"price": 100, "qty": 2}], "fee": 30}
        self.assertEqual(refund_cents(order), 170)


if __name__ == "__main__":
    unittest.main()
