import requests
from minsearch import Index
from fastmcp import FastMCP
from index_zip import load_markdown_docs, search_index


mcp = FastMCP("Demo 🚀")
_index: Index | None = None


def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


def fetch_page_markdown(url: str) -> str:
    """Fetch page content as markdown using r.jina.ai proxy."""
    proxy_url = f"https://r.jina.ai/{url}"
    response = requests.get(proxy_url, timeout=15)
    response.raise_for_status()
    return response.text


def _get_index() -> Index:
    """Lazily build and cache the minsearch index over zip markdown files."""
    global _index
    if _index is None:
        docs = load_markdown_docs()
        index = Index(text_fields=["content"], keyword_fields=["filename"])
        index.fit(docs)
        _index = index
    return _index


def search_docs(query: str) -> list[str]:
    """Return filenames of the top 5 documents matching the query."""
    index = _get_index()
    results = search_index(index, query)
    return [hit["filename"] for hit in results]


# Register tools while keeping underlying callables usable directly.
mcp.tool(add)
mcp.tool(fetch_page_markdown)
mcp.tool(search_docs)


if __name__ == "__main__":
    mcp.run()
