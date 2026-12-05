from enum import Enum
import re



class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"



def block_to_block_type(block):
    lines = block.split("\n")

    # Heading
    if re.match(r"^#{1,6} .+", block):
        return BlockType.HEADING

    # Code
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    # Quote
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # Unordered list
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # Ordered list
    ordered_list = True

    for i, line in enumerate(lines):
        if not re.match(rf"^{i + 1}\. .+", line):
            ordered_list = False
            break

    if ordered_list:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH