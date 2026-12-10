
import json
import csv
from pathlib import Path

from rag.retriever import retrieve_relevant_chunks


PROJECT_ROOT = Path(__file__).resolve().parent.parent

TEST_FILE = (
    PROJECT_ROOT / "evaluation" / "rag_test_questions.json"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "evaluation_results" / "rag_retrieval_results.csv"
)


def load_test_questions():

    with open(
        TEST_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def evaluate_retrieval():

    print("\n========== MATCHIQ RAG EVALUATION ==========\n")

    questions = load_test_questions()

    results = []

    total_questions = len(questions)
    questions_with_expected_sources = 0
    successful_retrievals = 0

    for question_data in questions:

        question_id = question_data["id"]
        category = question_data["category"]
        question = question_data["question"]

        expected_sources = set(
            question_data["expected_sources"]
        )

        print(f"\nEvaluating {question_id}: {category}")
        print(f"Question: {question}")

        retrieved_chunks = retrieve_relevant_chunks(
            question,
            top_k=5
        )

        retrieved_sources = {
            chunk["source"]
            for chunk in retrieved_chunks
        }

        matched_sources = (
            expected_sources & retrieved_sources
        )

        missing_sources = (
            expected_sources - retrieved_sources
        )

        # Out-of-scope questions are not expected
        # to have relevant source documents.
        if expected_sources:

            questions_with_expected_sources += 1

            retrieval_success = (
                len(matched_sources) > 0
            )

            if retrieval_success:
                successful_retrievals += 1

            source_coverage = (
                len(matched_sources)
                / len(expected_sources)
            )

        else:

            retrieval_success = None
            source_coverage = None

        print(
            "Retrieved sources:",
            len(retrieved_sources)
        )

        print(
            "Matched expected sources:",
            len(matched_sources)
        )

        print(
            "Missing expected sources:",
            len(missing_sources)
        )

        if expected_sources:

            print(
                "Source coverage:",
                f"{source_coverage * 100:.1f}%"
            )

        else:

            print(
                "Out-of-scope question: "
                "No expected source documents."
            )

        results.append({

            "question_id": question_id,
            "category": category,
            "question": question,

            "expected_sources": "; ".join(
                sorted(expected_sources)
            ),

            "retrieved_sources": "; ".join(
                sorted(retrieved_sources)
            ),

            "matched_sources": "; ".join(
                sorted(matched_sources)
            ),

            "missing_sources": "; ".join(
                sorted(missing_sources)
            ),

            "retrieval_success": retrieval_success,

            "source_coverage": (
                round(source_coverage, 4)
                if source_coverage is not None
                else ""
            )

        })

    # Save results.
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        fieldnames = list(results[0].keys())

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    # Calculate aggregate retrieval metrics.
    if questions_with_expected_sources:

        retrieval_accuracy = (
            successful_retrievals
            / questions_with_expected_sources
        ) * 100

        total_expected_sources = sum(
            len(question["expected_sources"])
            for question in questions
        )

        total_matched_sources = sum(
            len(result["matched_sources"].split("; "))
            if result["matched_sources"]
            else 0
            for result in results
        )

        overall_source_coverage = (
            total_matched_sources
            / total_expected_sources
        ) * 100

    else:

        retrieval_accuracy = 0
        overall_source_coverage = 0

    print("\n========== FINAL RESULTS ==========")

    print(f"Total test questions: {total_questions}")

    print(
        "Questions with expected sources:",
        questions_with_expected_sources
    )

    print(
        "Successful retrievals:",
        successful_retrievals
    )

    print(
        f"Retrieval success rate: "
        f"{retrieval_accuracy:.2f}%"
    )

    print(
        f"Overall source coverage: "
        f"{overall_source_coverage:.2f}%"
    )

    print(
        f"\nResults saved to:\n{OUTPUT_FILE}"
    )


if __name__ == "__main__":

    evaluate_retrieval()
