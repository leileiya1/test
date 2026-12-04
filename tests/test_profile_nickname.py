import unittest

from app.profile import display_name


class DisplayNameNoNicknameTest(unittest.TestCase):
    def test_missing_nickname(self):
        self.assertEqual(display_name({"name": "Amy Li"}), "Amy Li")

    def test_none_nickname(self):
        self.assertEqual(display_name({"name": "Amy Li", "nickname": None}), "Amy Li")


if __name__ == "__main__":
    unittest.main()
