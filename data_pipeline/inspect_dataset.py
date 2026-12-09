
import json
from pathlib import Path
from collections import Counter

# Locate the dataset
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "t20s_female_json"
)

files = list(DATA_DIR.glob("*.json"))

print("\n========== MATCHIQ DATASET AUDIT ==========\n")

print("Dataset folder:", DATA_DIR)
print("JSON files found:", len(files))

if not files:
    print("No JSON files found. Check your folder location.")
    raise SystemExit

valid_files = 0
invalid_files = []
total_innings = 0
total_deliveries = 0

match_types = Counter()
genders = Counter()
innings_counts = Counter()
extra_types = Counter()
wicket_types = Counter()
target_count = 0

for file_path in files:

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            match = json.load(file)

        valid_files += 1

        info = match.get("info", {})
        innings_list = match.get("innings", [])

        match_types[info.get("match_type", "Unknown")] += 1
        genders[info.get("gender", "Unknown")] += 1
        innings_counts[len(innings_list)] += 1

        for innings in innings_list:

            total_innings += 1

            if "target" in innings:
                target_count += 1

            for over in innings.get("overs", []):

                for delivery in over.get("deliveries", []):

                    total_deliveries += 1

                    extras = delivery.get("extras", {})

                    for extra_type in extras:
                        extra_types[extra_type] += 1

                    for wicket in delivery.get("wickets", []):
                        wicket_types[wicket.get("kind", "Unknown")] += 1

    except Exception as error:
        invalid_files.append((file_path.name, str(error)))


print("\n========== AUDIT RESULTS ==========\n")

print("Valid JSON files:", valid_files)
print("Invalid JSON files:", len(invalid_files))
print("Total innings:", total_innings)
print("Total recorded deliveries:", total_deliveries)

print("\nMatch types:", dict(match_types))
print("Genders:", dict(genders))
print("Innings per match:", dict(innings_counts))
print("Innings containing target information:", target_count)

print("\nExtras found:", dict(extra_types))
print("Wicket types found:", dict(wicket_types))

if invalid_files:
    print("\nFiles with errors:")
    for filename, error in invalid_files[:10]:
        print(filename, ":", error)

print("\n========== AUDIT COMPLETE ==========")
