
import csv
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "chase_states.csv"

extreme_count = 0
balls_distribution = Counter()
wickets_distribution = Counter()

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        if not row["required_run_rate"]:
            continue

        rrr = float(row["required_run_rate"])

        if rrr >= 100:

            extreme_count += 1

            balls = int(row["balls_remaining"])
            wickets = int(row["wickets_lost_before"])

            balls_distribution[balls] += 1
            wickets_distribution[wickets] += 1

print("\n========== EXTREME STATE SUMMARY ==========")

print("Total states with RRR >= 100:", extreme_count)

print("\nDistribution by balls remaining:")

for balls, count in sorted(balls_distribution.items()):
    print(f"{balls} balls remaining: {count} states")

print("\nDistribution by wickets lost:")

for wickets, count in sorted(wickets_distribution.items()):
    print(f"{wickets} wickets lost: {count} states")

print("\n========== SUMMARY COMPLETE ==========")
