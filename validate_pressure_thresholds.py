
import sqlite3
from pathlib import Path


# ==================================================
# DATABASE
# ==================================================

ROOT = Path(__file__).resolve().parent

DB_PATH = (
    ROOT
    / "data"
    / "processed"
    / "matchiq_analysis.db"
)

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()


# ==================================================
# QUERY 1: PRESSURE BANDS BY CHECKPOINT
# ==================================================

print("\n========== PRESSURE BANDS BY CHECKPOINT ==========\n")

cursor.execute("""
    WITH classified AS (
        SELECT
            match_id,
            checkpoint,
            legal_balls,
            chasing_team_won,

            CASE
                WHEN CAST(required_run_rate AS REAL) <= 6
                    THEN 'Comfortable'
                WHEN CAST(required_run_rate AS REAL) <= 9
                    THEN 'Increasing pressure'
                WHEN CAST(required_run_rate AS REAL) <= 13
                    THEN 'High'
                ELSE 'Critical'
            END AS pressure_band

        FROM checkpoint_snapshots

        WHERE CAST(required_run_rate AS REAL) > 0
          AND CAST(balls_remaining AS INTEGER) > 0
    )

    SELECT
        checkpoint,
        pressure_band,

        COUNT(*) AS observations,

        COUNT(DISTINCT match_id) AS unique_matches,

        SUM(chasing_team_won) AS wins,

        ROUND(
            100.0 * SUM(chasing_team_won) / COUNT(*),
            2
        ) AS win_rate

    FROM classified

    GROUP BY
        legal_balls,
        checkpoint,
        pressure_band

    ORDER BY
        legal_balls,
        CASE pressure_band
            WHEN 'Comfortable' THEN 1
            WHEN 'Increasing pressure' THEN 2
            WHEN 'High' THEN 3
            ELSE 4
        END
""")

print(
    f"{'Checkpoint':<12}"
    f"{'Pressure':<23}"
    f"{'Observations':>13}"
    f"{'Unique matches':>16}"
    f"{'Wins':>8}"
    f"{'Win rate':>11}"
)

print("-" * 85)

for row in cursor.fetchall():
    print(
        f"{row[0]:<12}"
        f"{row[1]:<23}"
        f"{row[2]:>13,}"
        f"{row[3]:>16,}"
        f"{row[4]:>8,}"
        f"{row[5]:>10.2f}%"
    )


# ==================================================
# QUERY 2: SAMPLE SIZES IN EACH PRESSURE BAND
# ==================================================

print("\n========== SAMPLE SIZE AUDIT ==========\n")

cursor.execute("""
    WITH classified AS (
        SELECT
            match_id,
            checkpoint,
            legal_balls,

            CASE
                WHEN CAST(required_run_rate AS REAL) <= 6
                    THEN 'Comfortable'
                WHEN CAST(required_run_rate AS REAL) <= 9
                    THEN 'Increasing pressure'
                WHEN CAST(required_run_rate AS REAL) <= 13
                    THEN 'High'
                ELSE 'Critical'
            END AS pressure_band

        FROM checkpoint_snapshots

        WHERE CAST(required_run_rate AS REAL) > 0
          AND CAST(balls_remaining AS INTEGER) > 0
    )

    SELECT
        pressure_band,
        COUNT(*) AS observations,
        COUNT(DISTINCT match_id) AS unique_matches

    FROM classified

    GROUP BY pressure_band

    ORDER BY
        CASE pressure_band
            WHEN 'Comfortable' THEN 1
            WHEN 'Increasing pressure' THEN 2
            WHEN 'High' THEN 3
            ELSE 4
        END
""")

for band, observations, unique_matches in cursor.fetchall():
    print(
        f"{band:<23} "
        f"Observations: {observations:>5,} "
        f"Unique matches: {unique_matches:>5,}"
    )


# ==================================================
# QUERY 3: PRESSURE AND WICKETS AT 10 OVERS
# ==================================================

print("\n========== 10-OVER PRESSURE + WICKETS ==========\n")

cursor.execute("""
    SELECT
        pressure_band,
        wicket_band,
        COUNT(*) AS observations,
        SUM(chasing_team_won) AS wins,

        ROUND(
            100.0 * SUM(chasing_team_won) / COUNT(*),
            2
        ) AS win_rate

    FROM (
        SELECT
            match_id,
            chasing_team_won,

            CASE
                WHEN CAST(required_run_rate AS REAL) <= 6
                    THEN 'Comfortable'
                WHEN CAST(required_run_rate AS REAL) <= 9
                    THEN 'Increasing pressure'
                WHEN CAST(required_run_rate AS REAL) <= 13
                    THEN 'High'
                ELSE 'Critical'
            END AS pressure_band,

            CASE
                WHEN CAST(wickets_remaining AS INTEGER) <= 3
                    THEN '1-3 wickets'
                WHEN CAST(wickets_remaining AS INTEGER) <= 6
                    THEN '4-6 wickets'
                WHEN CAST(wickets_remaining AS INTEGER) <= 8
                    THEN '7-8 wickets'
                ELSE '9-10 wickets'
            END AS wicket_band

        FROM checkpoint_snapshots

        WHERE legal_balls = 60
          AND CAST(required_run_rate AS REAL) > 0
          AND CAST(balls_remaining AS INTEGER) > 0
    )

    GROUP BY pressure_band, wicket_band

    ORDER BY
        CASE pressure_band
            WHEN 'Comfortable' THEN 1
            WHEN 'Increasing pressure' THEN 2
            WHEN 'High' THEN 3
            ELSE 4
        END,

        CASE wicket_band
            WHEN '1-3 wickets' THEN 1
            WHEN '4-6 wickets' THEN 2
            WHEN '7-8 wickets' THEN 3
            ELSE 4
        END
""")

for band, wickets, count, wins, rate in cursor.fetchall():
    print(
        f"{band:<23} "
        f"{wickets:<14} "
        f"N={count:>4} "
        f"Wins={wins:>4} "
        f"Win rate={rate:>7.2f}%"
    )


print("\n========== VALIDATION COMPLETE ==========\n")

connection.close()
