
import time
from pathlib import Path

from rag.document_loader import load_documents
from rag.chunker import chunk_documents
from rag.embeddings import generate_embeddings
from rag.vector_store import (
    save_vector_store,
    load_vector_store,
    VECTOR_STORE_PATH
)


BATCH_SIZE = 8
WAIT_BETWEEN_BATCHES = 10


def build_index():

    print("\n========== MATCHIQ RAG INDEX BUILDER ==========\n")

    # 1. Load documents
    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")

    if not documents:
        raise ValueError("No knowledge documents found.")

    # 2. Create chunks
    chunks = chunk_documents(documents)

    print(f"Chunks created: {len(chunks)}")

    # 3. Load previously saved embeddings if available
    if VECTOR_STORE_PATH.exists():

        indexed_chunks = load_vector_store()

        print(
            f"Previously indexed chunks: {len(indexed_chunks)}"
        )

    else:

        indexed_chunks = []

        print("Starting a fresh index.")

    # Track completed chunk IDs
    completed_ids = {
        chunk["chunk_id"]
        for chunk in indexed_chunks
    }

    remaining_chunks = [
        chunk for chunk in chunks
        if chunk["chunk_id"] not in completed_ids
    ]

    print(f"Remaining chunks: {len(remaining_chunks)}")

    if not remaining_chunks:

        print("\nAll chunks are already indexed!")
        return

    total_batches = (
        len(remaining_chunks) + BATCH_SIZE - 1
    ) // BATCH_SIZE

    # 4. Generate embeddings
    for start in range(
        0,
        len(remaining_chunks),
        BATCH_SIZE
    ):

        batch = remaining_chunks[
            start:start + BATCH_SIZE
        ]

        batch_number = (start // BATCH_SIZE) + 1

        print(
            f"\nProcessing batch {batch_number}/{total_batches} "
            f"({len(batch)} chunks)..."
        )

        texts = [
            "task: retrieval_document | content: "
            + chunk["text"]
            for chunk in batch
        ]

        embeddings = generate_embeddings(texts)

        # Attach embeddings to their original chunks
        for chunk, embedding in zip(batch, embeddings):

            indexed_chunk = {
                **chunk,
                "embedding": embedding,
                "embedding_model": "gemini-embedding-2",
                "embedding_dimensions": len(embedding)
            }

            indexed_chunks.append(indexed_chunk)

        # 5. Save after EVERY successful batch
        save_vector_store(indexed_chunks)

        print(
            f"Progress: {len(indexed_chunks)}/{len(chunks)}"
        )

        # Wait before the next batch
        if start + BATCH_SIZE < len(remaining_chunks):

            print(
                f"Waiting {WAIT_BETWEEN_BATCHES} seconds "
                "to reduce API quota pressure..."
            )

            time.sleep(WAIT_BETWEEN_BATCHES)

    print("\n========== INDEX BUILD COMPLETE ==========")
    print(f"Documents: {len(documents)}")
    print(f"Chunks: {len(chunks)}")
    print(f"Embeddings: {len(indexed_chunks)}")
    print("Embedding dimensions: 768")
    print("Status: SUCCESS")


if __name__ == "__main__":
    build_index()
