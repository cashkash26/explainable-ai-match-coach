
from match_engine.historical_context import find_similar_situations
from ai_coach.coach_v3 import generate_historical_explanation


# --------------------------------------------------
# CURRENT MATCH SITUATION
# --------------------------------------------------

metrics = {
    "runs_required": 30,
    "balls_remaining": 12,
    "wickets_remaining": 3,
    "required_run_rate": 15.0,
    "current_run_rate": 8.0
}


# --------------------------------------------------
# RETRIEVE SIMILAR HISTORICAL SITUATIONS
# --------------------------------------------------

historical_situations = find_similar_situations(
    current_runs_required=metrics["runs_required"],
    current_balls_remaining=metrics["balls_remaining"],
    current_wickets_remaining=metrics["wickets_remaining"],
    limit=5
)


print("\n========== MATCHIQ HISTORICAL AI COACH TEST ==========")

print("\nCurrent match situation:")
print(metrics)

print("\nHistorical situations retrieved:", len(historical_situations))


# --------------------------------------------------
# GENERATE AI EXPLANATION
# --------------------------------------------------

explanation, attempts = generate_historical_explanation(
    metrics,
    historical_situations
)


print("\n========== AI COACH EXPLANATION ==========")
print(explanation)

print("\n========== RELIABILITY INFORMATION ==========")
print("Gemini API attempts:", attempts)


print("\n========== TEST COMPLETE ==========")
