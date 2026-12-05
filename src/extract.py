import re
from textnode import TextNode, TextType

def extract_markdown_images(text):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    images = []
    for match in matches:
        alt_text = match[0]
        url = match[1]
        images.append({"alt_text": alt_text, "url": url})
    return images


def extract_markdown_links(text):
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    links = []
    for match in matches:
        text = match[0]
        url = match[1]
        links.append({"text": text, "url": url})
    return links
