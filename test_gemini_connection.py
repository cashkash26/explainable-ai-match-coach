
from match_engine.calculations import calculate_match_metrics
from ai_coach.coach import generate_match_explanation


# Create a sample cricket situation
metrics = calculate_match_metrics(
    target=160,
    current_runs=112,
    wickets_lost=5,
    balls_bowled=96
)

print("\nMatch statistics:")
print(metrics)

print("\nGenerating AI explanation...\n")

explanation = generate_match_explanation(metrics)

print("MATCHIQ AI COACH")
print("----------------")
print(explanation)
