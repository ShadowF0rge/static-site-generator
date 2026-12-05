
import unittest

from markdown_to_html import markdown_to_html_node


class TestMarkdownToHTML(unittest.TestCase):

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>",
        )

    def test_heading(self):
        md = "# Hello World"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h1>Hello World</h1></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n"
            "</code></pre></div>",
        )

    def test_quote(self):
        md = """
> First quote
> Second quote
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><blockquote>First quote\nSecond quote</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- Apple
- Banana
- Orange
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ul><li>Apple</li><li>Banana</li>"
            "<li>Orange</li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. First
2. Second
3. Third
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ol><li>First</li><li>Second</li>"
            "<li>Third</li></ol></div>",
        )

    def test_image_and_link(self):
        md = "![Cat](cat.png) and [Google](google.com)"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            '<div><p><img src="cat.png" alt="Cat" /> and '
            '<a href="google.com">Google</a></p></div>',
        )

    def test_multiple_headings(self):
        md = """
# Heading 1

## Heading 2

### Heading 3
"""

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h1>Heading 1</h1><h2>Heading 2</h2>"
            "<h3>Heading 3</h3></div>",
        )
