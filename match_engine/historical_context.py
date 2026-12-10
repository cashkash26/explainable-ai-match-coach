
import csv
import gzip
from pathlib import Path
from functools import lru_cache


DATA_FILE = Path("data/processed/chase_states.csv.gz")


@lru_cache(maxsize=1)
def load_historical_states():
    """
    Load historical T20 chase situations once and cache them.
    """

    historical_states = []

    with gzip.open(DATA_FILE, "rt", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if not row.get("runs_required") or not row.get("balls_remaining"):
                continue

            state = {
                "match_id": row["match_id"],
                "date": row["date"],
                "batting_team": row["batting_team"],
                "runs_required": int(float(row["runs_required"])),
                "balls_remaining": int(float(row["balls_remaining"])),
                "wickets_remaining": 10 - int(float(row["wickets_lost_before"])),
            }

            historical_states.append(state)

    return historical_states


def find_similar_situations(
    current_runs_required,
    current_balls_remaining,
    current_wickets_remaining,
    limit=5
):
    """
    Find the closest historical match situations.
    Each historical match appears only once in the final results.
    """

    historical_states = load_historical_states()
    scored_states = []

    for state in historical_states:
        runs_difference = abs(
            state["runs_required"] - current_runs_required
        ) / 50

        balls_difference = abs(
            state["balls_remaining"] - current_balls_remaining
        ) / 30

        wickets_difference = abs(
            state["wickets_remaining"] - current_wickets_remaining
        ) / 10

        distance = (
            runs_difference
            + balls_difference
            + wickets_difference
        )

        scored_states.append((distance, state))

    best_per_match = {}

    for distance, state in scored_states:
        match_id = state["match_id"]

        if (
            match_id not in best_per_match
            or distance < best_per_match[match_id][0]
        ):
            best_per_match[match_id] = (distance, state)

    unique_matches = sorted(
        best_per_match.values(),
        key=lambda item: item[0]
    )

    return [
        {
            **state,
            "similarity_distance": round(distance, 3)
        }
        for distance, state in unique_matches[:limit]
    ]
