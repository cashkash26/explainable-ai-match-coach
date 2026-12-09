
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "chase_states.csv"
)


extreme_states = []
threshold_counts = {
    20: 0,
    50: 0,
    100: 0,
    500: 0
}

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        if not row["required_run_rate"]:
            continue

        rrr = float(row["required_run_rate"])

        # Count every valid RRR state
        for threshold in threshold_counts:
            if rrr >= threshold:
                threshold_counts[threshold] += 1

        # Separately collect extreme states
        if rrr >= 100:
            extreme_states.append({
                "match_id": row["match_id"],
                "date": row["date"],
                "batting_team": row["batting_team"],
                "target": row["target_runs"],
                "runs": row["runs_before"],
                "runs_required": row["runs_required"],
                "balls_remaining": row["balls_remaining"],
                "wickets_lost": row["wickets_lost_before"],
                "legal_balls": row["legal_balls_before"],
                "rrr": rrr
            })

extreme_states.sort(
    key=lambda x: x["rrr"],
    reverse=True
)

print("\n========== RRR THRESHOLD ANALYSIS ==========")

for threshold, count in threshold_counts.items():
    print(f"RRR >= {threshold}: {count} states")

print("\n========== EXTREME MATCH STATE SUMMARY ==========")

print("Total states with RRR >= 100:", len(extreme_states))

print("\nTop 10 highest RRR states:\n")

for state in extreme_states[:10]:
    print(
        f"Match: {state['match_id']} | "
        f"Date: {state['date']} | "
        f"Team: {state['batting_team']}"
    )

    print(
        f"Runs required: {state['runs_required']} | "
        f"Balls remaining: {state['balls_remaining']} | "
        f"Wickets lost: {state['wickets_lost']} | "
        f"RRR: {state['rrr']}"
    )

    print("-" * 50)

print("\n========== INVESTIGATION COMPLETE ==========")
