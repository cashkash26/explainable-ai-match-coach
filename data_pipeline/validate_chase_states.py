
import csv
from collections import defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "chase_states.csv"
)

match_rows = defaultdict(list)

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        match_rows[row["match_id"]].append(row)


checks = {
    "runs_progression": 0,
    "wickets_progression": 0,
    "legal_balls_progression": 0,
    "runs_required": 0,
    "required_run_rate": 0,
    "current_run_rate": 0
}

errors = defaultdict(list)

for match_id, rows in match_rows.items():

    for index, row in enumerate(rows):

        runs = int(row["runs_before"])
        wickets = int(row["wickets_lost_before"])
        legal_balls = int(row["legal_balls_before"])

        target = int(row["target_runs"])
        runs_required = int(row["runs_required"])
        balls_remaining = int(row["balls_remaining"])

        # Check runs required
        expected_runs_required = max(target - runs, 0)

        if runs_required == expected_runs_required:
            checks["runs_required"] += 1
        else:
            errors["runs_required"].append(match_id)

        # Check required run rate
        if balls_remaining > 0:
            expected_rrr = (
                expected_runs_required / (balls_remaining / 6)
            )

            actual_rrr = float(row["required_run_rate"])

            if abs(actual_rrr - expected_rrr) < 0.0001:
                checks["required_run_rate"] += 1
            else:
                errors["required_run_rate"].append(match_id)

        # Check current run rate
        if legal_balls > 0:
            expected_crr = runs / (legal_balls / 6)

            actual_crr = float(row["current_run_rate"])

            if abs(actual_crr - expected_crr) < 0.0001:
                checks["current_run_rate"] += 1
            else:
                errors["current_run_rate"].append(match_id)

        # Check progression to next delivery
        if index < len(rows) - 1:

            next_row = rows[index + 1]

            expected_runs = (
                runs + int(row["runs_this_delivery"])
            )

            expected_wickets = (
                wickets + int(row["wickets_this_delivery"])
            )

            expected_balls = (
                legal_balls
                + (1 if row["legal_delivery"] == "True" else 0)
            )

            if int(next_row["runs_before"]) == expected_runs:
                checks["runs_progression"] += 1
            else:
                errors["runs_progression"].append(match_id)

            if int(next_row["wickets_lost_before"]) == expected_wickets:
                checks["wickets_progression"] += 1
            else:
                errors["wickets_progression"].append(match_id)

            if int(next_row["legal_balls_before"]) == expected_balls:
                checks["legal_balls_progression"] += 1
            else:
                errors["legal_balls_progression"].append(match_id)


print("\n========== CHASE DATASET VALIDATION ==========")

print("Total matches:", len(match_rows))
print("Total delivery states:", sum(len(r) for r in match_rows.values()))

for check, count in checks.items():
    print(f"\n{check}:")
    print("Passed:", count)
    print("Errors:", len(errors[check]))

    if errors[check]:
        print("Example match IDs:", list(set(errors[check]))[:5])

print("\n========== VALIDATION COMPLETE ==========")
