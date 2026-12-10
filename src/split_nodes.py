from markdown_extractions import _split_nodes, extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:

    new_nodes = []

    for old_node in old_nodes:

        # Only split plain text nodes.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        # Split the text using the delimiter.
        sections = old_node.text.split(delimiter)

        # A delimiter must appear in pairs.
        if len(sections) % 2 == 0:
            raise ValueError(
                f"Invalid Markdown syntax: unmatched delimiter {delimiter}"
            )

        # Alternate between normal text and formatted text.
        for i, section in enumerate(sections):

            if section == "":
                continue

            if i % 2 == 0:
                new_nodes.append(TextNode(section, TextType.TEXT))
            else:
                new_nodes.append(TextNode(section, text_type))

    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes(
        old_nodes,
        extract_markdown_images,
        TextType.IMAGE,
        "!",
    )


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes(
        old_nodes,
        extract_markdown_links,
        TextType.LINK,
        "",
    )
