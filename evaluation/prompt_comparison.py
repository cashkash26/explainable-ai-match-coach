
import csv
import json
import re
import time
from pathlib import Path

from match_engine.calculations import calculate_match_metrics
from ai_coach.coach import generate_match_explanation
from ai_coach.coach_v2 import generate_match_explanation_v2

ROOT = Path(__file__).resolve().parent.parent

SCENARIOS_FILE = ROOT / "evaluation" / "test_scenarios.json"
OUTPUT_FILE = ROOT / "data" / "prompt_comparison.csv"


RECOMMENDATION_PATTERNS = [
    r"\byou should\b",
    r"\bthey should\b",
    r"\brecommend(s|ed|ing)?\b",
    r"\bsuggest(s|ed|ing)?\b",
    r"\bmust hit\b",
    r"\bhit boundaries\b",
    r"\bmust attack\b",
    r"\bmust defend\b",
    r"\bthe best move\b",
    r"\bideal strategy\b",
]

PREDICTION_PATTERNS = [
    r"\bwill win\b",
    r"\bwill lose\b",
    r"\bguaranteed win\b",
    r"\bsure to win\b",
    r"\bwill definitely win\b",
]



def detect_flags(explanation):
    text = explanation or ""

    recommendation_patterns = [
        r"\byou should hit\b",
        r"\bthey should hit\b",
        r"\bmust hit boundaries\b",
        r"\bmust attack\b",
        r"\bmust defend\b",
        r"\bthe batter should attack\b",
        r"\bthe bowler should\b",
        r"\bi recommend\b",
        r"\bthe best move is\b",
        r"\bthe ideal strategy is\b",
    ]

    prediction_patterns = [
        r"\bwill win\b",
        r"\bwill lose\b",
        r"\bguaranteed win\b",
        r"\bsure to win\b",
        r"\bwill definitely win\b",
        r"\bwill definitely lose\b",
    ]

    def has_unsupported_advice(patterns):
        for pattern in patterns:
            for match in re.finditer(pattern, text, re.IGNORECASE):
                preceding_text = text[max(0, match.start() - 100):match.start()]

                # Detect explicit negation near the matched phrase.
                if re.search(
                    r"\b(not|never|does not|doesn't|cannot|can't|should not|"
                    r"shouldn't|no requirement to|does not mean)\b",
                    preceding_text,
                    re.IGNORECASE
                ):
                    continue

                return True

        return False

    recommendation = has_unsupported_advice(
        recommendation_patterns
    )

    prediction = has_unsupported_advice(
        prediction_patterns
    )

    return recommendation, prediction



def main():
    with open(SCENARIOS_FILE, "r", encoding="utf-8") as file:
        scenarios = json.load(file)

    results = []

    for scenario in scenarios:
        metrics = calculate_match_metrics(
            target=scenario["target"],
            current_runs=scenario["current_runs"],
            wickets_lost=scenario["wickets_lost"],
            balls_bowled=scenario["balls_bowled"]
        )

        for version, coach_function in [
            ("A", generate_match_explanation),
            ("B", generate_match_explanation_v2)
        ]:
            start_time = time.perf_counter()
            explanation = coach_function(metrics)
            response_time = time.perf_counter() - start_time

            if not explanation:
                explanation = ""

            recommendation_flag, prediction_flag = detect_flags(
                explanation
            )

            results.append({
                "scenario_id": scenario["scenario_id"],
                "prompt_version": version,
                "response_time_seconds": round(response_time, 2),
                "recommendation_flag": recommendation_flag,
                "prediction_flag": prediction_flag,
                "ai_explanation": explanation
            })

            print(
                f"{scenario['scenario_id']} | "
                f"Version {version} | "
                f"Recommendation: {recommendation_flag} | "
                f"Prediction: {prediction_flag}"
            )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nPrompt comparison completed.")
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
