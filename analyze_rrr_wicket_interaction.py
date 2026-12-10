
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent

DB_PATH = (
    ROOT
    / "data"
    / "processed"
    / "matchiq_analysis.db"
)

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

print("\n========== RRR AND WICKETS INTERACTION ==========\n")

query = """
WITH classified AS (
    SELECT
        match_id,
        chasing_team_won,

        CAST(required_run_rate AS REAL) AS rrr,

        CAST(wickets_remaining AS INTEGER)
            AS wickets_remaining,

        CASE
            WHEN CAST(required_run_rate AS REAL) <= 6
                THEN '0-6'
            WHEN CAST(required_run_rate AS REAL) <= 8
                THEN '6-8'
            WHEN CAST(required_run_rate AS REAL) <= 10
                THEN '8-10'
            WHEN CAST(required_run_rate AS REAL) <= 12
                THEN '10-12'
            WHEN CAST(required_run_rate AS REAL) <= 14
                THEN '12-14'
            ELSE '14+'
        END AS rrr_band,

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

SELECT
    rrr_band,
    wicket_band,

    COUNT(*) AS match_count,

    SUM(chasing_team_won) AS wins,

    ROUND(
        100.0 * SUM(chasing_team_won) / COUNT(*),
        2
    ) AS win_rate

FROM classified

GROUP BY rrr_band, wicket_band

ORDER BY
    CASE rrr_band
        WHEN '0-6' THEN 1
        WHEN '6-8' THEN 2
        WHEN '8-10' THEN 3
        WHEN '10-12' THEN 4
        WHEN '12-14' THEN 5
        ELSE 6
    END,

    CASE wicket_band
        WHEN '1-3 wickets' THEN 1
        WHEN '4-6 wickets' THEN 2
        WHEN '7-8 wickets' THEN 3
        ELSE 4
    END
"""

cursor.execute(query)

print(
    f"{'RRR':<10}"
    f"{'Wickets':<15}"
    f"{'Matches':>10}"
    f"{'Wins':>8}"
    f"{'Win rate':>12}"
)

print("-" * 55)

for rrr, wickets, count, wins, rate in cursor.fetchall():
    print(
        f"{rrr:<10}"
        f"{wickets:<15}"
        f"{count:>10,}"
        f"{wins:>8,}"
        f"{rate:>11.2f}%"
    )

print("\n========== ANALYSIS COMPLETE ==========\n")

connection.close()
