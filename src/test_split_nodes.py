import unittest
from extract import *
from split_nodes import split_nodes_image, split_nodes_link
from textnode import TextNode, TextType


def test_split_multiple_images(self):
    node = TextNode(
        "![cat](cat.png) and ![dog](dog.png)",
        TextType.TEXT,
    )

    result = split_nodes_image([node])

    expected = [
        TextNode("cat", TextType.IMAGE, "cat.png"),
        TextNode(" and ", TextType.TEXT),
        TextNode("dog", TextType.IMAGE, "dog.png"),
    ]

    self.assertListEqual(expected, result)


def test_split_image_without_text(self):
    node = TextNode("![cat](cat.png)", TextType.TEXT)

    result = split_nodes_image([node])

    expected = [
        TextNode("cat", TextType.IMAGE, "cat.png"),
    ]

    self.assertListEqual(expected, result)


def test_split_no_images(self):
    node = TextNode("Just normal text", TextType.TEXT)

    result = split_nodes_image([node])

    self.assertListEqual([node], result)


def test_split_image_with_text_around(self):
    node = TextNode(
        "Before ![cat](cat.png) After",
        TextType.TEXT,
    )

    result = split_nodes_image([node])

    expected = [
        TextNode("Before ", TextType.TEXT),
        TextNode("cat", TextType.IMAGE, "cat.png"),
        TextNode(" After", TextType.TEXT),
    ]

    self.assertListEqual(expected, result)


def test_split_multiple_links(self):
    node = TextNode(
        "[Google](google.com) and [YouTube](youtube.com)",
        TextType.TEXT,
    )

    result = split_nodes_link([node])

    expected = [
        TextNode("Google", TextType.LINK, "google.com"),
        TextNode(" and ", TextType.TEXT),
        TextNode("YouTube", TextType.LINK, "youtube.com"),
    ]

    self.assertListEqual(expected, result)


def test_split_link_without_text(self):
    node = TextNode("[Google](google.com)", TextType.TEXT)

    result = split_nodes_link([node])

    expected = [
        TextNode("Google", TextType.LINK, "google.com"),
    ]

    self.assertListEqual(expected, result)


def test_split_no_links(self):
    node = TextNode("Just normal text", TextType.TEXT)

    result = split_nodes_link([node])

    self.assertListEqual([node], result)


def test_split_link_with_text_around(self):
    node = TextNode(
        "Visit [Google](google.com) today",
        TextType.TEXT,
    )

    result = split_nodes_link([node])

    expected = [
        TextNode("Visit ", TextType.TEXT),
        TextNode("Google", TextType.LINK, "google.com"),
        TextNode(" today", TextType.TEXT),
    ]

    self.assertListEqual(expected, result)