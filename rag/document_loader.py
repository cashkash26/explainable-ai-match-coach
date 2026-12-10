
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_DIR = PROJECT_ROOT / "knowledge_base"


def load_documents():
    """
    Read all Markdown files inside the knowledge_base directory.

    Returns a list of dictionaries containing:
    - source: relative file path
    - title: document title
    - content: complete document text
    """

    documents = []

    markdown_files = sorted(KNOWLEDGE_BASE_DIR.rglob("*.md"))

    for file_path in markdown_files:
        content = file_path.read_text(encoding="utf-8").strip()

        if not content:
            continue

        title = file_path.stem.replace("_", " ").title()

        for line in content.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break

        relative_path = file_path.relative_to(PROJECT_ROOT)

        documents.append({
            "source": relative_path.as_posix(),
            "title": title,
            "content": content
        })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print("========== KNOWLEDGE BASE LOADER ==========")
    print(f"Documents loaded: {len(documents)}")

    for document in documents:
        print(f"\nTitle: {document['title']}")
        print(f"Source: {document['source']}")
        print(f"Characters: {len(document['content'])}")
