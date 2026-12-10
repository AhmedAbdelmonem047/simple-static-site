import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):

    def test_props_to_html(self):
        node = HTMLNode(
            tag="a", props={"href": "https://www.google.com", "target": "_blank"}
        )

        expected = ' href="https://www.google.com" target="_blank"'

        self.assertEqual(node.props_to_html(), expected)

    def test_props_to_html_with_empty_dict(self):
        node = HTMLNode(tag="p", props={})

        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_with_none(self):
        node = HTMLNode(tag="p")

        self.assertEqual(node.props_to_html(), "")

    def test_constructor_defaults(self):
        node = HTMLNode()

        self.assertIsNone(node.tag)
        self.assertIsNone(node.value)
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_constructor_with_children(self):
        child = HTMLNode(tag="b", value="Hello")

        parent = HTMLNode(tag="p", children=[child])

        self.assertEqual(parent.children, [child])

    def test_to_html_raises_not_implemented(self):
        node = HTMLNode(tag="p", value="Hello")

        with self.assertRaises(NotImplementedError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()
