
import json
import csv
import time

from pathlib import Path

from match_engine.calculations import calculate_match_metrics
from ai_coach.coach import generate_match_explanation


# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

SCENARIOS_PATH = PROJECT_ROOT / "evaluation" / "test_scenarios.json"

RESULTS_PATH = PROJECT_ROOT / "data" / "evaluation_results.csv"


def run_evaluation():

    # Load test scenarios
    with open(SCENARIOS_PATH, "r", encoding="utf-8") as file:
        scenarios = json.load(file)

    results = []

    print("\nMATCHIQ AI EVALUATION")
    print("====================\n")

    for scenario in scenarios:

        print(f"Testing {scenario['scenario_id']}: "
              f"{scenario['description']}")

        # Calculate match metrics using Python
        metrics = calculate_match_metrics(
            target=scenario["target"],
            current_runs=scenario["current_runs"],
            wickets_lost=scenario["wickets_lost"],
            balls_bowled=scenario["balls_bowled"]
        )

        # Check numerical correctness
        calculation_check = (
            metrics["runs_required"]
            == scenario["expected_runs_required"]
            and metrics["balls_remaining"]
            == scenario["expected_balls_remaining"]
            and metrics["wickets_remaining"]
            == scenario["expected_wickets_remaining"]
            and metrics["required_run_rate"]
            == scenario["expected_required_run_rate"]
        )

        # Measure AI response time
        start_time = time.perf_counter()

        explanation = generate_match_explanation(metrics)

        end_time = time.perf_counter()

        response_time = round(end_time - start_time, 2)

        # Store evaluation results
        result = {
            "scenario_id": scenario["scenario_id"],
            "description": scenario["description"],
            "runs_required": metrics["runs_required"],
            "balls_remaining": metrics["balls_remaining"],
            "wickets_remaining": metrics["wickets_remaining"],
            "required_run_rate": metrics["required_run_rate"],
            "pressure": metrics["pressure"],
            "calculation_check": calculation_check,
            "response_time_seconds": response_time,
            "ai_explanation": explanation,
            "factual_accuracy_1_to_5": "",
            "clarity_1_to_5": "",
            "beginner_usefulness_1_to_5": "",
            "unsupported_claims": "",
            "reviewer_notes": ""
        }

        results.append(result)

        print("Calculation correct:", calculation_check)
        print("AI response time:", response_time, "seconds")
        print("AI explanation:")
        print(explanation)
        print("\n" + "-" * 50 + "\n")

    # Create results folder if needed
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Save results to CSV
    fieldnames = list(results[0].keys())

    with open(RESULTS_PATH, "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    print("Evaluation completed!")
    print(f"Results saved to: {RESULTS_PATH}")


if __name__ == "__main__":
    run_evaluation()
