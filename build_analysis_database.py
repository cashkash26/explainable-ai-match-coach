
import csv
import json
import sqlite3
from pathlib import Path


# ==================================================
# PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent

CHASE_CSV = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "chase_states.csv"
)

JSON_FOLDER = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "t20s_female_json"
)

DATABASE_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "matchiq_analysis.db"
)


# ==================================================
# VALIDATE INPUTS
# ==================================================

if not CHASE_CSV.exists():
    raise FileNotFoundError(
        f"Chase dataset not found: {CHASE_CSV}"
    )

if not JSON_FOLDER.exists():
    raise FileNotFoundError(
        f"JSON folder not found: {JSON_FOLDER}"
    )

DATABASE_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def quote_identifier(name):
    """Safely quote an SQLite column or table name."""
    return '"' + name.replace('"', '""') + '"'


def extract_match_outcome(json_path):
    """Extract match metadata and outcome from one JSON file."""

    with open(
        json_path,
        "r",
        encoding="utf-8"
    ) as file:
        data = json.load(file)

    info = data.get("info", {})
    outcome = info.get("outcome") or {}

    teams = info.get("teams") or []

    team_1 = teams[0] if len(teams) > 0 else None
    team_2 = teams[1] if len(teams) > 1 else None

    winner = outcome.get("winner")
    result = outcome.get("result")

    margin_details = outcome.get("by") or {}

    margin_type = None
    margin_value = None

    if margin_details:
        margin_type, margin_value = next(
            iter(margin_details.items())
        )

    if winner:
        outcome_type = "winner_declared"
    elif result:
        result_lower = str(result).strip().lower()

        if "tie" in result_lower:
            outcome_type = "tie"
        elif "no result" in result_lower:
            outcome_type = "no_result"
        else:
            outcome_type = "other_result"
    else:
        outcome_type = "unknown"

    return {
        "match_id": json_path.stem,
        "team_1": team_1,
        "team_2": team_2,
        "winner": winner,
        "outcome_type": outcome_type,
        "result_text": result,
        "margin_type": margin_type,
        "margin_value": (
            str(margin_value)
            if margin_value is not None
            else None
        ),
        "gender": info.get("gender"),
        "match_type": info.get("match_type"),
        "date": (
            str((info.get("dates") or [None])[0])
        ),
        "venue": info.get("venue")
    }


# ==================================================
# CONNECT TO SQLITE
# ==================================================

print("\n========== MATCHIQ DATABASE BUILD ==========\n")

if DATABASE_PATH.exists():
    DATABASE_PATH.unlink()

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()

cursor.execute("PRAGMA journal_mode=WAL")


# ==================================================
# CREATE CHASE STATES TABLE
# ==================================================

print("STEP 1: Importing chase-state dataset...")

with open(
    CHASE_CSV,
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    columns = reader.fieldnames

    if not columns:
        raise ValueError("The chase CSV has no columns.")

    column_definitions = ", ".join(
        f"{quote_identifier(column)} TEXT"
        for column in columns
    )

    cursor.execute(
        f"""
        CREATE TABLE chase_states (
            {column_definitions}
        )
        """
    )

    placeholders = ", ".join(
        ["?"] * len(columns)
    )

    insert_sql = (
        f"INSERT INTO chase_states "
        f"VALUES ({placeholders})"
    )

    chase_row_count = 0

    batch = []

    for row in reader:

        batch.append(
            [row.get(column) for column in columns]
        )

        if len(batch) >= 5000:
            cursor.executemany(insert_sql, batch)
            chase_row_count += len(batch)
            batch = []

    if batch:
        cursor.executemany(insert_sql, batch)
        chase_row_count += len(batch)

connection.commit()

print(
    f"Imported chase-state rows: {chase_row_count:,}"
)


# ==================================================
# CREATE MATCH OUTCOMES TABLE
# ==================================================

print("\nSTEP 2: Extracting match outcomes from JSON...")

cursor.execute(
    """
    CREATE TABLE match_outcomes (
        match_id TEXT PRIMARY KEY,
        team_1 TEXT,
        team_2 TEXT,
        winner TEXT,
        outcome_type TEXT,
        result_text TEXT,
        margin_type TEXT,
        margin_value TEXT,
        gender TEXT,
        match_type TEXT,
        date TEXT,
        venue TEXT
    )
    """
)

json_files = sorted(
    JSON_FOLDER.glob("*.json")
)

outcome_rows = []
invalid_json_files = 0

for json_path in json_files:

    try:
        outcome_data = extract_match_outcome(json_path)

        outcome_rows.append(
            (
                outcome_data["match_id"],
                outcome_data["team_1"],
                outcome_data["team_2"],
                outcome_data["winner"],
                outcome_data["outcome_type"],
                outcome_data["result_text"],
                outcome_data["margin_type"],
                outcome_data["margin_value"],
                outcome_data["gender"],
                outcome_data["match_type"],
                outcome_data["date"],
                outcome_data["venue"]
            )
        )

    except (json.JSONDecodeError, OSError, ValueError) as error:
        invalid_json_files += 1
        print(
            f"Could not process {json_path.name}: {error}"
        )

cursor.executemany(
    """
    INSERT OR REPLACE INTO match_outcomes
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    outcome_rows
)

connection.commit()

print(f"JSON files found: {len(json_files):,}")
print(f"Outcome records extracted: {len(outcome_rows):,}")
print(f"Files with processing errors: {invalid_json_files:,}")


# ==================================================
# CREATE INDEXES
# ==================================================

print("\nSTEP 3: Creating indexes...")

cursor.execute(
    "CREATE INDEX idx_chase_match_id "
    "ON chase_states(match_id)"
)

cursor.execute(
    "CREATE INDEX idx_chase_situation "
    "ON chase_states(runs_required, balls_remaining)"
)

cursor.execute(
    "CREATE INDEX idx_outcome_winner "
    "ON match_outcomes(winner)"
)

connection.commit()


# ==================================================
# VALIDATE DATABASE
# ==================================================

print("\nSTEP 4: Validating database...")

cursor.execute(
    "SELECT COUNT(*) FROM chase_states"
)
total_chase_rows = cursor.fetchone()[0]

cursor.execute(
    "SELECT COUNT(DISTINCT match_id) FROM chase_states"
)
chase_match_count = cursor.fetchone()[0]

cursor.execute(
    """
    SELECT COUNT(*)
    FROM (
        SELECT DISTINCT c.match_id
        FROM chase_states c
        INNER JOIN match_outcomes m
            ON c.match_id = m.match_id
    )
    """
)
matched_match_count = cursor.fetchone()[0]

cursor.execute(
    """
    SELECT m.outcome_type, COUNT(DISTINCT c.match_id)
    FROM chase_states c
    INNER JOIN match_outcomes m
        ON c.match_id = m.match_id
    GROUP BY m.outcome_type
    ORDER BY m.outcome_type
    """
)

outcome_counts = cursor.fetchall()

cursor.execute(
    """
    SELECT COUNT(*)
    FROM (
        SELECT match_id
        FROM chase_states
        GROUP BY match_id
        HAVING COUNT(DISTINCT batting_team) != 1
    )
    """
)

inconsistent_batting_teams = cursor.fetchone()[0]


# ==================================================
# FINAL REPORT
# ==================================================

print("\n========== DATABASE VALIDATION REPORT ==========\n")

print(f"Chase-state rows: {total_chase_rows:,}")
print(f"Unique chase matches: {chase_match_count:,}")
print(f"JSON outcome records: {len(outcome_rows):,}")

print(
    f"Chase matches matched to JSON: "
    f"{matched_match_count:,}"
)

print(
    f"Chase matches without a JSON match: "
    f"{chase_match_count - matched_match_count:,}"
)

print(
    f"Matches with inconsistent batting teams: "
    f"{inconsistent_batting_teams:,}"
)

print("\nOUTCOME DISTRIBUTION FOR CHASE MATCHES:")

for outcome_type, count in outcome_counts:
    print(f"{outcome_type}: {count:,}")

print("\nDATABASE LOCATION:")
print(DATABASE_PATH)

print("\n========== DATABASE BUILD COMPLETE ==========\n")

connection.close()
