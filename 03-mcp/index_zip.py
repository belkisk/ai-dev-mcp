from pathlib import Path
import zipfile

from minsearch import Index


def load_markdown_docs() -> list[dict]:
    docs: list[dict] = []
    for zpath in sorted(Path(".").glob("*.zip")):
        with zipfile.ZipFile(zpath) as zf:
            for info in zf.infolist():
                name = info.filename
                if not name.lower().endswith((".md", ".mdx")):
                    continue
                rel_name = name.split("/", 1)[1] if "/" in name else name
                text = zf.read(info).decode("utf-8", errors="replace")
                docs.append({"filename": rel_name, "content": text})
    return docs


def main():
    docs = load_markdown_docs()
    print(f"Loaded {len(docs)} markdown/mdx docs from zip files.")
    if not docs:
        return

    index = Index(text_fields=["content"], keyword_fields=["filename"])
    index.fit(docs)
    print("Index built.")

    sample = search_index(index, "FastMCP")
    if sample:
        print("Sample search results (top 5):")
        for hit in sample:
            print(f" - {hit['filename']}")


def search_index(index: Index, query: str):
    """Return the top 5 most relevant documents for the query."""
    return index.search(query, num_results=5)


if __name__ == "__main__":
    main()
