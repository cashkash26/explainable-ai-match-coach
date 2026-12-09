
import csv
from collections import defaultdict, Counter

CSV_FILE = "data/processed/ball_by_ball_states.csv"

target_by_innings = defaultdict(Counter)
super_over_by_innings = defaultdict(Counter)
super_over_matches = set()
missing_target_matches = defaultdict(set)

with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        innings = row["innings_number"]
        match_id = row["match_id"]

        if row["target_runs"] == "":
            target_by_innings[innings]["Missing target"] += 1
            missing_target_matches[innings].add(match_id)
        else:
            target_by_innings[innings]["Target available"] += 1

        if row["super_over"] == "True":
            super_over_by_innings[innings]["Super Over"] += 1
            super_over_matches.add(match_id)
        else:
            super_over_by_innings[innings]["Regular innings"] += 1


print("\n========== TARGET COVERAGE BY INNINGS ==========")

for innings in sorted(target_by_innings, key=int):
    print(f"\nInnings {innings}:")
    for category, count in target_by_innings[innings].items():
        print(f"  {category}: {count}")

print("\n========== SUPER OVER DISTRIBUTION ==========")

for innings in sorted(super_over_by_innings, key=int):
    print(f"\nInnings {innings}:")
    for category, count in super_over_by_innings[innings].items():
        print(f"  {category}: {count}")

print("\n========== MATCH-LEVEL SUMMARY ==========")
print("Matches containing Super Over rows:", len(super_over_matches))

for innings in sorted(missing_target_matches, key=int):
    print(
        f"Matches with missing targets in innings {innings}:",
        len(missing_target_matches[innings])
    )

print("\n========== INVESTIGATION COMPLETE ==========")
