
import math

from rag.embeddings import generate_embedding
from rag.vector_store import load_vector_store


def cosine_similarity(vector_a, vector_b):
    """
    Calculate cosine similarity between two vectors.
    """

    if len(vector_a) != len(vector_b):
        raise ValueError("Embedding dimensions do not match.")

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve_relevant_chunks(question, top_k=5):
    """
    Find the most relevant knowledge chunks for a question.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    # 1. Generate the question embedding.
    query_text = (
        "task: question answering | query: "
        + question.strip()
    )

    query_embedding = generate_embedding(query_text)

    # 2. Load the stored knowledge index.
    stored_chunks = load_vector_store()

    # 3. Compare the question with every stored chunk.
    scored_chunks = []

    for chunk in stored_chunks:

        similarity = cosine_similarity(
            query_embedding,
            chunk["embedding"]
        )

        scored_chunks.append({
            **chunk,
            "similarity_score": similarity
        })

    # 4. Sort from highest to lowest similarity.
    scored_chunks.sort(
        key=lambda item: item["similarity_score"],
        reverse=True
    )

    # 5. Return the top results.
    return scored_chunks[:top_k]


if __name__ == "__main__":

    question = (
        "Why does required run rate increase "
        "when a batting team plays a dot ball?"
    )

    print("\n========== MATCHIQ SEMANTIC SEARCH ==========")
    print(f"\nQuestion: {question}")

    results = retrieve_relevant_chunks(
        question,
        top_k=5
    )

    print("\n========== TOP 5 RETRIEVED CHUNKS ==========")

    for rank, result in enumerate(results, start=1):

        print(f"\n--- Result {rank} ---")
        print(f"Title: {result['title']}")
        print(f"Section: {result['section']}")
        print(f"Source: {result['source']}")
        print(
            f"Similarity: "
            f"{result['similarity_score']:.4f}"
        )
        print(f"Content:\n{result['text'][:500]}")
