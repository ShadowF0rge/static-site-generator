
from platform import node
import unittest
from unittest import result

from textnode import TextNode, TextType
from splitter import split_nodes_delimiter


class TestSplitNodesDelimiter(unittest.TestCase):

    # BASIC TESTS

    def test_bold(self):
        node = TextNode("Hello **World**!", TextType.TEXT)
        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        expected = [
            TextNode("Hello ", TextType.TEXT),
            TextNode("World", TextType.BOLD),
            TextNode("!", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_italic(self):
        node = TextNode("Hello _World_!", TextType.TEXT)
        result = split_nodes_delimiter(
            [node], "_", TextType.ITALIC
        )

        expected = [
            TextNode("Hello ", TextType.TEXT),
            TextNode("World", TextType.ITALIC),
            TextNode("!", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_code(self):
        node = TextNode("Use `print()` here", TextType.TEXT)
        result = split_nodes_delimiter(
            [node], "`", TextType.CODE
        )

        expected = [
            TextNode("Use ", TextType.TEXT),
            TextNode("print()", TextType.CODE),
            TextNode(" here", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    # MULTIPLE DELIMITERS

    def test_multiple_bold_sections(self):
        node = TextNode(
            "Hello **World** and **Python**!",
            TextType.TEXT
        )

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        expected = [
            TextNode("Hello ", TextType.TEXT),
            TextNode("World", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("Python", TextType.BOLD),
            TextNode("!", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_multiple_nodes(self):
        nodes = [
            TextNode("Hello **World**", TextType.TEXT),
            TextNode("Python **Rocks**", TextType.TEXT),
        ]

        result = split_nodes_delimiter(
            nodes, "**", TextType.BOLD
        )

        expected = [
            TextNode("Hello ", TextType.TEXT),
            TextNode("World", TextType.BOLD),
            TextNode("Python ", TextType.TEXT),
            TextNode("Rocks", TextType.BOLD),
        ]

        self.assertEqual(result, expected)

    # EXISTING FORMATTING

    def test_preserve_existing_bold(self):
        node = TextNode("Already bold", TextType.BOLD)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [node])

    def test_preserve_multiple_node_types(self):
        nodes = [
            TextNode("Normal", TextType.TEXT),
            TextNode("Bold", TextType.BOLD),
            TextNode("Code", TextType.CODE),
        ]

        result = split_nodes_delimiter(
            nodes, "**", TextType.BOLD
        )

        self.assertEqual(result, nodes)

    # EDGE CASES

    def test_empty_list(self):
        result = split_nodes_delimiter(
            [], "**", TextType.BOLD
        )

        self.assertEqual(result, [])

    def test_empty_string(self):
        node = TextNode("", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        expected = []

        self.assertEqual(result, expected)

    def test_only_bold_text(self):
        node = TextNode("**Hello**", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        expected = [TextNode("Hello", TextType.BOLD)]

        self.assertEqual(result, expected)

    def test_unclosed_delimiter(self):
        node = TextNode("Hello **World", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            )



if __name__ == "__main__":
    unittest.main()
