import unittest
from shop.payment import refund_cents


class TestRefund(unittest.TestCase):
    def test_no_fee_key_refunds_in_full(self):
        order = {"items": [{"price": 100, "qty": 2}]}
        self.assertEqual(refund_cents(order), 200)

    def test_fee_kept(self):
        order = {"items": [{"price": 100, "qty": 2}], "fee": 30}
        self.assertEqual(refund_cents(order), 170)
