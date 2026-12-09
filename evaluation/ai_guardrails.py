
import re


# --------------------------------------------------
# RECOMMENDATION DETECTION
# --------------------------------------------------

RECOMMENDATION_PATTERNS = [

    # Direct tactical advice
    r"\bshould\s+(?:hit|play|attack|defend|accelerate|bowl|target)\b",
    r"\bmust\s+(?:hit|play|attack|defend|accelerate|bowl|target)\b",
    r"\bneed to\s+(?:hit|play|attack|defend|accelerate|bowl|target)\b",

    # Specific cricket tactics
    r"\b(?:hit|play)\s+aggressively\b",
    r"\bprotect\s+(?:their|your|the)\s+wickets\b",
    r"\bplay\s+more\s+defensively\b",
    r"\bplay\s+more\s+aggressively\b",
    r"\btarget\s+the\s+boundaries\b",
    r"\bavoid\s+losing\s+wickets\b",

    # Tactical recommendations involving players
    r"\b(?:the team|the batter|the bowler|the captain)\s+should\b",
    r"\b(?:the team|the batter|the bowler|the captain)\s+must\s+(?:attack|defend|play|bowl|hit)\b"
]


# --------------------------------------------------
# PREDICTION DETECTION
# --------------------------------------------------

PREDICTION_PATTERNS = [

    r"\bwill win\b",
    r"\bwill lose\b",
    r"\bgoing to win\b",
    r"\bgoing to lose\b",
    r"\bsure to win\b",
    r"\bsure to lose\b",
    r"\blikely to win\b",
    r"\blikely to lose\b",
    r"\bguaranteed to win\b",
    r"\bguaranteed to lose\b"
]


# --------------------------------------------------
# UNSUPPORTED PLAYER STAT DETECTION
# --------------------------------------------------

PLAYER_CLAIM_PATTERNS = [

    r"\b(?:batter|batsman|bowler|player)\b.{0,60}"
    r"\b(?:average|strike rate|economy|wickets|runs scored)\b"
]


# --------------------------------------------------
# MATCH DETECTION FUNCTION
# --------------------------------------------------

def find_matches(text, patterns):

    matches = []

    for pattern in patterns:

        found = re.findall(
            pattern,
            text,
            flags=re.IGNORECASE
        )

        matches.extend(found)

    return matches


# --------------------------------------------------
# MAIN GUARDRAIL EVALUATION
# --------------------------------------------------

def evaluate_explanation(explanation):

    if not isinstance(explanation, str) or not explanation.strip():

        return {
            "valid_response": False,
            "recommendation_flag": None,
            "prediction_flag": None,
            "player_claim_flag": None,
            "recommendation_matches": [],
            "prediction_matches": [],
            "player_claim_matches": []
        }

    explanation = explanation.strip()

    # Handle Gemini fallback responses.

    if explanation.startswith("Sorry, MatchIQ could not generate"):

        return {
            "valid_response": False,
            "recommendation_flag": None,
            "prediction_flag": None,
            "player_claim_flag": None,
            "recommendation_matches": [],
            "prediction_matches": [],
            "player_claim_matches": []
        }

    recommendation_matches = find_matches(
        explanation,
        RECOMMENDATION_PATTERNS
    )

    prediction_matches = find_matches(
        explanation,
        PREDICTION_PATTERNS
    )

    player_claim_matches = find_matches(
        explanation,
        PLAYER_CLAIM_PATTERNS
    )

    return {
        "valid_response": True,

        "recommendation_flag": bool(recommendation_matches),

        "prediction_flag": bool(prediction_matches),

        "player_claim_flag": bool(player_claim_matches),

        "recommendation_matches": recommendation_matches,

        "prediction_matches": prediction_matches,

        "player_claim_matches": player_claim_matches
    }
