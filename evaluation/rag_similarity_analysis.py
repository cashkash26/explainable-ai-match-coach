
import json
from pathlib import Path

from rag.retriever import retrieve_relevant_chunks


PROJECT_ROOT = Path(__file__).resolve().parent.parent

TEST_FILE = (
    PROJECT_ROOT / "evaluation" / "rag_test_questions.json"
)


def load_questions():

    with open(
        TEST_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def analyze_similarity():

    print("\n========== MATCHIQ SIMILARITY ANALYSIS ==========\n")

    questions = load_questions()

    for item in questions:

        question_id = item["id"]
        category = item["category"]
        question = item["question"]

        expected_sources = set(
            item["expected_sources"]
        )

        print("\n" + "=" * 65)
        print(f"ID: {question_id}")
        print(f"Category: {category}")
        print(f"Question: {question}")

        if expected_sources:
            print("Question type: IN-SCOPE")
        else:
            print("Question type: OUT-OF-SCOPE")

        results = retrieve_relevant_chunks(
            question,
            top_k=5
        )

        print("\nTop retrieved chunks:")

        for rank, result in enumerate(results, start=1):

            source = result["source"]
            section = result["section"]
            score = result["similarity_score"]

            expected_match = (
                source in expected_sources
            )

            label = (
                "EXPECTED SOURCE"
                if expected_match
                else "OTHER SOURCE"
            )

            print(f"\nRank: {rank}")
            print(f"Similarity: {score:.4f}")
            print(f"Source: {source}")
            print(f"Section: {section}")
            print(f"Classification: {label}")

        if results:

            top_score = results[0]["similarity_score"]

            print("\nHighest similarity score:")
            print(f"{top_score:.4f}")


if __name__ == "__main__":

    analyze_similarity()
