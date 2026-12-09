
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FOLDER = PROJECT_ROOT / "data" / "raw" / "t20s_female_json"

found = 0

for file_path in INPUT_FOLDER.glob("*.json"):

    with open(file_path, "r", encoding="utf-8") as file:
        match = json.load(file)

    innings_list = match.get("innings", [])

    if len(innings_list) < 2:
        continue

    second_innings = innings_list[1]

    if second_innings.get("super_over", False):
        continue

    target = second_innings.get("target", {})
    target_overs = target.get("overs")

    if target_overs is not None and target_overs != 20:

        print("\nMATCH ID:", file_path.stem)
        print("Match overs:", match.get("info", {}).get("overs"))
        print("Original target object:", target)
        print("Target overs value:", repr(target_overs))
        print("Target overs data type:", type(target_overs).__name__)

        found += 1

        if found == 3:
            break

print("\nExamples inspected:", found)
