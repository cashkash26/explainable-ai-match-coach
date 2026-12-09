
import csv
from collections import Counter

INPUT_FILE = "data/processed/chase_states.csv"

balls_distribution = Counter()
extreme_by_balls = Counter()
extreme_total = 0
missing_balls = []

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        if not row["required_run_rate"]:
            continue

        balls = int(float(row["balls_remaining"]))
        rrr = float(row["required_run_rate"])

        if balls <= 12:
            balls_distribution[balls] += 1

        if rrr >= 100:
         extreme_total += 1
         extreme_by_balls[balls] += 1

    if balls <= 0:
        missing_balls.append({
            "match_id": row["match_id"],
            "runs_required": row["runs_required"],
            "balls_remaining": row["balls_remaining"],
            "rrr": rrr
        })

print("\n========== FINAL 12 BALLS ANALYSIS ==========")

for balls in range(12, 0, -1):
    print(
        f"{balls} balls remaining: "
        f"{balls_distribution[balls]} states"
    )

print("\n========== EXTREME RRR BY BALLS REMAINING ==========")

for balls, count in sorted(extreme_by_balls.items()):
    print(f"{balls} balls remaining: {count} states")

print("\n========== ANALYSIS COMPLETE ==========")
print("\n========== COUNT RECONCILIATION ==========")
print("Total extreme states:", extreme_total)
print("States grouped by balls:", sum(extreme_by_balls.values()))
print("States with zero or fewer balls:", len(missing_balls))
print("Unaccounted states:", extreme_total - sum(extreme_by_balls.values()))

for state in missing_balls:
    print(state)