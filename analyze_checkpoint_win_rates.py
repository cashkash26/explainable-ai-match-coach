
import sqlite3
from pathlib import Path


# ==================================================
# PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent

DATABASE_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "matchiq_analysis.db"
)

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()


# ==================================================
# BUILD ONE SNAPSHOT PER MATCH PER CHECKPOINT
# ==================================================

snapshot_query = """
WITH checkpoints AS (
    SELECT 36 AS legal_balls, '6 overs' AS checkpoint
    UNION ALL
    SELECT 60, '10 overs'
    UNION ALL
    SELECT 90, '15 overs'
),

ranked_snapshots AS (
    SELECT
        s.match_id,
        cp.checkpoint,
        cp.legal_balls,

        s.batting_team,
        s.bowling_team,
        s.runs_required,
        s.balls_remaining,
        s.required_run_rate,
        s.wickets_lost_before,

        10 - CAST(s.wickets_lost_before AS INTEGER)
            AS wickets_remaining,

        m.winner,

        ROW_NUMBER() OVER (
            PARTITION BY s.match_id, cp.legal_balls
            ORDER BY
                CAST(s.delivery_index AS INTEGER),
                CAST(s.actual_delivery AS REAL)
        ) AS snapshot_rank

    FROM checkpoints cp

    JOIN chase_states s
        ON CAST(s.legal_balls_before AS INTEGER)
            = cp.legal_balls

    JOIN match_outcomes m
        ON s.match_id = m.match_id

    WHERE m.outcome_type = 'winner_declared'
),

match_snapshots AS (
    SELECT
        *,
        CASE
            WHEN winner = batting_team THEN 1
            ELSE 0
        END AS chasing_team_won

    FROM ranked_snapshots
    WHERE snapshot_rank = 1
)

SELECT *
FROM match_snapshots
"""


cursor.execute(
    "DROP TABLE IF EXISTS checkpoint_snapshots"
)

cursor.execute(
    f"""
    CREATE TABLE checkpoint_snapshots AS
    {snapshot_query}
    """
)

connection.commit()


# ==================================================
# QUERY 1: OVERALL WIN RATE AT EACH CHECKPOINT
# ==================================================

print("\n========== QUERY 1: CHECKPOINT WIN RATES ==========\n")

cursor.execute("""
    SELECT
        checkpoint,

        COUNT(*) AS match_count,

        SUM(chasing_team_won) AS chasing_team_wins,

        COUNT(*) - SUM(chasing_team_won)
            AS chasing_team_losses,

        ROUND(
            100.0 * SUM(chasing_team_won) / COUNT(*),
            2
        ) AS win_rate_percentage

    FROM checkpoint_snapshots

    GROUP BY legal_balls, checkpoint

    ORDER BY legal_balls
""")

print(
    "Checkpoint | Matches | Wins | Losses | Win Rate"
)

for row in cursor.fetchall():
    print(
        f"{row[0]:<12} | "
        f"{row[1]:>7,} | "
        f"{row[2]:>4,} | "
        f"{row[3]:>6,} | "
        f"{row[4]:>7.2f}%"
    )


# ==================================================
# QUERY 2: WIN RATE BY WICKETS REMAINING
# ==================================================

print("\n========== QUERY 2: WIN RATE BY WICKETS ==========\n")

cursor.execute("""
    SELECT
        checkpoint,

        wickets_remaining,

        COUNT(*) AS match_count,

        SUM(chasing_team_won) AS wins,

        ROUND(
            100.0 * SUM(chasing_team_won) / COUNT(*),
            2
        ) AS win_rate_percentage

    FROM checkpoint_snapshots

    GROUP BY checkpoint, legal_balls, wickets_remaining

    ORDER BY legal_balls, wickets_remaining DESC
""")

print(
    "Checkpoint | Wickets | Matches | Wins | Win Rate"
)

for row in cursor.fetchall():
    print(
        f"{row[0]:<12} | "
        f"{row[1]:>7} | "
        f"{row[2]:>7,} | "
        f"{row[3]:>4,} | "
        f"{row[4]:>7.2f}%"
    )


# ==================================================
# QUERY 3: CHECK DATA COVERAGE
# ==================================================

print("\n========== QUERY 3: CHECKPOINT COVERAGE ==========\n")

cursor.execute("""
    SELECT
        checkpoint,
        COUNT(DISTINCT match_id) AS unique_matches

    FROM checkpoint_snapshots

    GROUP BY checkpoint, legal_balls

    ORDER BY legal_balls
""")

for checkpoint, count in cursor.fetchall():
    print(f"{checkpoint}: {count:,} matches")


# ==================================================
# SAVE A COPY OF THE RESULTS
# ==================================================

print("\nSnapshot table created:")
print("checkpoint_snapshots")

print("\n========== ANALYSIS COMPLETE ==========\n")

connection.close()
