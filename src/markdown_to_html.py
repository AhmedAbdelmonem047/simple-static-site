from parentnode import ParentNode
from markdown_extractions import markdown_to_blocks
from text_to_textnodes import text_to_textnodes
from textnode import (
    BlockType,
    TextNode,
    TextType,
    block_to_block_type,
    text_node_to_html_node,
)


def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]


def paragraph_to_html_node(block):
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))


def heading_to_html_node(block):
    level = len(block) - len(block.lstrip("#"))
    if level < 1 or level > 6 or block[level : level + 1] != " ":
        raise ValueError(f"Invalid heading block: {block}")
    text = block[level + 1 :]
    return ParentNode(f"h{level}", text_to_children(text))


def code_to_html_node(block):
    if not block.startswith("```\n") or not block.endswith("```"):
        raise ValueError(f"Invalid code block: {block}")
    code_text = block[4:-3]
    raw_text_node = TextNode(code_text, TextType.TEXT)
    code_child = text_node_to_html_node(raw_text_node)
    code_node = ParentNode("code", [code_child])
    return ParentNode("pre", [code_node])


def quote_to_html_node(block):
    lines = block.split("\n")
    cleaned_lines = []
    for line in lines:
        if not line.startswith(">"):
            raise ValueError(f"Invalid quote block: {block}")
        stripped = line[1:]
        if stripped.startswith(" "):
            stripped = stripped[1:]
        cleaned_lines.append(stripped)
    text = " ".join(cleaned_lines)
    return ParentNode("blockquote", text_to_children(text))


def unordered_list_to_html_node(block):
    items = []
    for line in block.split("\n"):
        if not line.startswith("- "):
            raise ValueError(f"Invalid unordered list item: {line}")
        text = line[2:]
        items.append(ParentNode("li", text_to_children(text)))
    return ParentNode("ul", items)


def ordered_list_to_html_node(block):
    items = []
    for i, line in enumerate(block.split("\n"), start=1):
        prefix = f"{i}. "
        if not line.startswith(prefix):
            raise ValueError(f"Invalid ordered list item: {line}")
        text = line[len(prefix) :]
        items.append(ParentNode("li", text_to_children(text)))
    return ParentNode("ol", items)


def block_to_html_node(block):
    block_type = block_to_block_type(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_to_html_node(block)
    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)
    if block_type == BlockType.UNORDERED_LIST:
        return unordered_list_to_html_node(block)
    if block_type == BlockType.ORDERED_LIST:
        return ordered_list_to_html_node(block)
    raise ValueError(f"Unsupported block type: {block_type}")


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = [block_to_html_node(block) for block in blocks]
    return ParentNode("div", children)
