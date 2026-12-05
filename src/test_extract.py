import unittest

from extract import *
    

class TestExtract(unittest.TestCase):

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([{"alt_text": "image", "url": "https://i.imgur.com/zjjcJKZ.png"}], matches)






    def test_extract_multiple_images(self):
        matches = extract_markdown_images(
            "![cat](cat.png) and ![dog](dog.png)"
        )
        self.assertListEqual(
            [
                {"alt_text": "cat", "url": "cat.png"},
                {"alt_text": "dog", "url": "dog.png"},
            ],
            matches,
        )

    def test_extract_no_images(self):
        matches = extract_markdown_images(
            "This text contains no images."
        )
        self.assertListEqual([], matches)

    def test_extract_image_with_url_parameters(self):
        matches = extract_markdown_images(
            "![image](https://example.com/image.png?size=large&format=png)"
        )
        self.assertListEqual(
            [{"alt_text": "image", "url": "https://example.com/image.png?size=large&format=png"}],
            matches,
        )

    def test_extract_image_with_empty_alt_text(self):
        matches = extract_markdown_images(
            "![](image.png)"
        )
        self.assertListEqual(
            [{"alt_text": "", "url": "image.png"}],
            matches,
        )