import json
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_core.documents import Document

# Paths
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Metadata helpers
def infer_source(path: Path) -> str:
    if "fastapi" in path.parts:
        return "fastapi"
    if "docker" in path.parts:
        return "docker"
    if "langchain" in path.parts:
        return "langchain"
    return "unknown"


def infer_url(source: str, filename: str) -> str:
    base_urls = {
        "fastapi": "https://fastapi.tiangolo.com",
        "docker": "https://docs.docker.com",
        "langchain": "https://docs.langchain.com/oss/python/langchain",
    }

    base = base_urls.get(source, "")
    slug = filename.replace(".md", "").replace("_", "/")
    return f"{base}/{slug}".rstrip("/")

# Processing logic
def process_markdown_file(path: Path, splitter: RecursiveCharacterTextSplitter) -> list[Document]:
    loader = UnstructuredMarkdownLoader(str(path))
    docs = loader.load()

    source = infer_source(path)
    url = infer_url(source, path.name)

    chunks: list[Document] = []

    for doc in docs:
        split_docs = splitter.split_documents([doc])

        for chunk in split_docs:
            chunk.metadata.update({
                "source": source,
                "file_name": path.name,
                "url": url,
                "doc_type": "markdown",
            })
            chunks.append(chunk)

    return chunks


def run():
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=512,
        chunk_overlap=50,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    all_chunks = {
        "fastapi": [],
        "docker": [],
        "langchain": [],
    }

    for md_file in RAW_DIR.rglob("*.md"):
        print(f"Processing → {md_file}")
        chunks = process_markdown_file(md_file, splitter)
        src = infer_source(md_file)
        all_chunks[src].extend(chunks)

    # Save per-source JSONL
    for source, docs in all_chunks.items():
        out_path = PROCESSED_DIR / f"{source}.jsonl"

        with open(out_path, "w", encoding="utf-8") as f:
            for doc in docs:
                f.write(json.dumps({
                    "text": doc.page_content,
                    "metadata": doc.metadata
                }) + "\n")

        print(f"✅ Saved {len(docs)} chunks → {out_path}")


if __name__ == "__main__":
    run()