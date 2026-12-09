
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FOLDER = PROJECT_ROOT / "data" / "raw" / "t20s_female_json"

MATCH_IDS = ["1520972"]

for match_id in MATCH_IDS:

    file_path = INPUT_FOLDER / f"{match_id}.json"

    if not file_path.exists():
        print("File not found:", match_id)
        continue

    with open(file_path, "r", encoding="utf-8") as file:
        match = json.load(file)

    print("\n========== MATCH:", match_id, "==========")

    print("Teams:", match.get("info", {}).get("teams"))
    print("Outcome:", match.get("info", {}).get("outcome"))

    innings_list = match.get("innings", [])

    if len(innings_list) < 2:
        print("Second innings not available.")
        continue

    second_innings = innings_list[1]

    print("Target:", second_innings.get("target"))

    total_runs = 0

    for over in second_innings.get("overs", []):
        for delivery in over.get("deliveries", []):
            total_runs += delivery.get("runs", {}).get("total", 0)

    print("Second innings total runs:", total_runs)
    print("Number of overs recorded:", len(second_innings.get("overs", [])))

    if second_innings.get("overs"):
        print(
            "Last recorded over:",
            second_innings.get("overs", [])[-1].get("over")
        )

print("\n========== INSPECTION COMPLETE ==========")
