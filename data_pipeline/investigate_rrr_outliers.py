
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "chase_states.csv"
)

rrr_values = []
highest_states = []
zero_rrr = 0
zero_balls = 0

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        if not row["required_run_rate"]:
            continue

        rrr = float(row["required_run_rate"])
        balls = int(row["balls_remaining"])

        rrr_values.append(rrr)

        if rrr == 0:
            zero_rrr += 1

        if balls == 0:
            zero_balls += 1

        highest_states.append((rrr, row))

rrr_values.sort()
highest_states.sort(key=lambda item: item[0], reverse=True)

def percentile(values, p):
    index = round((len(values) - 1) * p)
    return values[index]

print("\n========== RRR OUTLIER INVESTIGATION ==========")

print("Total states:", len(rrr_values))
print("Zero RRR states:", zero_rrr)
print("Zero balls remaining:", zero_balls)

print("\nRRR DISTRIBUTION")
print("Median:", round(percentile(rrr_values, 0.50), 2))
print("75th percentile:", round(percentile(rrr_values, 0.75), 2))
print("90th percentile:", round(percentile(rrr_values, 0.90), 2))
print("95th percentile:", round(percentile(rrr_values, 0.95), 2))
print("99th percentile:", round(percentile(rrr_values, 0.99), 2))

print("\nTOP 10 HIGHEST RRR STATES")

for rrr, row in highest_states[:10]:

    print("\nMatch ID:", row["match_id"])
    print("Date:", row["date"])
    print("Batting team:", row["batting_team"])
    print("Target:", row["target_runs"])
    print("Runs scored:", row["runs_before"])
    print("Runs required:", row["runs_required"])
    print("Balls remaining:", row["balls_remaining"])
    print("Wickets lost:", row["wickets_lost_before"])
    print("Legal balls bowled:", row["legal_balls_before"])
    print("Required run rate:", rrr)

print("\n========== INVESTIGATION COMPLETE ==========")
