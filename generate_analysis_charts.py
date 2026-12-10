
import sqlite3
from pathlib import Path
from html import escape


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "data" / "processed" / "matchiq_analysis.db"

OUTPUT_DIR = ROOT / "visualizations"
OUTPUT_DIR.mkdir(exist_ok=True)

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()


# --------------------------------------------------
# SVG HELPERS
# --------------------------------------------------

def save_svg(filename, content):
    path = OUTPUT_DIR / filename

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
        width="1100" height="680" viewBox="0 0 1100 680">
        <rect width="1100" height="680" fill="white"/>
        {content}
    </svg>"""

    path.write_text(svg, encoding="utf-8")
    print(f"Saved: {path}")


def text(x, y, value, size=14, anchor="middle", weight="normal"):
    return (
        f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" '
        f'font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}" fill="#222">'
        f'{escape(str(value))}</text>'
    )


def title_block(title, subtitle):
    return (
        text(550, 42, title, 23, weight="bold")
        + text(550, 70, subtitle, 13)
    )


def axis_y(value, top=130, bottom=540, maximum=100):
    return bottom - (value / maximum) * (bottom - top)


def grid_lines():
    parts = []

    for value in range(0, 101, 20):
        y = axis_y(value)
        parts.append(
            f'<line x1="110" y1="{y}" x2="1010" y2="{y}" '
            f'stroke="#dddddd" stroke-width="1"/>'
        )
        parts.append(text(85, y + 5, f"{value}%", 12))

    return "".join(parts)


# ==================================================
# CHART 1: WIN RATE BY WICKETS REMAINING
# ==================================================

cursor.execute("""
    SELECT
        CAST(wickets_remaining AS INTEGER),
        COUNT(*),
        SUM(CAST(chasing_team_won AS INTEGER))
    FROM checkpoint_snapshots
    WHERE checkpoint = '10 overs'
    GROUP BY CAST(wickets_remaining AS INTEGER)
    ORDER BY CAST(wickets_remaining AS INTEGER)
""")

rows = cursor.fetchall()

parts = [
    title_block(
        "Historical Chase Win Rate by Wickets Remaining",
        "Women's T20 | 10 Overs Completed"
    ),
    grid_lines()
]

left = 130
bar_width = 65
gap = 23

for wickets, count, wins in rows:
    rate = wins / count * 100
    x = left + (wickets - 1) * (bar_width + gap)
    y = axis_y(rate)
    height = 540 - y

    parts.append(
        f'<rect x="{x}" y="{y}" width="{bar_width}" '
        f'height="{height}" fill="#3478b8" rx="4"/>'
    )

    parts.append(
        text(x + bar_width / 2, y - 27, f"{rate:.1f}%", 12, weight="bold")
    )

    parts.append(
        text(x + bar_width / 2, y - 10, f"n={count}", 10)
    )

    parts.append(
        text(x + bar_width / 2, 570, wickets, 13)
    )

parts.append(text(550, 625, "Wickets Remaining", 15))
parts.append(
    '<text x="25" y="340" transform="rotate(-90 25 340)" '
    'font-family="Arial" font-size="15" text-anchor="middle">'
    'Chasing Team Win Rate</text>'
)

save_svg("01_win_rate_by_wickets.svg", "".join(parts))


# ==================================================
# CHART 2: PRESSURE CATEGORY BY CHECKPOINT
# ==================================================

pressure_case = """
    CASE
        WHEN CAST(required_run_rate AS REAL) <= 6
            THEN 'Comfortable'
        WHEN CAST(required_run_rate AS REAL) <= 9
            THEN 'Increasing pressure'
        WHEN CAST(required_run_rate AS REAL) <= 13
            THEN 'High'
        ELSE 'Critical'
    END
"""

cursor.execute(f"""
    SELECT
        checkpoint,
        {pressure_case},
        COUNT(*),
        SUM(CAST(chasing_team_won AS INTEGER))
    FROM checkpoint_snapshots
    WHERE CAST(required_run_rate AS REAL) > 0
    GROUP BY checkpoint, 2
""")

rows = cursor.fetchall()

checkpoints = ["6 overs", "10 overs", "15 overs"]
categories = [
    "Comfortable",
    "Increasing pressure",
    "High",
    "Critical"
]

colors = ["#27865b", "#e4ad35", "#e47c35", "#c94b4b"]

data = {}

for checkpoint, category, count, wins in rows:
    data[(checkpoint, category)] = (wins / count * 100, count)

parts = [
    title_block(
        "Historical Chase Win Rate by Pressure Category",
        "Women's T20 | Prototype RRR Categories"
    ),
    grid_lines()
]

group_width = 270
bar_width = 42
bar_gap = 10

for checkpoint_index, checkpoint in enumerate(checkpoints):
    group_start = 150 + checkpoint_index * group_width

    for category_index, category in enumerate(categories):
        rate, count = data.get((checkpoint, category), (0, 0))

        x = group_start + category_index * (bar_width + bar_gap)
        y = axis_y(rate)
        height = 540 - y

        parts.append(
            f'<rect x="{x}" y="{y}" width="{bar_width}" '
            f'height="{height}" fill="{colors[category_index]}" rx="3"/>'
        )

        if count:
            parts.append(
                text(x + bar_width / 2, y - 22, f"{rate:.1f}%", 10)
            )
            parts.append(
                text(x + bar_width / 2, y - 8, f"n={count}", 9)
            )

    parts.append(
        text(group_start + 100, 575, checkpoint, 14, weight="bold")
    )

# Legend
legend_x = 200

for index, category in enumerate(categories):
    x = legend_x + index * 190

    parts.append(
        f'<rect x="{x}" y="615" width="15" height="15" '
        f'fill="{colors[index]}"/>'
    )
    parts.append(text(x + 85, 628, category, 12))

parts.append(text(550, 660, "Prototype pressure classification", 11))

save_svg("02_win_rate_by_pressure.svg", "".join(parts))


# ==================================================
# CHART 3: RRR AND WICKETS INTERACTION HEATMAP
# ==================================================

rrr_case = """
    CASE
        WHEN CAST(required_run_rate AS REAL) < 6 THEN '0-6'
        WHEN CAST(required_run_rate AS REAL) < 8 THEN '6-8'
        WHEN CAST(required_run_rate AS REAL) < 10 THEN '8-10'
        WHEN CAST(required_run_rate AS REAL) < 12 THEN '10-12'
        WHEN CAST(required_run_rate AS REAL) < 14 THEN '12-14'
        ELSE '14+'
    END
"""

wicket_case = """
    CASE
        WHEN CAST(wickets_remaining AS INTEGER) <= 3 THEN '1-3'
        WHEN CAST(wickets_remaining AS INTEGER) <= 6 THEN '4-6'
        WHEN CAST(wickets_remaining AS INTEGER) <= 8 THEN '7-8'
        ELSE '9-10'
    END
"""

cursor.execute(f"""
    SELECT
        {rrr_case},
        {wicket_case},
        COUNT(*),
        SUM(CAST(chasing_team_won AS INTEGER))
    FROM checkpoint_snapshots
    WHERE checkpoint = '10 overs'
      AND CAST(required_run_rate AS REAL) > 0
    GROUP BY 1, 2
""")

rows = cursor.fetchall()

rrr_bands = ["0-6", "6-8", "8-10", "10-12", "12-14", "14+"]
wicket_bands = ["1-3", "4-6", "7-8", "9-10"]

data = {}

for rrr, wickets, count, wins in rows:
    data[(rrr, wickets)] = (wins / count * 100, count)


def heat_color(rate):
    """Interpolate from pale red to pale green."""
    red = (248, 190, 190)
    green = (160, 220, 170)

    ratio = max(0, min(1, rate / 100))

    rgb = tuple(
        int(red[i] + (green[i] - red[i]) * ratio)
        for i in range(3)
    )

    return "#{:02x}{:02x}{:02x}".format(*rgb)


parts = [
    title_block(
        "RRR and Wickets: Historical Chase Win Rates",
        "Women's T20 | 10 Overs Completed"
    )
]

cell_width = 190
cell_height = 65
start_x = 245
start_y = 150

for col, wickets in enumerate(wicket_bands):
    x = start_x + col * cell_width
    parts.append(text(x + cell_width / 2, 125, wickets, 14, weight="bold"))

for row_index, rrr in enumerate(rrr_bands):
    y = start_y + row_index * cell_height

    parts.append(
        text(start_x - 55, y + 38, rrr, 14, weight="bold")
    )

    for col, wickets in enumerate(wicket_bands):
        x = start_x + col * cell_width

        rate, count = data.get((rrr, wickets), (0, 0))

        parts.append(
            f'<rect x="{x}" y="{y}" width="{cell_width - 5}" '
            f'height="{cell_height - 5}" '
            f'fill="{heat_color(rate)}" stroke="white" stroke-width="2"/>'
        )

        if count:
            parts.append(
                text(x + (cell_width - 5) / 2, y + 27, f"{rate:.1f}%", 14, weight="bold")
            )
            parts.append(
                text(x + (cell_width - 5) / 2, y + 47, f"n={count}", 11)
            )
        else:
            parts.append(
                text(x + (cell_width - 5) / 2, y + 35, "No data", 12)
            )

parts.append(text(625, 570, "Wickets Remaining", 15))
parts.append(
    '<text x="75" y="350" transform="rotate(-90 75 350)" '
    'font-family="Arial" font-size="15" text-anchor="middle">'
    'Required Run Rate Band</text>'
)

parts.append(
    text(
        625,
        620,
        "Each cell shows historical chasing-team win rate and sample size.",
        12
    )
)

save_svg("03_rrr_wickets_heatmap.svg", "".join(parts))


# --------------------------------------------------
# CLEANUP
# --------------------------------------------------

connection.close()

print("\n========== CHART GENERATION COMPLETE ==========")
print("Three SVG charts generated successfully.")
print(f"Output folder: {OUTPUT_DIR}")
