from email.mime import text
import unittest
from unittest import result
from textnode import TextNode, TextType, text_to_textnodes


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)


        node = TextNode("This is a text node", TextType.CODE)
        node2 = TextNode("This is a text node", TextType.CODE)
        self.assertEqual(node, node2)

        node = TextNode("Hi", TextType.CODE, None)
        node2 = TextNode("This is a text node", TextType.BOLD, None)
        self.assertNotEqual(node, node2)

    def test_repr(self):
        node = TextNode("This is a text node", TextType.CODE)
        self.assertEqual(
            "TextNode(This is a text node, `Code text`, None)", repr(node)
        )

    

    def test_text_to_textnodes_plain_text(self):
        text = "Hello World"

        result = text_to_textnodes(text)

        expected = [
            TextNode("Hello World", TextType.TEXT)
        ]

        self.assertListEqual(expected, result)


    def test_text_to_textnodes_bold(self):
        text = "This is **bold** text"

        result = text_to_textnodes(text)

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]

        self.assertListEqual(expected, result)


    def test_text_to_textnodes_italic_and_code(self):
        text = "This is _italic_ and `code`"

        result = text_to_textnodes(text)

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" and ", TextType.TEXT),
            TextNode("code", TextType.CODE),
        ]

        self.assertListEqual(expected, result)


    def test_text_to_textnodes_image_and_link(self):
        text = "![cat](cat.png) and [Google](google.com)"

        result = text_to_textnodes(text)

        expected = [
            TextNode("cat", TextType.IMAGE, "cat.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("Google", TextType.LINKS, "google.com"),
        ]

        self.assertListEqual(expected, result)



if __name__ == "__main__":
    unittest.main()