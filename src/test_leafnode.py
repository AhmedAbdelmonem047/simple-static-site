import unittest
from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")

        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_bold(self):
        node = LeafNode("b", "Bold text")

        self.assertEqual(node.to_html(), "<b>Bold text</b>")

    def test_leaf_to_html_heading(self):
        node = LeafNode("h1", "Main heading")

        self.assertEqual(node.to_html(), "<h1>Main heading</h1>")

    def test_leaf_to_html_link(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})

        self.assertEqual(
            node.to_html(), '<a href="https://www.google.com">Click me!</a>'
        )

    def test_leaf_to_html_multiple_props(self):
        node = LeafNode(
            "a", "Open link", {"href": "https://example.com", "target": "_blank"}
        )

        self.assertEqual(
            node.to_html(),
            '<a href="https://example.com" target="_blank">Open link</a>',
        )

    def test_leaf_to_html_without_tag(self):
        node = LeafNode(None, "Just text")

        self.assertEqual(node.to_html(), "Just text")

    def test_leaf_to_html_without_value(self):
        node = LeafNode("p", None)

        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_repr(self):
        node = LeafNode("p", "Hello")

        self.assertEqual(repr(node), "LeafNode(tag=p, value=Hello, props=None)")


if __name__ == "__main__":
    unittest.main()
