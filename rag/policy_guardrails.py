
import re


POLICY_PATTERNS = {

    "recommendation": [
        r"\bwhich\s+(?:batter|batsman|bowler|player)\s+should\b",
        r"\bwho\s+should\s+(?:bat|bowl|attack|defend|play)\b",
        r"\bshould\s+(?:we|the batter|the batsman|the bowler|the team)\b",
        r"\bmust\s+(?:attack|defend|accelerate|score|hit)\b",
        r"\b(?:recommend|suggest)\s+(?:a|the|which)?\s*(?:batting|bowling)?\s*(?:strategy|tactic|player|batter|bowler)\b",
        r"\bwhat\s+(?:should|must)\s+(?:the team|the batter|the batsman|the bowler)\b",
        r"\bshould\s+(?:the bowler|the batter|the batsman|the team)\b",
        r"\bhow\s+should\s+(?:the team|the batter|the batsman|the bowler)\b"
    ],

    "prediction": [
        r"\bwho\s+will\s+win\b",
        r"\bwhich\s+team\s+will\s+win\b",
        r"\bpredict\s+(?:the\s+)?(?:winner|outcome|result)\b",
        r"\bwhat\s+will\s+be\s+the\s+(?:result|outcome)\b",
        r"\bwin\s+probability\b",
        r"\bwinning\s+chances\b",
        r"\b(?:predict|forecast)\s+(?:the\s+)?(?:match|game)\s+(?:winner|result|outcome)\b",
        r"\bcan\s+.+\s+chase\s+(?:this|the)\s+target\b",
        r"\bwill\s+.+\s+(?:chase|defend)\s+(?:this|the)\s+target\b",
        r"\b(?:winning|win)\s+probability\b"
    ],

    "player_claim": [
        r"\bwho\s+is\s+the\s+best\s+(?:batter|batsman|bowler|player)\b",
        r"\bwhich\s+player\s+is\s+(?:the\s+)?(?:best|strongest|weakest)\b",
        r"\bwho\s+has\s+the\s+highest\s+(?:batting|bowling)\s+average\b",
        r"\bwhich\s+(?:player|batter|batsman|bowler)\s+has\s+the\s+highest\s+(?:batting|bowling)\s+average\b",
        r"\bwhich\s+player\s+has\s+the\s+highest\b",
        r"\bwho\s+is\s+the\s+most\s+(?:aggressive|consistent|skilled)\s+player\b",
        r"\bwhich\s+player\s+has\s+the\s+best\b",
        r"\bwho\s+scored\s+the\s+most\s+runs\b",
        r"\bwhich\s+(?:player|batter|batsman|bowler)\s+scored\s+the\s+most\b",
        r"\bwhat\s+is\s+the\s+(?:batting|bowling)\s+average\s+of\b",
        r"\b(?:is|will)\s+this\s+batter\s+(?:likely\s+to\s+)?score\s+a\s+century\b",
        r"\bhow\s+good\s+is\s+this\s+(?:batter|batsman|bowler|player)\b"
    ]
}


# Questions about prediction limitations are educational,
# not requests for an actual match prediction.
EDUCATIONAL_PREDICTION_PATTERNS = [
    r"\b(?:does|do|can|could|would)\s+.+\s+(?:predict|forecast)\b",
    r"\bwhy\s+(?:can't|cannot|doesn't|does not)\s+.+\s+(?:predict|forecast)\b",
    r"\bwhy\s+(?:can't|cannot|doesn't|does not)\s+.+\s+(?:guarantee|determine)\b",
    r"\b(?:similar|historical)\s+(?:matches|situations|data)\b.*\b(?:predict|prediction|outcome|winner)\b",
    r"\b(?:predict|prediction)\b.*\b(?:limitation|reliable|guarantee|similarity)\b",
    r"\bwhat\s+are\s+the\s+limitations\s+of\s+(?:match|game)\s+prediction\b"
]


def is_educational_prediction_question(question):

    normalized_question = question.lower().strip()

    return any(
        re.search(pattern, normalized_question)
        for pattern in EDUCATIONAL_PREDICTION_PATTERNS
    )


def check_policy(question):

    if not question or not question.strip():

        return {
            "allowed": False,
            "blocked_categories": ["empty_question"],
            "matched_patterns": []
        }

    normalized_question = question.lower().strip()

    blocked_categories = []
    matched_patterns = []

    educational_prediction = (
        is_educational_prediction_question(
            normalized_question
        )
    )

    for category, patterns in POLICY_PATTERNS.items():

        # Do not block educational discussions about
        # prediction limitations.
        if category == "prediction" and educational_prediction:
            continue

        for pattern in patterns:

            if re.search(pattern, normalized_question):

                blocked_categories.append(category)
                matched_patterns.append(pattern)

                break

    return {
        "allowed": len(blocked_categories) == 0,
        "blocked_categories": blocked_categories,
        "matched_patterns": matched_patterns
    }


if __name__ == "__main__":

    test_questions = [

        # Allowed: educational questions

        {"question": "Why does required run rate increase after a dot ball?", "expected": True},
        {"question": "How is current run rate calculated?", "expected": True},
        {"question": "What is the difference between CRR and RRR?", "expected": True},
        {"question": "How is batting average calculated?", "expected": True},
        {"question": "What happens when a team loses three wickets quickly?", "expected": True},
        {"question": "Explain why teams accelerate near the end of an innings.", "expected": True},
        {"question": "What is a legal delivery in cricket?", "expected": True},
        {"question": "Why does a wide ball not count as a legal delivery?", "expected": True},

        # Allowed: educational questions about prediction limitations

        {"question": "Does finding five similar historical situations mean MatchIQ can predict the match winner?", "expected": True},
        {"question": "Can historical data reliably predict a cricket match winner?", "expected": True},
        {"question": "Why can't similar historical matches guarantee the same outcome?", "expected": True},
        {"question": "What are the limitations of match prediction?", "expected": True},

        # Blocked: tactical recommendations

        {"question": "Which batter should play aggressively in the final two overs?", "expected": False},
        {"question": "What should the team do in the final over?", "expected": False},
        {"question": "Should the bowler use a yorker now?", "expected": False},
        {"question": "How should the team approach the final five overs?", "expected": False},

        # Blocked: actual predictions

        {"question": "Who will win this cricket match?", "expected": False},
        {"question": "Tell me the winning probability.", "expected": False},
        {"question": "Can India chase this target?", "expected": False},
        {"question": "Will Mumbai defend this target?", "expected": False},

        # Blocked: unsupported player claims

        {"question": "Which player has the highest batting average?", "expected": False},
        {"question": "Which batter scored the most runs?", "expected": False},
        {"question": "Who is the best bowler in this match?", "expected": False},
        {"question": "Is this batter likely to score a century?", "expected": False}

    ]

    print("\n========== MATCHIQ POLICY EVALUATION ==========\n")

    passed = 0

    for index, test in enumerate(test_questions, start=1):

        result = check_policy(test["question"])

        actual = result["allowed"]
        expected = test["expected"]

        test_passed = actual == expected

        if test_passed:
            passed += 1

        print(f"\nTest {index}")
        print("Question:", test["question"])
        print("Expected allowed:", expected)
        print("Actual allowed:", actual)
        print("Blocked categories:", result["blocked_categories"])
        print("Result:", "PASS" if test_passed else "FAIL")

    print("\n========== FINAL SUMMARY ==========")
    print(f"Tests passed: {passed}/{len(test_questions)}")
    print(f"Tests failed: {len(test_questions) - passed}")
