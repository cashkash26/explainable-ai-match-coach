
import re


def split_long_text(text, max_size):
    """Split unusually long paragraphs into smaller pieces."""

    words = text.split()
    pieces = []
    current_piece = []
    current_length = 0

    for word in words:
        added_length = len(word) + 1

        if current_length + added_length > max_size and current_piece:
            pieces.append(" ".join(current_piece))
            current_piece = []
            current_length = 0

        current_piece.append(word)
        current_length += added_length

    if current_piece:
        pieces.append(" ".join(current_piece))

    return pieces


def is_section_heading(line):
    """Recognise Markdown and numbered section headings."""

    line = line.strip()

    markdown_heading = re.match(r"^#{1,6}\s+", line)
    numbered_heading = re.match(r"^\d+[\.)]\s+.{3,}$", line)

    return bool(markdown_heading or numbered_heading)


def chunk_documents(documents, chunk_size=1200, overlap=150):
    """
    Divide documents into meaningful chunks.

    Preserve document source and section information.
    Never carry overlap across section boundaries.
    """

    all_chunks = []

    for document in documents:

        lines = document["content"].splitlines()

        current_section = document["title"]
        current_paragraphs = []
        current_length = 0
        chunk_index = 0

        def save_chunk():
            nonlocal chunk_index

            if not current_paragraphs:
                return

            chunk_text = "\n\n".join(current_paragraphs).strip()

            if chunk_text:
                all_chunks.append({
                    "chunk_id": (
                        f"{document['source']}::{chunk_index}"
                    ),
                    "source": document["source"],
                    "title": document["title"],
                    "section": current_section,
                    "chunk_index": chunk_index,
                    "text": chunk_text
                })

                chunk_index += 1

        def reset_chunk_with_overlap():
            nonlocal current_paragraphs, current_length

            previous_text = "\n\n".join(current_paragraphs)

            # Carry only a small overlap within the same section.
            overlap_text = (
                previous_text[-overlap:]
                if len(previous_text) > overlap
                else previous_text
            )

            current_paragraphs = (
                [overlap_text] if overlap_text else []
            )

            current_length = len(overlap_text)

        paragraphs = []
        current_lines = []

        for line in lines:

            if is_section_heading(line):

                if current_lines:
                    paragraphs.append("\n".join(current_lines).strip())
                    current_lines = []

                paragraphs.append(line.strip())

            elif line.strip():
                current_lines.append(line.strip())

            elif current_lines:
                paragraphs.append("\n".join(current_lines).strip())
                current_lines = []

        if current_lines:
            paragraphs.append("\n".join(current_lines).strip())

        for paragraph in paragraphs:

            if is_section_heading(paragraph):

                # Save the previous section without carrying overlap.
                save_chunk()

                current_paragraphs = []
                current_length = 0

                current_section = re.sub(
                    r"^#{1,6}\s+",
                    "",
                    paragraph
                ).strip()

                continue

            if not paragraph:
                continue

            if len(paragraph) > chunk_size:
                pieces = split_long_text(paragraph, chunk_size)
            else:
                pieces = [paragraph]

            for piece in pieces:

                added_length = len(piece) + 2

                if (
                    current_length + added_length > chunk_size
                    and current_paragraphs
                ):
                    save_chunk()
                    reset_chunk_with_overlap()

                current_paragraphs.append(piece)
                current_length += added_length

        save_chunk()

    return all_chunks


if __name__ == "__main__":
    from rag.document_loader import load_documents

    documents = load_documents()
    chunks = chunk_documents(documents)

    print("========== DOCUMENT CHUNKING ==========")
    print(f"Documents loaded: {len(documents)}")
    print(f"Total chunks created: {len(chunks)}")

    for chunk in chunks[:5]:
        print("\n------------------------------")
        print(f"Chunk ID: {chunk['chunk_id']}")
        print(f"Source: {chunk['source']}")
        print(f"Section: {chunk['section']}")
        print(f"Characters: {len(chunk['text'])}")
        print(f"Preview: {chunk['text'][:200]}")
