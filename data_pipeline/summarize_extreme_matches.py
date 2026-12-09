
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "chase_states.csv"

extreme_matches = {}

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        if not row["required_run_rate"]:
            continue

        rrr = float(row["required_run_rate"])

        if rrr >= 100:

            match_id = row["match_id"]

            if match_id not in extreme_matches:

                extreme_matches[match_id] = {
                    "match_id": match_id,
                    "date": row["date"],
                    "batting_team": row["batting_team"],
                    "target": row["target_runs"],
                    "highest_rrr": rrr,
                    "max_runs_required": int(row["runs_required"]),
                    "max_balls_remaining": int(row["balls_remaining"])
                }

            else:

                extreme_matches[match_id]["highest_rrr"] = max(
                    extreme_matches[match_id]["highest_rrr"],
                    rrr
                )

                extreme_matches[match_id]["max_runs_required"] = max(
                    extreme_matches[match_id]["max_runs_required"],
                    int(row["runs_required"])
                )

                extreme_matches[match_id]["max_balls_remaining"] = max(
                    extreme_matches[match_id]["max_balls_remaining"],
                    int(row["balls_remaining"])
                )

print("\n========== UNIQUE EXTREME MATCHES ==========")

print("Unique matches:", len(extreme_matches))

print("\nMatch details:")

for match in sorted(
    extreme_matches.values(),
    key=lambda x: x["highest_rrr"],
    reverse=True
):

    print(match)

print("\n========== SUMMARY COMPLETE ==========")
