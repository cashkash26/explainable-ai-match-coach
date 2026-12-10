
import sqlite3
from pathlib import Path


# ==================================================
# DATABASE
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
# ANALYSIS QUERY
# ==================================================

query = """
WITH classified AS (

    SELECT
        match_id,
        checkpoint,
        legal_balls,

        CAST(required_run_rate AS REAL) AS rrr,

        CAST(wickets_remaining AS INTEGER)
            AS wickets_remaining,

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

    WHERE CAST(required_run_rate AS REAL) > 0
      AND CAST(balls_remaining AS INTEGER) > 0
)

SELECT
    checkpoint,
    pressure_band,
    wicket_band,

    COUNT(*) AS match_count,

    SUM(chasing_team_won) AS wins,

    COUNT(*) - SUM(chasing_team_won) AS losses,

    ROUND(
        100.0 * SUM(chasing_team_won) / COUNT(*),
        2
    ) AS win_rate

FROM classified

GROUP BY
    legal_balls,
    checkpoint,
    pressure_band,
    wicket_band

ORDER BY
    legal_balls,

    CASE pressure_band
        WHEN 'Comfortable' THEN 1
        WHEN 'Increasing pressure' THEN 2
        WHEN 'High' THEN 3
        WHEN 'Critical' THEN 4
    END,

    CASE wicket_band
        WHEN '1-3 wickets' THEN 1
        WHEN '4-6 wickets' THEN 2
        WHEN '7-8 wickets' THEN 3
        WHEN '9-10 wickets' THEN 4
    END
"""


# ==================================================
# RUN ANALYSIS
# ==================================================

print("\n========== PRESSURE + WICKETS ANALYSIS ==========\n")

cursor.execute(query)

results = cursor.fetchall()

print(
    f"{'Checkpoint':<12} "
    f"{'Pressure':<22} "
    f"{'Wickets':<14} "
    f"{'Matches':>8} "
    f"{'Wins':>7} "
    f"{'Win Rate':>10}"
)

print("-" * 85)

for row in results:

    checkpoint = row[0]
    pressure = row[1]
    wickets = row[2]
    matches = row[3]
    wins = row[4]
    win_rate = row[6]

    print(
        f"{checkpoint:<12} "
        f"{pressure:<22} "
        f"{wickets:<14} "
        f"{matches:>8,} "
        f"{wins:>7,} "
        f"{win_rate:>9.2f}%"
    )


# ==================================================
# ADDITIONAL: PRESSURE BAND OVERALL
# ==================================================

print("\n========== OVERALL PRESSURE BAND RESULTS ==========\n")

cursor.execute("""
    SELECT
        pressure_band,
        COUNT(*) AS match_count,
        SUM(chasing_team_won) AS wins,

        ROUND(
            100.0 * SUM(chasing_team_won) / COUNT(*),
            2
        ) AS win_rate

    FROM (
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

    GROUP BY pressure_band

    ORDER BY
        CASE pressure_band
            WHEN 'Comfortable' THEN 1
            WHEN 'Increasing pressure' THEN 2
            WHEN 'High' THEN 3
            WHEN 'Critical' THEN 4
        END
""")

for pressure, matches, wins, rate in cursor.fetchall():
    print(
        f"{pressure:<22} "
        f"Matches: {matches:>5,} "
        f"Wins: {wins:>5,} "
        f"Win rate: {rate:>6.2f}%"
    )


print("\n========== ANALYSIS COMPLETE ==========\n")

connection.close()
