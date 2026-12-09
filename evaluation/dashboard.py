
import csv
from pathlib import Path

import streamlit as st

# Locate the evaluation CSV
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = PROJECT_ROOT / "data" / "evaluation_results.csv"

st.title("MatchIQ | AI Evaluation Dashboard")

st.write(
    "Monitor the quality and performance of MatchIQ's "
    "AI-generated cricket explanations."
)

if not CSV_PATH.exists():
    st.error("Evaluation results CSV not found. Run the evaluator first.")
    st.stop()

# Read CSV without using pandas
with open(CSV_PATH, "r", encoding="utf-8", newline="") as file:
    results = list(csv.DictReader(file))

if not results:
    st.warning("The evaluation CSV is empty.")
    st.stop()

# Convert numeric values safely
def get_number(row, column):
    try:
        value = row.get(column, "").strip()
        return float(value) if value else None
    except (ValueError, AttributeError):
        return None


# Calculate evaluation metrics
accuracy_scores = [
    get_number(row, "factual_accuracy_1_to_5")
    for row in results
]
clarity_scores = [
    get_number(row, "clarity_1_to_5")
    for row in results
]
usefulness_scores = [
    get_number(row, "beginner_usefulness_1_to_5")
    for row in results
]
response_times = [
    get_number(row, "response_time_seconds")
    for row in results
]

accuracy_scores = [x for x in accuracy_scores if x is not None]
clarity_scores = [x for x in clarity_scores if x is not None]
usefulness_scores = [x for x in usefulness_scores if x is not None]
response_times = [x for x in response_times if x is not None]


def average(values):
    return sum(values) / len(values) if values else None


st.subheader("Evaluation Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Scenarios tested", len(results))

col2.metric(
    "Avg. factual accuracy",
    f"{average(accuracy_scores):.1f}/5"
    if accuracy_scores else "Not rated"
)

col3.metric(
    "Avg. clarity",
    f"{average(clarity_scores):.1f}/5"
    if clarity_scores else "Not rated"
)

col4.metric(
    "Avg. response time",
    f"{average(response_times):.2f}s"
    if response_times else "Not available"
)

st.divider()

st.subheader("Beginner Usefulness")

if usefulness_scores:
    st.metric(
        "Average usefulness score",
        f"{average(usefulness_scores):.1f}/5"
    )
else:
    st.info("Complete manual usefulness ratings to see this metric.")

st.divider()

st.subheader("Scenario-level Results")

for row in results:
    with st.expander(
        f"{row.get('scenario_id', 'Unknown')} — "
        f"{row.get('description', 'Scenario')}"
    ):
        st.write("**Pressure:**", row.get("pressure", "Not available"))
        st.write("**Calculation check:**", row.get("calculation_check", ""))
        st.write("**Response time:**", row.get("response_time_seconds", ""))

        st.write("**Factual accuracy:**", row.get("factual_accuracy_1_to_5") or "Not rated")
        st.write("**Clarity:**", row.get("clarity_1_to_5") or "Not rated")
        st.write("**Beginner usefulness:**", row.get("beginner_usefulness_1_to_5") or "Not rated")

        st.write("**Unsupported claims:**", row.get("unsupported_claims") or "Not reviewed")
        st.write("**Reviewer notes:**", row.get("reviewer_notes") or "No notes")

        st.write("**AI Explanation**")
        st.write(row.get("ai_explanation", ""))

st.divider()

st.caption(
    "MatchIQ evaluation prototype | Manual ratings are formative "
    "assessments, not statistically validated results."
)
