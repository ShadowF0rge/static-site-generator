
import os
import shutil
import sys

from extract import extract_title
from markdown_to_html import markdown_to_html_node


def copy_files_recursive(source, destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)

    os.mkdir(destination)

    for item in os.listdir(source):
        source_path = os.path.join(source, item)
        destination_path = os.path.join(destination, item)

        if os.path.isfile(source_path):
            print(f"Copying: {source_path} -> {destination_path}")
            shutil.copy(source_path, destination_path)
        else:
            copy_files_recursive(source_path, destination_path)


def generate_page(from_path, template_path, dest_path, basepath):
    print(
        f"Generating page from {from_path} "
        f"to {dest_path} using {template_path}"
    )

    with open(from_path, "r", encoding="utf-8") as file:
        markdown = file.read()

    with open(template_path, "r", encoding="utf-8") as file:
        template = file.read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", html)

    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as file:
        file.write(full_html)


def generate_pages_recursive(
    dir_path_content,
    template_path,
    dest_dir_path,
    basepath
):
    for item in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content, item)

        if os.path.isfile(content_path):
            if item.endswith(".md"):
                dest_file = os.path.splitext(item)[0] + ".html"
                dest_path = os.path.join(dest_dir_path, dest_file)

                generate_page(
                    content_path,
                    template_path,
                    dest_path,
                    basepath
                )

        else:
            dest_subdir = os.path.join(dest_dir_path, item)

            generate_pages_recursive(
                content_path,
                template_path,
                dest_subdir,
                basepath
            )


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    copy_files_recursive("static", "docs")

    generate_pages_recursive(
        "content",
        "template.html",
        "docs",
        basepath
    )


if __name__ == "__main__":
    main()
