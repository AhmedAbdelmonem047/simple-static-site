import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_basic_h1(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_leading_and_trailing_whitespace(self):
        md = "   #   Tolkien Fan Club   \n\nSome paragraph"
        self.assertEqual(extract_title(md), "Tolkien Fan Club")

    def test_ignores_h2_and_finds_h1_later(self):
        md = "## Subtitle\n\nSome text\n\n# Real Title"
        self.assertEqual(extract_title(md), "Real Title")

    def test_missing_h1_raises(self):
        with self.assertRaises(ValueError):
            extract_title("## Only H2\n\nNo h1 here.")


if __name__ == "__main__":
    unittest.main()
