
import csv
from pathlib import Path
from datetime import datetime

OUTPUT_FILE = Path("data/live_reliability.csv")


def record_live_test(
    success,
    attempts,
    response_time,
    recommendation_flag=None,
    prediction_flag=None,
    player_claim_flag=None,
    error_message=""
):
    """
    Save one live Gemini API test to a CSV file.
    """

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    file_exists = OUTPUT_FILE.exists()

    with open(
        OUTPUT_FILE,
        "a",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "timestamp",
                "success",
                "attempts",
                "response_time_seconds",
                "recommendation_flag",
                "prediction_flag",
                "player_claim_flag",
                "error_message"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "success": success,
            "attempts": attempts,
            "response_time_seconds": response_time,
            "recommendation_flag": recommendation_flag,
            "prediction_flag": prediction_flag,
            "player_claim_flag": player_claim_flag,
            "error_message": error_message
        })

    print(f"Live reliability result saved to {OUTPUT_FILE}")
