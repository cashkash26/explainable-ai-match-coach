
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "chase_states.csv"

unusual_states = []

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        if not row["required_run_rate"]:
            continue

        rrr = float(row["required_run_rate"])
        balls = int(row["balls_remaining"])

        if rrr >= 100 and balls > 6:

            unusual_states.append({
                "match_id": row["match_id"],
                "date": row["date"],
                "batting_team": row["batting_team"],
                "target": row["target_runs"],
                "runs": row["runs_before"],
                "runs_required": row["runs_required"],
                "balls_remaining": balls,
                "wickets_lost": row["wickets_lost_before"],
                "rrr": rrr
            })

unusual_states.sort(
    key=lambda x: x["rrr"],
    reverse=True
)

print("\n========== UNUSUAL EXTREME STATES ==========")

print("Total unusual states:", len(unusual_states))

for state in unusual_states:

    for key, value in state.items():
        print(f"{key}: {value}")

    print("--------------------------")

print("\n========== INVESTIGATION COMPLETE ==========")
