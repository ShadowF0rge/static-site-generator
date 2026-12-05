import unittest

from markdown_to_blocks import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)

        expected = [
            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
            "- This is a list\n- with items",
        ]

        self.assertEqual(blocks, expected)

    def test_single_block(self):
        md = "Just one paragraph"

        self.assertEqual(
            markdown_to_blocks(md),
            ["Just one paragraph"]
        )

    def test_empty_markdown(self):
        md = ""

        self.assertEqual(
            markdown_to_blocks(md),
            []
        )

    def test_multiple_empty_lines(self):
        md = "First block\n\n\n\nSecond block"

        self.assertEqual(
            markdown_to_blocks(md),
            ["First block", "Second block"]
        )

    def test_leading_and_trailing_whitespace(self):
        md = "   First block   \n\n   Second block   "

        self.assertEqual(
            markdown_to_blocks(md),
            ["First block", "Second block"]
        )