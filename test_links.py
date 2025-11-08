import os
import re
import sys

def find_markdown_files(root_dir):
    """Finds all markdown files in a directory."""
    markdown_files = []
    for dirpath, _, filenames in os.walk(root_dir):
        for filename in filenames:
            if filename.endswith(".md"):
                markdown_files.append(os.path.join(dirpath, filename))
    return markdown_files

def extract_links(markdown_file):
    """Extracts all local links from a markdown file."""
    links = []
    with open(markdown_file, 'r', encoding='utf-8') as f:
        content = f.read()
        # Regex to find markdown links: [text](link) or ![text](link)
        # It avoids http/https links.
        for match in re.finditer(r'\[.*?\]\((?!https?:\/\/)(.*?)\)', content):
            links.append(match.group(1))
    return links

def check_links(markdown_file, links):
    """Checks if the links in a markdown file are valid."""
    broken_links = []
    base_dir = os.path.dirname(markdown_file)
    for link in links:
        # Ignore anchor links
        if link.startswith('#'):
            continue

        # Split link into path and anchor
        link_parts = link.split('#')
        link_path = link_parts[0]

        # Handle empty link path case
        if not link_path:
            continue

        absolute_path = os.path.join(base_dir, link_path)
        if not os.path.exists(absolute_path):
            broken_links.append(link)
    return broken_links

def main():
    """Main function to check for broken links in the repository."""
    root_dir = "."
    markdown_files = find_markdown_files(root_dir)
    all_broken_links = {}

    for md_file in markdown_files:
        links = extract_links(md_file)
        if links:
            broken_links = check_links(md_file, links)
            if broken_links:
                all_broken_links[md_file] = broken_links

    if all_broken_links:
        print("Broken links found:")
        for md_file, broken_links in all_broken_links.items():
            print(f"  In file: {md_file}")
            for link in broken_links:
                print(f"    - {link}")
        sys.exit(1)
    else:
        print("No broken links found.")
        sys.exit(0)

if __name__ == "__main__":
    main()
