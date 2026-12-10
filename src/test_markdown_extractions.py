import unittest

from markdown_extractions import (
    extract_markdown_images,
    extract_markdown_links,
    markdown_to_blocks,
)
from split_nodes import split_nodes_image, split_nodes_link
from textnode import TextNode, TextType


class TestMarkdownExtractions(unittest.TestCase):

    def test_extract_markdown_images(self):
        text = "This is text with an " "![image](https://i.imgur.com/zjjcJKZ.png)"

        matches = extract_markdown_images(text)

        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_multiple_images(self):
        text = (
            "![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )

        matches = extract_markdown_images(text)

        self.assertListEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            matches,
        )

    def test_extract_markdown_links(self):
        text = "This is text with a link " "[to boot dev](https://www.boot.dev)"

        matches = extract_markdown_links(text)

        self.assertListEqual([("to boot dev", "https://www.boot.dev")], matches)

    def test_extract_multiple_links(self):
        text = (
            "[to boot dev](https://www.boot.dev) "
            "and [to youtube](https://www.youtube.com/@bootdotdev)"
        )

        matches = extract_markdown_links(text)

        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            matches,
        )

    def test_links_do_not_include_images(self):
        text = (
            "[regular link](https://example.com) "
            "![image](https://example.com/image.png)"
        )

        matches = extract_markdown_links(text)

        self.assertListEqual([("regular link", "https://example.com")], matches)

    def test_no_images(self):
        text = "This text contains no Markdown images."

        self.assertListEqual([], extract_markdown_images(text))

    def test_no_links(self):
        text = "This text contains no Markdown links."

        self.assertListEqual([], extract_markdown_links(text))

    # IMAGE SPLITTING TESTS

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
            " and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_image_at_start(self):
        node = TextNode("![logo](logo.png) after", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("logo", TextType.IMAGE, "logo.png"),
                TextNode(" after", TextType.TEXT),
            ],
            split_nodes_image([node]),
        )

    def test_split_image_at_end(self):
        node = TextNode("Before ![logo](logo.png)", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("Before ", TextType.TEXT),
                TextNode("logo", TextType.IMAGE, "logo.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_image_only(self):
        node = TextNode("![logo](logo.png)", TextType.TEXT)

        self.assertListEqual(
            [TextNode("logo", TextType.IMAGE, "logo.png")],
            split_nodes_image([node]),
        )

    def test_split_no_images(self):
        node = TextNode("Just ordinary text.", TextType.TEXT)

        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_preserves_non_text_image_nodes(self):
        node = TextNode("existing image", TextType.IMAGE, "old.png")

        self.assertListEqual([node], split_nodes_image([node]))

    def test_split_multiple_identical_images(self):
        node = TextNode(
            "![logo](logo.png) and ![logo](logo.png)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("logo", TextType.IMAGE, "logo.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("logo", TextType.IMAGE, "logo.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_image_does_not_create_empty_text_nodes(self):
        node = TextNode("![one](one.png)![two](two.png)", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("one", TextType.IMAGE, "one.png"),
                TextNode("two", TextType.IMAGE, "two.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_images_across_multiple_nodes(self):
        first = TextNode("![one](one.png)", TextType.TEXT)
        second = TextNode("![two](two.png)", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("one", TextType.IMAGE, "one.png"),
                TextNode("two", TextType.IMAGE, "two.png"),
            ],
            split_nodes_image([first, second]),
        )

    # LINK SPLITTING TESTS

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev)"
            " and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube",
                    TextType.LINK,
                    "https://www.youtube.com/@bootdotdev",
                ),
            ],
            split_nodes_link([node]),
        )

    def test_split_link_at_start(self):
        node = TextNode("[Boot.dev](https://www.boot.dev) after", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" after", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

    def test_split_link_at_end(self):
        node = TextNode("Visit [Boot.dev](https://www.boot.dev)", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev"),
            ],
            split_nodes_link([node]),
        )

    def test_split_link_only(self):
        node = TextNode("[Boot.dev](https://www.boot.dev)", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev"),
            ],
            split_nodes_link([node]),
        )

    def test_split_no_links(self):
        node = TextNode("Just ordinary text.", TextType.TEXT)

        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_preserves_non_text_link_nodes(self):
        node = TextNode("Existing link", TextType.LINK, "https://example.com")

        self.assertListEqual([node], split_nodes_link([node]))

    def test_split_multiple_identical_links(self):
        node = TextNode(
            "[first](https://example.com) and [second](https://example.com)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("first", TextType.LINK, "https://example.com"),
                TextNode(" and ", TextType.TEXT),
                TextNode("second", TextType.LINK, "https://example.com"),
            ],
            split_nodes_link([node]),
        )

    def test_split_link_does_not_create_empty_text_nodes(self):
        node = TextNode(
            "[one](https://one.com)[two](https://two.com)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("one", TextType.LINK, "https://one.com"),
                TextNode("two", TextType.LINK, "https://two.com"),
            ],
            split_nodes_link([node]),
        )

    def test_split_links_across_multiple_nodes(self):
        first = TextNode("[one](https://one.com)", TextType.TEXT)
        second = TextNode("[two](https://two.com)", TextType.TEXT)

        self.assertListEqual(
            [
                TextNode("one", TextType.LINK, "https://one.com"),
                TextNode("two", TextType.LINK, "https://two.com"),
            ],
            split_nodes_link([first, second]),
        )

    def test_split_links_does_not_split_images(self):
        node = TextNode(
            "![logo](logo.png) and [link](https://example.com)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("![logo](logo.png) and ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://example.com"),
            ],
            split_nodes_link([node]),
        )
        
    def test_markdown_to_blocks(self):
        md = """
    This is **bolded** paragraph

    This is another paragraph with _italic_ text and `code` here
    This is the same paragraph on a new line

    - This is a list
    - with items
    """
        blocks = markdown_to_blocks(md)

        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


    def test_markdown_to_blocks_empty_lines(self):
        md = """
    # Heading


    First paragraph



    Second paragraph

    """
        blocks = markdown_to_blocks(md)

        self.assertEqual(
            blocks,
            [
                "# Heading",
                "First paragraph",
                "Second paragraph",
            ],
        )


    def test_markdown_to_blocks_empty_string(self):
        self.assertEqual(markdown_to_blocks(""), [])


    def test_markdown_to_blocks_single_block(self):
        md = "# Just one heading"

        self.assertEqual(
            markdown_to_blocks(md),
            ["# Just one heading"],
        ) 
        
    


if __name__ == "__main__":
    unittest.main()
