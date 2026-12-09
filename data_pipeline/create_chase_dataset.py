
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "ball_by_ball_states.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "chase_states.csv"
)

selected_rows = []
match_ids = set()
excluded_super_over_rows = 0
excluded_missing_target_rows = 0

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Keep only second innings
        if row["innings_number"] != "2":
            continue

        # Exclude Super Overs
        if row["super_over"].lower() == "true":
            excluded_super_over_rows += 1
            continue

        # Exclude missing targets
        if not row["target_runs"].strip():
            excluded_missing_target_rows += 1
            continue

        selected_rows.append(row)
        match_ids.add(row["match_id"])


if selected_rows:

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=selected_rows[0].keys()
        )

        writer.writeheader()
        writer.writerows(selected_rows)


print("\n========== CHASE DATASET CREATED ==========")

print("Eligible matches:", len(match_ids))
print("Total chase delivery states:", len(selected_rows))
print("Excluded Super Over rows:", excluded_super_over_rows)
print("Excluded missing-target rows:", excluded_missing_target_rows)

print("Output file:", OUTPUT_FILE)
