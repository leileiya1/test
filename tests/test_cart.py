import unittest

from shop.service import cart_page


class CartTest(unittest.TestCase):
    def test_average(self):
        page = cart_page([{"price": 100, "qty": 1}, {"price": 200, "qty": 1}])
        self.assertEqual(page, {"items": 2, "average": 150})


if __name__ == "__main__":
    unittest.main()
