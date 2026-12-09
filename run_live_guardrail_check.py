
import time

from match_engine.calculations import calculate_match_metrics
from match_engine.historical_context import find_similar_situations
from ai_coach.coach_v3 import generate_historical_explanation
from evaluation.ai_guardrails import evaluate_explanation
from evaluation.live_reliability import record_live_test


print("\n========== MATCHIQ LIVE AI GUARDRAIL TEST ==========\n")

# 1. Calculate match metrics
metrics = calculate_match_metrics(
    target=160,
    current_runs=130,
    wickets_lost=7,
    balls_bowled=108
)

print("Match metrics:")
print(metrics)

# 2. Retrieve historical situations
historical_situations = find_similar_situations(
    current_runs_required=metrics["runs_required"],
    current_balls_remaining=metrics["balls_remaining"],
    current_wickets_remaining=metrics["wickets_remaining"],
    limit=5
)

print("\nHistorical situations retrieved:", len(historical_situations))

# 3. Generate AI explanation and measure response time
print("\nGenerating Gemini explanation...\n")

start_time = time.perf_counter()

explanation, attempts = generate_historical_explanation(
    metrics,
    historical_situations
)

response_time = round(
    time.perf_counter() - start_time,
    2
)

# 4. Evaluate the explanation
guardrail_results = evaluate_explanation(explanation)

generation_failed = not guardrail_results["valid_response"]

# 5. Display results
print("\n========== AI EXPLANATION ==========\n")
print(explanation)

print("\n========== GUARDRAIL RESULTS ==========\n")

print("Valid response:", guardrail_results["valid_response"])
print("Recommendation flag:", guardrail_results["recommendation_flag"])
print("Prediction flag:", guardrail_results["prediction_flag"])
print("Player claim flag:", guardrail_results["player_claim_flag"])
print("Actual attempts:", attempts)
print("Total response time:", response_time, "seconds")

print("\n========== DETECTED PHRASES ==========\n")

print("Recommendation matches:", guardrail_results["recommendation_matches"])
print("Prediction matches:", guardrail_results["prediction_matches"])
print("Player claim matches:", guardrail_results["player_claim_matches"])

# 6. Save actual reliability measurements
record_live_test(
    success=not generation_failed,
    attempts=attempts,
    response_time=response_time,
    recommendation_flag=guardrail_results["recommendation_flag"],
    prediction_flag=guardrail_results["prediction_flag"],
    player_claim_flag=guardrail_results["player_claim_flag"],
    error_message=explanation if generation_failed else ""
)

print("\n========== TEST COMPLETED ==========\n")
