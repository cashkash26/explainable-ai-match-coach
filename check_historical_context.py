
from match_engine.historical_context import find_similar_situations


# Example match situation:
# 30 runs required, 12 balls remaining, 3 wickets remaining

results = find_similar_situations(
    current_runs_required=30,
    current_balls_remaining=12,
    current_wickets_remaining=3,
    limit=5
)

print("\n========== MATCHIQ HISTORICAL CONTEXT TEST ==========")

print("Current situation:")
print("Runs required: 30")
print("Balls remaining: 12")
print("Wickets remaining: 3")

print("\n========== FIVE SIMILAR HISTORICAL SITUATIONS ==========")

for index, state in enumerate(results, start=1):

    print(f"\nHistorical match {index}")
    print("Match ID:", state["match_id"])
    print("Date:", state["date"])
    print("Batting team:", state["batting_team"])
    print("Runs required:", state["runs_required"])
    print("Balls remaining:", state["balls_remaining"])
    print("Wickets remaining:", state["wickets_remaining"])
    print("Similarity distance:", state["similarity_distance"])

print("\n========== TEST COMPLETE ==========")
