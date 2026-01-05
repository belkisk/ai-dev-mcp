from minsearch import Index

from index_zip import load_markdown_docs, search_index


def build_index() -> Index | None:
    docs = load_markdown_docs()
    print(f"Loaded {len(docs)} markdown/mdx docs from zip files.")
    if not docs:
        print("No documents to index.")
        return None

    index = Index(text_fields=["content"], keyword_fields=["filename"])
    index.fit(docs)
    print("Index built.")
    return index


def main():
    index = build_index()
    if index is None:
        return

    query = "FastMCP"
    results = search_index(index, query)
    print(f"Top {len(results)} results for '{query}':")
    for hit in results:
        print(f"- {hit['filename']}")


if __name__ == "__main__":
    main()
