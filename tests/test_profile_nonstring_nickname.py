import unittest

from app.profile import display_name


class DisplayNameNonStringNicknameTest(unittest.TestCase):
    def test_numeric_nickname(self):
        self.assertEqual(display_name({"name": "Amy Li", "nickname": 123}), "123")


if __name__ == "__main__":
    unittest.main()
