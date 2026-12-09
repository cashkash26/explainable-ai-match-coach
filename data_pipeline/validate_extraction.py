
import csv
from collections import Counter

CSV_FILE = "data/processed/ball_by_ball_states.csv"

total_rows = 0
match_ids = set()
innings_counts = Counter()
legal_deliveries = 0
illegal_deliveries = 0
missing_targets = 0
negative_runs_required = 0
invalid_balls_remaining = 0
invalid_wickets = 0
super_over_rows = 0

with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_rows += 1

        match_ids.add(row["match_id"])

        innings_counts[row["innings_number"]] += 1

        if row["legal_delivery"] == "True":
            legal_deliveries += 1
        else:
            illegal_deliveries += 1

        if row["target_runs"] == "":
            missing_targets += 1

        if row["runs_required"] != "":
            if int(row["runs_required"]) < 0:
                negative_runs_required += 1

        if int(row["balls_remaining"]) < 0:
            invalid_balls_remaining += 1

        if int(row["wickets_lost_before"]) > 10:
            invalid_wickets += 1

        if row["super_over"] == "True":
            super_over_rows += 1

print("\n========== DATASET VALIDATION ==========")

print("Total rows:", total_rows)
print("Unique matches:", len(match_ids))

print("\nDelivery classification:")
print("Legal deliveries:", legal_deliveries)
print("Illegal deliveries:", illegal_deliveries)

print("\nData quality:")
print("Rows without target:", missing_targets)
print("Negative runs required:", negative_runs_required)
print("Negative balls remaining:", invalid_balls_remaining)
print("Wickets above 10:", invalid_wickets)
print("Super over rows:", super_over_rows)

print("\nRows by innings:")
for innings, count in sorted(innings_counts.items()):
    print(f"Innings {innings}: {count}")

print("\n========== VALIDATION COMPLETE ==========")
