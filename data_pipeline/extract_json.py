
import json
import csv
from pathlib import Path


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FOLDER = (
    PROJECT_ROOT / "data" / "raw" / "t20s_female_json"
)

OUTPUT_FOLDER = PROJECT_ROOT / "data" / "processed"
OUTPUT_FILE = OUTPUT_FOLDER / "ball_by_ball_states.csv"


# Dismissals that do not count as a wicket lost
NON_WICKET_DISMISSALS = {
    "retired hurt",
    "retired not out"
}


def is_legal_delivery(delivery):
    """Wides and no-balls do not count as legal balls."""

    extras = delivery.get("extras", {})

    return (
        "wides" not in extras
        and "noballs" not in extras
    )


def count_wickets(wickets):
    """Count dismissals that count as wickets lost."""

    return sum(
        1
        for wicket in wickets
        if wicket.get("kind", "").lower()
        not in NON_WICKET_DISMISSALS
    )


def extract_match_states(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        match = json.load(file)

    info = match.get("info", {})
    innings_list = match.get("innings", [])

    teams = info.get("teams", [])
    match_overs = info.get("overs", 20)

    rows = []

    for innings_number, innings in enumerate(innings_list, start=1):

        batting_team = innings.get("team", "")

        bowling_team = next(
            (team for team in teams if team != batting_team),
            ""
        )

        target_info = innings.get("target", {})

        target_runs = target_info.get("runs")
        innings_overs = target_info.get(
            "overs",
            match_overs
        )

        max_balls = int(innings_overs) * 6

        runs_before = 0
        wickets_before = 0
        legal_balls_before = 0

        for over in innings.get("overs", []):

            over_number = over.get("over", 0)

            for delivery_index, delivery in enumerate(
                over.get("deliveries", []),
                start=1
            ):

                # Capture the state BEFORE this delivery
                balls_remaining = max(
                    max_balls - legal_balls_before,
                    0
                )

                current_run_rate = (
                    runs_before / (legal_balls_before / 6)
                    if legal_balls_before > 0
                    else None
                )

                runs_required = (
                    max(target_runs - runs_before, 0)
                    if target_runs is not None
                    else None
                )

                required_run_rate = (
                    runs_required / (balls_remaining / 6)
                    if runs_required is not None
                    and balls_remaining > 0
                    else None
                )

                rows.append({
                    "match_id": file_path.stem,
                    "date": (
                        info.get("dates", [""])[0]
                        if info.get("dates")
                        else ""
                    ),
                    "season": info.get("season", ""),
                    "venue": info.get("venue", ""),
                    "team_1": teams[0] if len(teams) > 0 else "",
                    "team_2": teams[1] if len(teams) > 1 else "",
                    "innings_number": innings_number,
                    "super_over": innings.get("super_over", False),
                    "batting_team": batting_team,
                    "bowling_team": bowling_team,
                    "over_number": over_number,
                    "delivery_index": delivery_index,
                    "actual_delivery": delivery.get(
                        "actual_delivery", ""
                    ),
                    "batter": delivery.get("batter", ""),
                    "bowler": delivery.get("bowler", ""),
                    "runs_before": runs_before,
                    "wickets_lost_before": wickets_before,
                    "legal_balls_before": legal_balls_before,
                    "balls_remaining": balls_remaining,
                    "current_run_rate": current_run_rate,
                    "target_runs": target_runs,
                    "runs_required": runs_required,
                    "required_run_rate": required_run_rate,
                    "runs_this_delivery": delivery.get(
                        "runs", {}
                    ).get("total", 0),
                    "batter_runs": delivery.get(
                        "runs", {}
                    ).get("batter", 0),
                    "extras_runs": delivery.get(
                        "runs", {}
                    ).get("extras", 0),
                    "legal_delivery": is_legal_delivery(delivery),
                    "wickets_this_delivery": count_wickets(
                        delivery.get("wickets", [])
                    )
                })

                # Update the match state AFTER recording the row
                delivery_runs = delivery.get(
                    "runs", {}
                ).get("total", 0)

                runs_before += delivery_runs

                wickets_before += count_wickets(
                    delivery.get("wickets", [])
                )

                if is_legal_delivery(delivery):
                    legal_balls_before += 1

    return rows


def main():

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    json_files = list(INPUT_FOLDER.glob("*.json"))

    print("JSON files found:", len(json_files))

    all_rows = []

    for index, file_path in enumerate(json_files, start=1):

        try:
            match_rows = extract_match_states(file_path)
            all_rows.extend(match_rows)

        except Exception as error:
            print("Error processing:", file_path.name)
            print(error)

        if index % 100 == 0:
            print("Processed", index, "files")

    if not all_rows:
        print("No delivery records were extracted.")
        return

    fieldnames = list(all_rows[0].keys())

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as output_file:

        writer = csv.DictWriter(
            output_file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(all_rows)

    print("\n========== EXTRACTION COMPLETE ==========")
    print("Total delivery rows:", len(all_rows))
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
