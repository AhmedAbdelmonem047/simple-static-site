import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from src.text_to_textnodes import text_to_textnodes


class TestTextNode(unittest.TestCase):

    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)

        self.assertEqual(node, node2)

    def test_eq_with_url(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")

        self.assertEqual(node, node2)

    def test_not_eq_different_text(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("World", TextType.BOLD)

        self.assertNotEqual(node, node2)

    def test_not_eq_different_text_type(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.ITALIC)

        self.assertNotEqual(node, node2)

    def test_not_eq_different_url(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("Boot.dev", TextType.LINK, "https://example.com")

        self.assertNotEqual(node, node2)

    def test_eq_when_url_is_none(self):
        node = TextNode("Hello", TextType.TEXT)
        node2 = TextNode("Hello", TextType.TEXT, None)

        self.assertEqual(node, node2)

    def test_not_eq_none_url_vs_existing_url(self):
        node = TextNode("Boot.dev", TextType.LINK)
        node2 = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")

        self.assertNotEqual(node, node2)

    def test_not_equal_to_different_object(self):
        node = TextNode("Hello", TextType.BOLD)

        self.assertNotEqual(node, "Hello")

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")

    def test_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")

    def test_code(self):
        node = TextNode("print('hello')", TextType.CODE)
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('hello')")

    def test_link(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Boot.dev")
        self.assertEqual(html_node.props, {"href": "https://www.boot.dev"})

    def test_image(self):
        node = TextNode("Boot.dev logo", TextType.IMAGE, "https://example.com/logo.png")
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "https://example.com/logo.png", "alt": "Boot.dev logo"},
        )

    def test_invalid_text_type(self):
        node = TextNode("Invalid", "invalid")

        with self.assertRaises(ValueError):
            text_node_to_html_node(node)

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word and a "
            "`code block` and an ![obi wan image]"
            "(https://i.imgur.com/fJRm4Vk.jpeg) and a "
            "[link](https://boot.dev)"
        )

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode(
                "obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"
            ),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]

        self.assertEqual(text_to_textnodes(text), expected)

    def test_text_to_textnodes_plain_text(self):
        text = "Just plain text"

        expected = [TextNode("Just plain text", TextType.TEXT)]

        self.assertEqual(text_to_textnodes(text), expected)

    def test_text_to_textnodes_multiple_bold(self):
        text = "**First** normal **Second**"

        expected = [
            TextNode("First", TextType.BOLD),
            TextNode(" normal ", TextType.TEXT),
            TextNode("Second", TextType.BOLD),
        ]

        self.assertEqual(text_to_textnodes(text), expected)

    def test_text_to_textnodes_multiple_links(self):
        text = "[Google](https://google.com) and [Boot.dev](https://boot.dev)"

        expected = [
            TextNode("Google", TextType.LINK, "https://google.com"),
            TextNode(" and ", TextType.TEXT),
            TextNode("Boot.dev", TextType.LINK, "https://boot.dev"),
        ]

        self.assertEqual(text_to_textnodes(text), expected)

    def test_text_to_textnodes_multiple_images(self):
        text = "![Cat](cat.jpg) and ![Dog](dog.jpg)"

        expected = [
            TextNode("Cat", TextType.IMAGE, "cat.jpg"),
            TextNode(" and ", TextType.TEXT),
            TextNode("Dog", TextType.IMAGE, "dog.jpg"),
        ]

        self.assertEqual(text_to_textnodes(text), expected)


if __name__ == "__main__":
    unittest.main()
