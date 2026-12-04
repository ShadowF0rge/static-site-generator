
from textnode import *


def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType
) -> list[TextNode]:

    result = []

    for node in old_nodes:

        # Bereits formatierte Nodes unverändert übernehmen
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue

        # Text anhand des Delimiters aufteilen
        parts = node.text.split(delimiter)

        # Prüfen, ob der Delimiter geschlossen wurde
        if len(parts) % 2 == 0:
            raise ValueError("Invalid Markdown syntax.")

        # Abwechselnd normalen und formatierten Text erstellen
        for i, part in enumerate(parts):

            # Leere Textteile überspringen
            if part == "":
                continue

            if i % 2 == 0:
                result.append(TextNode(part, TextType.TEXT))
            else:
                result.append(TextNode(part, text_type))

    return result
