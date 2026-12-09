
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "chase_states.csv"
)

values = []

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["required_run_rate"]:
            values.append(float(row["required_run_rate"]))

values.sort()

def percentile(data, p):
    index = round((len(data) - 1) * p)
    return data[index]

print("\n========== REQUIRED RUN RATE SUMMARY ==========")

print("Total observations:", len(values))
print("Minimum:", round(values[0], 2))
print("Median:", round(percentile(values, 0.50), 2))
print("75th percentile:", round(percentile(values, 0.75), 2))
print("90th percentile:", round(percentile(values, 0.90), 2))
print("95th percentile:", round(percentile(values, 0.95), 2))
print("99th percentile:", round(percentile(values, 0.99), 2))
print("Maximum:", round(values[-1], 2))

print("\n========== SUMMARY COMPLETE ==========")
