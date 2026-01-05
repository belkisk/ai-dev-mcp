"""
Simple manual test for fetch_page_markdown.

Run with: uv run test.py
"""

from main import fetch_page_markdown


def main():
    url = "https://datatalks.club"
    content = fetch_page_markdown(url)
    print(f"Fetched markdown for {url}:\n")
    print(content[:2000])  # print first part to avoid huge output


if __name__ == "__main__":
    main()
