import re


def extract_markdown_images(text):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)


def extract_markdown_links(text):
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)


from textnode import TextNode, TextType


def _split_nodes(old_nodes, extractor, text_type, markdown_prefix):
    new_nodes = []

    for old_node in old_nodes:
        # Only split ordinary text nodes.
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        extracted_items = extractor(old_node.text)

        # No matching Markdown: preserve the original node.
        if not extracted_items:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text

        for alt_text, url in extracted_items:
            markdown = f"{markdown_prefix}[{alt_text}]({url})"

            sections = remaining_text.split(markdown, 1)

            before = sections[0]
            after = sections[1]

            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))

            new_nodes.append(TextNode(alt_text, text_type, url))

            remaining_text = after

        if remaining_text:
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")

    result = []

    for block in blocks:
        block = block.strip()

        if block:
            lines = block.split("\n")
            lines = [line.lstrip() for line in lines]
            result.append("\n".join(lines))

    return result
