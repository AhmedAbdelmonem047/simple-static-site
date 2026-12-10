import unittest

from parentnode import ParentNode
from leafnode import LeafNode


class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(), "<div><span><b>grandchild</b></span></div>"
        )

    def test_to_html_with_multiple_children(self):
        children = [
            LeafNode("b", "Bold text"),
            LeafNode(None, "Normal text"),
            LeafNode("i", "Italic text"),
        ]

        parent = ParentNode("p", children)

        self.assertEqual(
            parent.to_html(), "<p><b>Bold text</b>Normal text<i>Italic text</i></p>"
        )

    def test_to_html_with_no_tag(self):
        parent = ParentNode(None, [LeafNode("p", "Hello")])

        with self.assertRaises(ValueError):
            parent.to_html()

    def test_to_html_with_no_children(self):
        parent = ParentNode("div", None)

        with self.assertRaises(ValueError):
            parent.to_html()

    def test_to_html_with_empty_children(self):
        parent = ParentNode("div", [])

        self.assertEqual(parent.to_html(), "<div></div>")

    def test_to_html_with_props(self):
        child = LeafNode("span", "Hello")

        parent = ParentNode("div", [child], {"class": "container", "id": "main"})

        self.assertEqual(
            parent.to_html(),
            '<div class="container" id="main"><span>Hello</span></div>',
        )

    def test_to_html_with_nested_multiple_children(self):
        nested_children = [LeafNode("b", "Bold"), LeafNode("i", "Italic")]

        nested_parent = ParentNode("span", nested_children)

        parent = ParentNode(
            "div", [LeafNode("h1", "Title"), nested_parent, LeafNode("p", "Paragraph")]
        )

        self.assertEqual(
            parent.to_html(),
            "<div><h1>Title</h1><span><b>Bold</b><i>Italic</i></span><p>Paragraph</p></div>",
        )

    def test_repr(self):
        parent = ParentNode("div", [LeafNode("p", "Hello")])

        self.assertEqual(
            repr(parent),
            "ParentNode(tag=div, children=[LeafNode(tag=p, value=Hello, props=None)], props=None)",
        )


if __name__ == "__main__":
    unittest.main()
