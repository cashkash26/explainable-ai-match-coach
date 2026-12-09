import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FOLDER = PROJECT_ROOT / "data" / "raw" / "t20s_female_json"

missing_target_matches = []

for file_path in INPUT_FOLDER.glob("*.json"):

    with open(file_path, "r", encoding="utf-8") as file:
        match = json.load(file)

    innings_list = match.get("innings", [])

    if len(innings_list) < 2:
        continue

    second_innings = innings_list[1]
    target = second_innings.get("target", {})

    if not target or target.get("runs") is None:

        info = match.get("info", {})

        missing_target_matches.append({
            "match_id": file_path.stem,
            "date": info.get("dates", [""])[0],
            "teams": info.get("teams", []),
            "venue": info.get("venue", ""),
            "overs": info.get("overs", 20),
            "innings_count": len(innings_list),
            "second_innings_team": second_innings.get("team", ""),
            "second_innings_deliveries": sum(
                len(over.get("deliveries", []))
                for over in second_innings.get("overs", [])
            ),
            "outcome": info.get("outcome", {})
        })

print("\n========== SECOND INNINGS WITHOUT TARGET ==========")

for match in missing_target_matches:
    print("\nMatch ID:", match["match_id"])
    print("Date:", match["date"])
    print("Teams:", match["teams"])
    print("Venue:", match["venue"])
    print("Scheduled overs:", match["overs"])
    print("Number of innings:", match["innings_count"])
    print("Second innings team:", match["second_innings_team"])
    print("Recorded deliveries:", match["second_innings_deliveries"])
    print("Outcome:", match["outcome"])

print("\nTotal matches:", len(missing_target_matches))


# Inspect target overs in ordinary second innings
target_overs = {}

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

    if target and target.get("runs") is not None:
        overs = target.get("overs")
        target_overs[str(overs)] = target_overs.get(str(overs), 0) + 1

print("\n========== SECOND INNINGS TARGET OVERS ==========")

for overs, count in sorted(target_overs.items()):
    print(f"{overs} overs: {count} matches")
