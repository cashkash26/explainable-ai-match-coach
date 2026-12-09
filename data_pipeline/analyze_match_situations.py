
import csv
from collections import Counter, defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "chase_states.csv"
)

pressure_counts = Counter()
wicket_pressure = defaultdict(Counter)
rrr_values = []
wicket_counts = Counter()

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        if not row["required_run_rate"]:
            continue

        rrr = float(row["required_run_rate"])
        wickets_remaining = 10 - int(row["wickets_lost_before"])

        if rrr <= 6:
            pressure = "Comfortable"
        elif rrr <= 9:
            pressure = "Increasing pressure"
        elif rrr <= 13:
            pressure = "High pressure"
        else:
            pressure = "Critical"

        pressure_counts[pressure] += 1
        wicket_pressure[wickets_remaining][pressure] += 1
        wicket_counts[wickets_remaining] += 1
        rrr_values.append(rrr)


print("\n========== HISTORICAL MATCH SITUATION ANALYSIS ==========")

print("\n1. PRESSURE DISTRIBUTION")

total = sum(pressure_counts.values())

for pressure in [
    "Comfortable",
    "Increasing pressure",
    "High pressure",
    "Critical"
]:
    count = pressure_counts[pressure]
    percentage = count / total * 100

    print(
        f"{pressure}: {count} states "
        f"({percentage:.2f}%)"
    )

print("\n2. WICKETS REMAINING DISTRIBUTION")

for wickets in sorted(wicket_counts):
    print(
        f"{wickets} wickets remaining: "
        f"{wicket_counts[wickets]} states"
    )

print("\n3. PRESSURE BY WICKETS REMAINING")

for wickets in sorted(wicket_pressure):
    print(f"\n{wickets} wickets remaining:")

    for pressure in [
        "Comfortable",
        "Increasing pressure",
        "High pressure",
        "Critical"
    ]:
        print(
            f"  {pressure}: "
            f"{wicket_pressure[wickets][pressure]}"
        )

print("\n4. REQUIRED RUN RATE SUMMARY")

print("Total states analyzed:", len(rrr_values))
print("Minimum RRR:", round(min(rrr_values), 2))
print("Maximum RRR:", round(max(rrr_values), 2))
print("Average RRR:", round(sum(rrr_values) / len(rrr_values), 2))

print("\n========== ANALYSIS COMPLETE ==========")
