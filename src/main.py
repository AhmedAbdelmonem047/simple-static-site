import os
import shutil
import sys
from pathlib import Path

from extract_title import extract_title
from markdown_to_html import markdown_to_html_node
from textnode import TextNode, TextType


def copy_directory_recursive(src_dir, dst_dir, clean_dest=True):
    if not os.path.exists(src_dir):
        raise FileNotFoundError(f"Source directory does not exist: {src_dir}")

    if clean_dest and os.path.exists(dst_dir):
        shutil.rmtree(dst_dir)

    if not os.path.exists(dst_dir):
        os.mkdir(dst_dir)

    for entry in os.listdir(src_dir):
        src_path = os.path.join(src_dir, entry)
        dst_path = os.path.join(dst_dir, entry)

        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} -> {dst_path}")
            shutil.copy(src_path, dst_path)
        else:
            print(f"Entering directory: {src_path} -> {dst_path}")
            copy_directory_recursive(src_path, dst_path, clean_dest=False)


def generate_page(from_path, template_path, dest_path, basepath="/"):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        markdown_content = f.read()

    with open(template_path, "r", encoding="utf-8") as f:
        template_content = f.read()

    html_content = markdown_to_html_node(markdown_content).to_html()
    title = extract_title(markdown_content)

    full_html = (
        template_content.replace("{{ Title }}", title)
        .replace("{{ Content }}", html_content)
        .replace('href="/', f'href="{basepath}')
        .replace('src="/', f'src="{basepath}')
    )

    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(full_html)


def generate_pages_recursive(
    dir_path_content, template_path, dest_dir_path, basepath="/"
):
    for entry in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, entry)
        dst_path = os.path.join(dest_dir_path, entry)

        if os.path.isfile(src_path):
            if Path(src_path).suffix == ".md":
                html_dest_path = str(Path(dst_path).with_suffix(".html"))
                generate_page(
                    src_path, template_path, html_dest_path, basepath=basepath
                )
        else:
            generate_pages_recursive(
                src_path, template_path, dst_path, basepath=basepath
            )


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    copy_directory_recursive("static", "docs", clean_dest=True)
    generate_pages_recursive("content", "template.html", "docs", basepath=basepath)
    node = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(node)


if __name__ == "__main__":
    main()
