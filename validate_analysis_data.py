
import sqlite3
from pathlib import Path


# --------------------------------------------------
# DATABASE PATH
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

DATABASE_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "matchiq_analysis.db"
)

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()


def get_count(query):
    cursor.execute(query)
    return cursor.fetchone()[0]


print("\n========== MATCHIQ DATA QUALITY CHECK ==========\n")


# --------------------------------------------------
# 1. CHECK WINNER AGAINST MATCH TEAMS
# --------------------------------------------------

invalid_winners = get_count("""
    SELECT COUNT(*)
    FROM match_outcomes
    WHERE outcome_type = 'winner_declared'
      AND (
          winner IS NULL
          OR (
              winner != team_1
              AND winner != team_2
          )
      )
""")

print(f"Invalid winner records: {invalid_winners}")


# --------------------------------------------------
# 2. CHECK CHASING TEAM AGAINST MATCH TEAMS
# --------------------------------------------------

invalid_chasing_teams = get_count("""
    SELECT COUNT(*)
    FROM (
        SELECT DISTINCT
            c.match_id,
            c.batting_team,
            m.team_1,
            m.team_2
        FROM chase_states c
        JOIN match_outcomes m
            ON c.match_id = m.match_id
        WHERE c.batting_team != m.team_1
          AND c.batting_team != m.team_2
    )
""")

print(
    f"Invalid chasing-team records: "
    f"{invalid_chasing_teams}"
)


# --------------------------------------------------
# 3. CHECK TEAM CONSISTENCY WITHIN MATCHES
# --------------------------------------------------

inconsistent_matches = get_count("""
    SELECT COUNT(*)
    FROM (
        SELECT match_id
        FROM chase_states
        GROUP BY match_id
        HAVING COUNT(DISTINCT batting_team) != 1
            OR COUNT(DISTINCT bowling_team) != 1
            OR COUNT(DISTINCT innings_number) != 1
    )
""")

print(
    f"Matches with inconsistent chase metadata: "
    f"{inconsistent_matches}"
)


# --------------------------------------------------
# 4. CLASSIFY MATCH-LEVEL CHASE OUTCOMES
# --------------------------------------------------

cursor.execute("""
    SELECT
        CASE
            WHEN m.outcome_type != 'winner_declared'
                THEN 'excluded_' || m.outcome_type

            WHEN m.winner = c.batting_team
                THEN 'chasing_team_won'

            WHEN m.winner = c.bowling_team
                THEN 'chasing_team_lost'

            ELSE 'unclassified'
        END AS chase_result,

        COUNT(*) AS match_count

    FROM (
        SELECT
            match_id,
            MIN(batting_team) AS batting_team,
            MIN(bowling_team) AS bowling_team
        FROM chase_states
        GROUP BY match_id
    ) c

    JOIN match_outcomes m
        ON c.match_id = m.match_id

    GROUP BY chase_result
    ORDER BY chase_result
""")

print("\nMATCH-LEVEL CHASE OUTCOME CLASSIFICATION:")

for result, count in cursor.fetchall():
    print(f"{result}: {count:,}")


# --------------------------------------------------
# 5. CHECK FINAL CLASSIFICATION
# --------------------------------------------------

# --------------------------------------------------
# 5. CHECK FINAL CLASSIFICATION
# --------------------------------------------------

unclassified_matches = get_count("""
    WITH match_chases AS (
        SELECT
            match_id,
            MIN(batting_team) AS batting_team,
            MIN(bowling_team) AS bowling_team
        FROM chase_states
        GROUP BY match_id
    )

    SELECT COUNT(*)
    FROM match_chases c
    JOIN match_outcomes m
        ON c.match_id = m.match_id

    WHERE m.outcome_type = 'winner_declared'
      AND (
          m.winner IS NULL
          OR m.winner NOT IN (
              c.batting_team,
              c.bowling_team
          )
      )
""")

print(
    f"\nUnclassified matches: {unclassified_matches}"
)

# --------------------------------------------------
# FINAL RESULT
# --------------------------------------------------

print("\n========== VALIDATION SUMMARY ==========\n")

checks = {
    "Invalid winners": invalid_winners,
    "Invalid chasing teams": invalid_chasing_teams,
    "Inconsistent match metadata": inconsistent_matches,
    "Unclassified matches": unclassified_matches
}

for name, count in checks.items():
    status = "PASS" if count == 0 else "CHECK"
    print(f"{name}: {count} [{status}]")

print("\n========== CHECK COMPLETE ==========\n")

connection.close()
