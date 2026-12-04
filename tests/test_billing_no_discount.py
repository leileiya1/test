import unittest

from app.billing import invoice_total


class BillingNoDiscountTest(unittest.TestCase):
    def test_missing_discount_pays_full_price(self):
        self.assertEqual(invoice_total({"lines": [{"cents": 500}, {"cents": 250}]}), 750)


if __name__ == "__main__":
    unittest.main()
