import unittest

from app.visits import average_wait


class EmptyVisitsTest(unittest.TestCase):
    def test_no_visits(self):
        self.assertEqual(average_wait([]), 0)


if __name__ == "__main__":
    unittest.main()
