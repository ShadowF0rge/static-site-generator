
import re

from htmlnode import HTMLNode
from parentnode import ParentNode

from textnode import (
    TextNode,
    TextType,
    text_to_textnodes,
    text_node_to_html_node,
)
from markdown_to_blocks import markdown_to_blocks
from blocktype import BlockType, block_to_block_type


def text_to_children(text):
    text_nodes = text_to_textnodes(text)

    children = []

    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)

    return children


def block_to_html_node(block):
    block_type = block_to_block_type(block)

    # Heading
    if block_type == BlockType.HEADING:
        match = re.match(r"^(#{1,6}) (.+)$", block)
        level = len(match.group(1))
        text = match.group(2)

        return ParentNode(
            f"h{level}",
            text_to_children(text),
        )

    # Code
    if block_type == BlockType.CODE:
        code_text = block[4:-3]

        code_node = text_node_to_html_node(
            TextNode(code_text, TextType.CODE)
        )

        return ParentNode("pre", [code_node])

    # Quote
    if block_type == BlockType.QUOTE:
        lines = block.split("\n")

        quote_text = "\n".join(
            line[1:].lstrip() for line in lines
        )

        return ParentNode(
            "blockquote",
            text_to_children(quote_text),
        )

    # Unordered list
    if block_type == BlockType.UNORDERED_LIST:
        lines = block.split("\n")

        children = []

        for line in lines:
            item_text = line[2:]

            children.append(
                ParentNode("li", text_to_children(item_text))
            )

        return ParentNode("ul", children)

    # Ordered list
    if block_type == BlockType.ORDERED_LIST:
        lines = block.split("\n")

        children = []

        for line in lines:
            item_text = re.sub(r"^\d+\. ", "", line)

            children.append(
                ParentNode("li", text_to_children(item_text))
            )

        return ParentNode("ol", children)

    # Paragraph
    if block_type == BlockType.PARAGRAPH:
        text = " ".join(block.split("\n"))

        return ParentNode(
            "p",
            text_to_children(text),
        )


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)

    children = []

    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)

    return ParentNode("div", children)
