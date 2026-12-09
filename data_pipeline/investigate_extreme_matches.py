
import json
from pathlib import Path

DATA_FOLDER = Path("data/raw/t20s_female_json")

MATCH_IDS = [
    "1320208",
    "1494130",
    "1528319",
    "1513757",
    "1520972",
]

print("TOTAL MATCHES TO INVESTIGATE:", len(MATCH_IDS))

for match_id in MATCH_IDS:

    file_path = DATA_FOLDER / f"{match_id}.json"

    print("\n" + "=" * 60)
    print("MATCH ID:", match_id)

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    info = data.get("info", {})

    print("Date:", info.get("dates"))
    print("Teams:", info.get("teams"))
    print("Scheduled overs:", info.get("overs"))

    for index, innings in enumerate(data.get("innings", []), start=1):

        total_runs = 0
        wickets = 0
        legal_balls = 0

        for over in innings.get("overs", []):
            for delivery in over.get("deliveries", []):

                total_runs += delivery.get("runs", {}).get("total", 0)

                extras = delivery.get("extras", {})
                if "wides" not in extras and "noballs" not in extras:
                    legal_balls += 1

                for wicket in delivery.get("wickets", []):
                    if wicket.get("kind") not in [
                        "retired hurt",
                        "retired not out"
                    ]:
                        wickets += 1

        print(
            f"Innings {index}: {innings.get('team')} | "
            f"Runs: {total_runs} | "
            f"Wickets: {wickets} | "
            f"Legal balls: {legal_balls} | "
            f"Target: {innings.get('target')}"
        )

print("\nINVESTIGATION COMPLETE")
