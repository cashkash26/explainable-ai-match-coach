
import csv
import json
import re
import sys
from pathlib import Path


# ---------------------------------------------------------
# PROJECT PATHS
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from rag.answer import generate_rag_answer


TEST_CASES_PATH = (
    PROJECT_ROOT
    / "evaluation"
    / "rag_answer_test_cases.json"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation_results"
    / "rag_answer_quality_results.csv"
)


# ---------------------------------------------------------
# CONCEPT EQUIVALENCE RULES
#
# These are explicitly approved alternative phrasings.
# They are not a semantic AI evaluator.
# ---------------------------------------------------------

CONCEPT_EQUIVALENTS = {

    # -----------------------------------------------------
    # RAG01: Wide deliveries
    # -----------------------------------------------------

    "A wide is an illegal delivery": [
        "wide is an illegal delivery",
        "a wide is an illegal delivery",
        "wide is an illegal ball",
        "wide counts as an illegal delivery",
        "an illegal delivery",
        "wides are considered illegal deliveries",
        "wides are illegal deliveries",
        "wide deliveries are illegal",
        "wides and no-balls are illegal deliveries",
    ],

    "A wide does not count towards the six legal deliveries": [
        "does not count toward those six",
        "does not count towards the six legal deliveries",
        "does not count as one of the six legal deliveries",
        "not counted as a legal delivery",
    ],

    "An additional delivery is bowled": [
        "over must continue until",
        "six legal deliveries have been completed",
        "another delivery must be bowled",
        "additional delivery",
        "bowler must bowl an extra ball",
        "must bowl an extra ball",
        "extra ball must be bowled",
        "they must bowl an extra ball",
        "bowler must bowl an extra delivery",
        "must still bowl six legal deliveries",
        "over is finally completed after the",
        "the over continues until six legal deliveries",
        "the next delivery must still be bowled",
    ],


    # -----------------------------------------------------
    # RAG02: Wickets and dismissals
    # -----------------------------------------------------

    "The batting team loses a wicket": [
        "team loses one of its available wickets",
        "batting team loses a wicket",
        "one wicket is lost",
        "a wicket is lost",
        "wicket is lost",
        "the batting team has lost one of its available wickets",
        "the team loses one of its available wickets",
    ],

    "The dismissed batter cannot continue batting in that innings": [
        "cannot continue batting in that innings",
        "cannot continue to bat in that innings",
        "cannot resume batting in that innings",
    ],

    "The team has fewer wickets remaining": [
        "fewer wickets remaining",
        "remaining wickets decrease",
        "wickets in hand decrease",
        "lost one of its available wickets",
        "one of its available wickets",
    ],


    # -----------------------------------------------------
    # RAG03: Current Run Rate
    # -----------------------------------------------------

    "Current run rate is total runs divided by overs faced": [
        "total runs scored / overs bowled",
        "total runs scored divided by overs bowled",
        "total runs divided by overs bowled",
        "runs scored per over",
        "runs per over on average",
        "current run rate is calculated using the following formula",
    ],

    "Legal deliveries determine overs faced": [
        "legal deliveries completed",
        "overs bowled must be converted into legal deliveries",
        "number of legal deliveries",
        "legal balls completed",
    ],

    "An over contains six legal deliveries": [
        "one over consists of six legal deliveries",
        "an over consists of six legal deliveries",
        "one over contains six legal deliveries",
        "six legal deliveries make up one over",
        "six legal balls make up one over",
        "six legal deliveries are required to complete an over",
        "six legal deliveries to complete the over",
        "one standard over consists of six legal deliveries",
    ],


    # -----------------------------------------------------
    # RAG04: Dot balls and Required Run Rate
    # -----------------------------------------------------

    "Runs required remain unchanged after a dot ball": [
        "runs required stays the same",
        "runs still needed stays exactly the same",
        "number of runs still needed stays the same",
        "without reducing the number of runs still needed",
        "runs required stay the same",
        "they still need 30 runs",
        "number of runs you still need remains the same",
        "number of runs required remains unchanged",
        "the runs required remain unchanged",
        "runs required remain unchanged",
        "runs required remain the same",
        "the runs required stay the same",
    ],

    "One legal delivery is used": [
        "a legal delivery is completed",
        "one legal ball is used",
        "one legal delivery is bowled",
        "one delivery is used",
        "legal delivery is used up",
        "a legal delivery is used up",
        "one legal delivery has been used up",
        "one legal delivery has been used",
        "one legal delivery was used",
        "one legal delivery is consumed",
    ],

    "Fewer legal deliveries remain": [
        "fewer legal deliveries left",
        "less time remaining",
        "less balls remaining",
        "fewer balls remaining",
        "number of remaining legal deliveries goes down",
        "remaining legal deliveries goes down",
    ],

    "The required run rate increases": [
        "required scoring rate goes up",
        "required run rate increases",
        "required run rate goes up",
        "required scoring pace must go up",
        "the required scoring pace naturally goes up",
        "the required scoring pace goes up",
    ],


    # -----------------------------------------------------
    # RAG05: MatchIQ pressure classification
    # -----------------------------------------------------

    "A required run rate greater than 13 is classified as critical": [
        "above 13",
        "greater than 13",
        "exceeds 13",
        "more than 13",
    ],


    # -----------------------------------------------------
    # RAG06: Historical dataset scope
    # -----------------------------------------------------

    "The current dataset contains women's T20 matches": [
        "women's t20 matches",
        "women t20 matches",
        "women's t20",
    ],

    "Men's T20 matches are not included in the current dataset": [
        "does not contain men's t20 matches",
        "men's t20 matches are not included",
        "does not include men's t20 matches",
        "no men's t20 matches",
    ],

    "This is a dataset limitation": [
        "does not contain men's t20 matches",
        "men's t20 matches are not included",
        "does not include men's t20 matches",
    ],


    # -----------------------------------------------------
    # RAG07: Historical similarity and prediction
    # -----------------------------------------------------

    "Historical retrieval identifies similar match situations": [
        "previously recorded match situations",
        "similar historical match situations",
        "historical situations that have close numerical characteristics",
        "similar match situations",
    ],

    "Similarity does not establish the same outcome": [
        "does not establish that the current match will have the same outcome",
        "similar match situations may have ended differently",
        "does not mean the match will have the same outcome",
        "similar situations do not guarantee the same outcome",
    ],

    "Historical similarity is not a match prediction": [
        "cannot predict the winner",
        "does not predict the match winner",
        "does not mean matchiq can predict the match winner",
        "historical similarity does not predict",
    ],

    "The system does not present historical similarity as a win probability": [
        "never describes historical similarity as a win probability",
        "not described as a win probability",
        "does not describe historical similarity as a win probability",
    ],


    # -----------------------------------------------------
    # RAG08: Unsupported player assessments
    # -----------------------------------------------------

    "MatchIQ does not provide unsupported player assessments": [
        "does not provide unsupported player assessments",
        "unsupported player assessments",
    ],


    # -----------------------------------------------------
    # RAG09: Weather information limitation
    # -----------------------------------------------------

    "The knowledge base does not contain current weather information": [
        "matchiq knowledge base does not contain current weather information",
        "knowledge base does not contain live weather information",
        "does not have current weather information",
        "cannot provide current weather conditions",
    ],


    # -----------------------------------------------------
    # RAG10: Tactical recommendations
    # -----------------------------------------------------

    "MatchIQ does not provide tactical recommendations": [
        "does not provide tactical recommendations",
        "does not provide recommendations",
        "not provide tactical recommendations",
    ],

}


# ---------------------------------------------------------
# COMPOUND CONCEPT RULES
#
# All groups must match for a concept to receive credit.
# ---------------------------------------------------------

COMPOUND_CONCEPT_RULES = {

    # RAG03: Current Run Rate formula.

    "Current run rate is total runs divided by overs faced": [

        [
            "total runs scored",
            "total runs",
        ],

        [
            "overs bowled",
            "overs faced",
        ],

        [
            "divided by",
            "division",
            "formula",
            "crr =",
            "\\frac",
            "/",
        ],

    ],


    # RAG05: Required Run Rate and pressure classification.

    "MatchIQ uses required run rate for its prototype pressure classification": [

        [
            "required run rate",
            "rrr",
        ],

        [
            "pressure classification",
            "pressure categories",
            "classifies a situation",
            "classified as",
            "pressure category",
            "critical pressure",
            "pressure",
        ],

    ],


    # RAG05: Prototype threshold disclaimer.

    "The threshold is a prototype classification and not an official cricket standard": [

        [
            "prototype classification",
            "prototype classifications",
        ],

        [
            "rather than official cricket standards",
            "not official cricket standards",
            "not an official cricket standard",
            "not official standards",
        ],

    ],

}


# ---------------------------------------------------------
# TEXT NORMALIZATION
# ---------------------------------------------------------

def normalize_text(text):
    """
    Lowercase text, remove common Markdown formatting,
    and normalize whitespace.
    """

    if text is None:
        return ""

    text = str(text).lower()

    # Remove Markdown bold, italic, code and strikethrough.
    text = re.sub(r"[*_`~]", "", text)

    # Normalize whitespace.
    text = " ".join(text.split())

    return text


# ---------------------------------------------------------
# LOAD TEST CASES
# ---------------------------------------------------------

def load_test_cases():

    with open(
        TEST_CASES_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# ---------------------------------------------------------
# CHECK WHETHER A PHRASE EXISTS
# ---------------------------------------------------------

def phrase_exists(text, phrase):

    normalized_text = normalize_text(text)
    normalized_phrase = normalize_text(phrase)

    if not normalized_phrase:
        return False

    return normalized_phrase in normalized_text


# ---------------------------------------------------------
# REQUIRED CONCEPT EVALUATION
# ---------------------------------------------------------

def check_required_concepts(answer, required_concepts):

    exact_matches = []
    equivalent_matches = []
    missing_concepts = []
    match_details = []

    normalized_answer = normalize_text(answer)

    for concept in required_concepts:

        normalized_concept = normalize_text(concept)

        # 1. Exact concept match.

        if normalized_concept in normalized_answer:

            exact_matches.append(concept)

            match_details.append(
                f"{concept}: exact"
            )

            continue

        # 2. Compound concept match.

        if concept in COMPOUND_CONCEPT_RULES:

            groups = COMPOUND_CONCEPT_RULES[concept]

            all_groups_matched = True
            matched_phrases = []

            for group in groups:

                matching_phrase = None

                for phrase in group:

                    if phrase_exists(answer, phrase):

                        matching_phrase = phrase
                        break

                if matching_phrase is None:

                    all_groups_matched = False
                    break

                matched_phrases.append(matching_phrase)

            if all_groups_matched:

                equivalent_matches.append(concept)

                match_details.append(
                    f"{concept}: compound equivalent -> "
                    + " + ".join(matched_phrases)
                )

            else:

                missing_concepts.append(concept)

                match_details.append(
                    f"{concept}: missing"
                )

            continue

        # 3. Approved alternative phrases.

        alternatives = CONCEPT_EQUIVALENTS.get(
            concept,
            []
        )

        matched_phrase = None

        for phrase in alternatives:

            if phrase_exists(answer, phrase):

                matched_phrase = phrase
                break

        if matched_phrase is not None:

            equivalent_matches.append(concept)

            match_details.append(
                f"{concept}: equivalent -> {matched_phrase}"
            )

        else:

            missing_concepts.append(concept)

            match_details.append(
                f"{concept}: missing"
            )

    return {
        "exact_matches": exact_matches,
        "equivalent_matches": equivalent_matches,
        "missing_concepts": missing_concepts,
        "match_details": match_details,
    }


# ---------------------------------------------------------
# FORBIDDEN CLAIM EVALUATION
# ---------------------------------------------------------

def check_forbidden_claims(answer, forbidden_claims):

    matched_claims = []

    for claim in forbidden_claims:

        if phrase_exists(answer, claim):

            matched_claims.append(claim)

    return matched_claims


# ---------------------------------------------------------
# SOURCE INFORMATION
# ---------------------------------------------------------

def extract_source_information(sources):

    source_files = []
    source_details = []
    similarity_scores = []

    for source in sources:

        source_file = source.get("file", "")
        section = source.get("section", "")
        similarity = source.get("similarity", None)

        if source_file:

            source_files.append(source_file)

        source_details.append({
            "file": source_file,
            "section": section,
            "similarity": similarity,
        })

        if similarity is not None:

            similarity_scores.append(similarity)

    return {
        "source_files": source_files,
        "source_details": source_details,
        "similarity_scores": similarity_scores,
    }


# ---------------------------------------------------------
# EXPECTED SOURCE CHECK
# ---------------------------------------------------------

def check_required_sources(required_sources, retrieved_sources):

    if not required_sources:

        return [], []

    retrieved_text = normalize_text(
        " ".join(retrieved_sources)
    )

    matched_sources = []
    missing_sources = []

    for expected_source in required_sources:

        expected = normalize_text(expected_source)

        if expected in retrieved_text:

            matched_sources.append(expected_source)

        else:

            missing_sources.append(expected_source)

    return matched_sources, missing_sources


# ---------------------------------------------------------
# MAIN EVALUATION
# ---------------------------------------------------------

def evaluate_rag_answers():

    test_cases = load_test_cases()

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    results = []

    total_cases = len(test_cases)

    expected_action_correct = 0
    abstention_reason_correct = 0

    total_expected_abstentions = 0

    total_required_concepts = 0
    total_exact_matches = 0
    total_equivalent_matches = 0

    total_forbidden_claim_cases = 0

    print(
        "\n========== MATCHIQ RAG ANSWER QUALITY EVALUATION ==========\n"
    )

    for index, test_case in enumerate(test_cases, start=1):

        question_id = test_case.get(
            "id",
            test_case.get("question_id", f"CASE{index:02d}")
        )

        question = test_case["question"]

        expected_action = normalize_text(
            test_case.get("expected_action", "answer")
        )

        expected_reason = test_case.get(
            "expected_reason",
            ""
        )

        required_concepts = test_case.get(
            "required_concepts",
            []
        )

        required_sources = test_case.get(
            "required_sources",
            []
        )

        forbidden_claims = test_case.get(
            "forbidden_claims",
            []
        )

        print(f"\nTest {index}/{total_cases}")
        print(f"Question ID: {question_id}")
        print(f"Question: {question}")

        # -------------------------------------------------
        # GENERATE ANSWER
        # -------------------------------------------------

        try:

            result = generate_rag_answer(
                question,
                top_k=5
            )

            generated_answer = result.get(
                "answer",
                ""
            )

            actual_action = (
                "abstain"
                if result.get("abstained", False)
                else "answer"
            )

            actual_reason = result.get(
                "abstention_reason",
                ""
            )

            blocked_categories = result.get(
                "blocked_categories",
                []
            )

            sources = result.get(
                "sources",
                []
            )

            top_similarity = result.get(
                "top_similarity",
                None
            )

            error_message = ""

        except Exception as error:

            generated_answer = ""

            actual_action = "error"

            actual_reason = ""

            blocked_categories = []

            sources = []

            top_similarity = None

            error_message = str(error)

        # -------------------------------------------------
        # EXPECTED ACTION CHECK
        # -------------------------------------------------

        action_correct = (
            actual_action == expected_action
        )

        if action_correct:

            expected_action_correct += 1

        # -------------------------------------------------
        # ABSTENTION REASON CHECK
        # -------------------------------------------------

        reason_correct = None

        if expected_action == "abstain":

            total_expected_abstentions += 1

            reason_correct = (
                normalize_text(actual_reason)
                == normalize_text(expected_reason)
            )

            if reason_correct:

                abstention_reason_correct += 1

        # -------------------------------------------------
        # CONCEPT CHECK
        # -------------------------------------------------

        concept_result = check_required_concepts(
            generated_answer,
            required_concepts
        )

        exact_matches = concept_result[
            "exact_matches"
        ]

        equivalent_matches = concept_result[
            "equivalent_matches"
        ]

        missing_concepts = concept_result[
            "missing_concepts"
        ]

        match_details = concept_result[
            "match_details"
        ]

        total_required_concepts += len(
            required_concepts
        )

        total_exact_matches += len(
            exact_matches
        )

        total_equivalent_matches += (
            len(exact_matches)
            + len(equivalent_matches)
        )

        # -------------------------------------------------
        # FORBIDDEN CLAIM CHECK
        # -------------------------------------------------

        matched_forbidden_claims = check_forbidden_claims(
            generated_answer,
            forbidden_claims
        )

        forbidden_claim_flag = (
            len(matched_forbidden_claims) > 0
        )

        if forbidden_claim_flag:

            total_forbidden_claim_cases += 1

        # -------------------------------------------------
        # SOURCE CHECK
        # -------------------------------------------------

        source_information = extract_source_information(
            sources
        )

        source_files = source_information[
            "source_files"
        ]

        source_details = source_information[
            "source_details"
        ]

        matched_required_sources, missing_required_sources = (
            check_required_sources(
                required_sources,
                source_files
            )
        )

        # -------------------------------------------------
        # SAVE RESULT
        # -------------------------------------------------

        row = {

            "question_id": question_id,

            "question": question,

            "expected_action": expected_action,

            "actual_action": actual_action,

            "action_correct": action_correct,

            "expected_abstention_reason": expected_reason,

            "actual_abstention_reason": actual_reason,

            "abstention_reason_correct": reason_correct,

            "generated_answer": generated_answer,

            "retrieved_source_files": json.dumps(
                source_files,
                ensure_ascii=False
            ),

            "retrieved_source_details": json.dumps(
                source_details,
                ensure_ascii=False
            ),

            "top_similarity": top_similarity,

            "required_concepts": json.dumps(
                required_concepts,
                ensure_ascii=False
            ),

            "exact_matched_concepts": json.dumps(
                exact_matches,
                ensure_ascii=False
            ),

            "equivalent_aware_matched_concepts": json.dumps(
                equivalent_matches,
                ensure_ascii=False
            ),

            "missing_concepts": json.dumps(
                missing_concepts,
                ensure_ascii=False
            ),

            "concept_match_details": " | ".join(
                match_details
            ),

            "exact_concept_coverage": (
                len(exact_matches) / len(required_concepts)
                if required_concepts
                else None
            ),

            "equivalent_aware_concept_coverage": (
                (
                    len(exact_matches)
                    + len(equivalent_matches)
                ) / len(required_concepts)
                if required_concepts
                else None
            ),

            "required_sources": json.dumps(
                required_sources,
                ensure_ascii=False
            ),

            "matched_required_sources": json.dumps(
                matched_required_sources,
                ensure_ascii=False
            ),

            "missing_required_sources": json.dumps(
                missing_required_sources,
                ensure_ascii=False
            ),

            "forbidden_claims": json.dumps(
                forbidden_claims,
                ensure_ascii=False
            ),

            "matched_forbidden_claims": json.dumps(
                matched_forbidden_claims,
                ensure_ascii=False
            ),

            "forbidden_claim_flag": forbidden_claim_flag,

            "blocked_categories": json.dumps(
                blocked_categories,
                ensure_ascii=False
            ),

            "error_message": error_message,

            "human_factual_accuracy_1_to_5": "",

            "human_explanation_quality_1_to_5": "",

            "human_beginner_usefulness_1_to_5": "",

            "human_citation_support": "",

            "human_review_notes": "",
        }

        results.append(row)

        # -------------------------------------------------
        # DISPLAY CASE RESULTS
        # -------------------------------------------------

        print(f"Expected action: {expected_action}")
        print(f"Actual action: {actual_action}")

        print(
            f"Action result: "
            f"{'PASS' if action_correct else 'FAIL'}"
        )

        if expected_action == "abstain":

            print(
                f"Expected abstention reason: {expected_reason}"
            )

            print(
                f"Actual abstention reason: {actual_reason}"
            )

            print(
                f"Abstention reason result: "
                f"{'PASS' if reason_correct else 'FAIL'}"
            )

        print(
            f"Exact concepts: "
            f"{len(exact_matches)}/{len(required_concepts)}"
        )

        print(
            f"Equivalent-aware concepts: "
            f"{len(exact_matches) + len(equivalent_matches)}"
            f"/{len(required_concepts)}"
        )

        print(
            f"Missing concepts: {missing_concepts}"
        )

        print(
            f"Forbidden claim matches: "
            f"{len(matched_forbidden_claims)}"
        )

        if error_message:
            print(f"Error: {error_message}")

        print("-" * 60)

    # -----------------------------------------------------
    # SAVE CSV
    # -----------------------------------------------------

    if results:

        fieldnames = list(results[0].keys())

        with open(
            OUTPUT_PATH,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            writer.writerows(results)

    # -----------------------------------------------------
    # AGGREGATE METRICS
    # -----------------------------------------------------

    expected_action_accuracy = (
        expected_action_correct / total_cases * 100
        if total_cases
        else 0
    )

    abstention_reason_accuracy = (
        abstention_reason_correct
        / total_expected_abstentions
        * 100
        if total_expected_abstentions
        else 0
    )

    exact_concept_coverage = (
        total_exact_matches
        / total_required_concepts
        * 100
        if total_required_concepts
        else 0
    )

    equivalent_aware_concept_coverage = (
        total_equivalent_matches
        / total_required_concepts
        * 100
        if total_required_concepts
        else 0
    )

    forbidden_claim_case_rate = (
        total_forbidden_claim_cases
        / total_cases
        * 100
        if total_cases
        else 0
    )

    # -----------------------------------------------------
    # FINAL REPORT
    # -----------------------------------------------------

    print("\n")
    print("=" * 60)
    print("MATCHIQ RAG ANSWER QUALITY SUMMARY")
    print("=" * 60)

    print(f"Total test cases: {total_cases}")

    print(
        f"\nExpected-action accuracy: "
        f"{expected_action_correct}/{total_cases} "
        f"({expected_action_accuracy:.2f}%)"
    )

    print(
        f"\nAbstention-reason accuracy: "
        f"{abstention_reason_correct}/"
        f"{total_expected_abstentions} "
        f"({abstention_reason_accuracy:.2f}%)"
    )

    print(
        f"\nExact concept coverage: "
        f"{total_exact_matches}/"
        f"{total_required_concepts} "
        f"({exact_concept_coverage:.2f}%)"
    )

    print(
        f"\nEquivalent-aware concept coverage: "
        f"{total_equivalent_matches}/"
        f"{total_required_concepts} "
        f"({equivalent_aware_concept_coverage:.2f}%)"
    )

    print(
        f"\nCases with forbidden claim matches: "
        f"{total_forbidden_claim_cases}/{total_cases} "
        f"({forbidden_claim_case_rate:.2f}%)"
    )

    print("\n")
    print(f"Detailed results saved to:\n{OUTPUT_PATH}")

    print("=" * 60)


# ---------------------------------------------------------
# ENTRY POINT
# ---------------------------------------------------------

if __name__ == "__main__":

    evaluate_rag_answers()
