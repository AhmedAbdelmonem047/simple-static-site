import unittest

from textnode import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):

    def test_heading(self):
        self.assertEqual(
            block_to_block_type("# Heading"),
            BlockType.HEADING
        )

        self.assertEqual(
            block_to_block_type("###### Heading"),
            BlockType.HEADING
        )

    def test_invalid_heading(self):
        self.assertEqual(
            block_to_block_type("####### Heading"),
            BlockType.PARAGRAPH
        )

        self.assertEqual(
            block_to_block_type("#Heading"),
            BlockType.PARAGRAPH
        )

    def test_code(self):
        block = '```\nprint("Hello World")\n```'

        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )

    def test_invalid_code(self):
        self.assertEqual(
            block_to_block_type("```\nprint('Hello')"),
            BlockType.PARAGRAPH
        )

    def test_quote(self):
        block = "> First line\n> Second line\n>Third line"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )

    def test_invalid_quote(self):
        block = "> First line\nSecond line"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_unordered_list(self):
        block = "- Apple\n- Orange\n- Banana"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.UNORDERED_LIST
        )

    def test_invalid_unordered_list(self):
        block = "- Apple\nOrange"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list(self):
        block = "1. First\n2. Second\n3. Third"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.ORDERED_LIST
        )

    def test_invalid_ordered_list(self):
        block = "1. First\n3. Second"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_paragraph(self):
        block = "This is a normal paragraph."

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )


if __name__ == "__main__":
    unittest.main()