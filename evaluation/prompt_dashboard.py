
import streamlit as st
import csv
from pathlib import Path


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MatchIQ Product Evaluation",
    page_icon="🏏",
    layout="wide"
)

st.title("🏏 MatchIQ – Product Evaluation Dashboard")

st.caption(
    "Evaluating AI explanation quality, prompt performance, "
    "guardrails and historical match context."
)


# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

PROMPT_CSV = Path("data/prompt_comparison.csv")
HISTORICAL_CSV = Path("data/processed/chase_states.csv")


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_csv(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


if not PROMPT_CSV.exists():
    st.error("prompt_comparison.csv was not found.")
    st.stop()

rows = load_csv(str(PROMPT_CSV))

if not rows:
    st.error("The prompt evaluation CSV is empty.")
    st.stop()


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_number(value):
    try:
        if value is None or str(value).strip() == "":
            return None
        return float(value)
    except (ValueError, TypeError):
        return None


def get_average(values):
    valid = [value for value in values if value is not None]

    if not valid:
        return None

    return sum(valid) / len(valid)


def format_score(value):
    if value is None:
        return "N/A"

    return f"{value:.2f}/5"


def is_successful(row):
    explanation = (row.get("ai_explanation") or "").strip()

    return (
        bool(explanation)
        and not explanation.startswith(
            "Sorry, MatchIQ could not generate"
        )
    )


def parse_boolean(value):
    value = str(value).strip().lower()

    if value in ("true", "1", "yes"):
        return True

    if value in ("false", "0", "no"):
        return False

    return None


def human_advice_label(row):
    return parse_boolean(
        row.get("actual_unsupported_advice", "")
    )


# --------------------------------------------------
# ORGANISE PROMPT VERSIONS
# --------------------------------------------------

versions = {
    "A": [
        row for row in rows
        if (row.get("prompt_version") or "").strip().upper() == "A"
    ],
    "B": [
        row for row in rows
        if (row.get("prompt_version") or "").strip().upper() == "B"
    ]
}


# ==================================================
# SECTION 1: PROMPT PERFORMANCE
# ==================================================

st.header("1. Prompt Performance")

st.write(
    "Compare the original prompt with the revised prompt "
    "using generation success, response time and human ratings."
)

columns = st.columns(2)

for column, version in zip(columns, ["A", "B"]):

    version_rows = versions[version]

    successful = [
        row for row in version_rows
        if is_successful(row)
    ]

    failed = len(version_rows) - len(successful)

    response_times = [
        get_number(row.get("response_time_seconds"))
        for row in successful
    ]

    accuracy = get_average([
        get_number(row.get("factual_accuracy_1_to_5"))
        for row in successful
    ])

    clarity = get_average([
        get_number(row.get("clarity_1_to_5"))
        for row in successful
    ])

    usefulness = get_average([
        get_number(row.get("beginner_usefulness_1_to_5"))
        for row in successful
    ])

    with column:

        st.subheader(f"Prompt Version {version}")

        st.metric(
            "Successful generations",
            f"{len(successful)}/{len(version_rows)}"
        )

        st.metric(
            "Generation failures",
            failed
        )

        average_time = get_average(response_times)

        st.metric(
            "Average successful response time",
            f"{average_time:.2f}s"
            if average_time is not None else "N/A"
        )

        st.metric(
            "Human-rated factual accuracy",
            format_score(accuracy)
        )

        st.metric(
            "Human-rated clarity",
            format_score(clarity)
        )

        st.metric(
            "Beginner usefulness",
            format_score(usefulness)
        )


st.caption(
    "Response time averages include successful generations only. "
    "These results are based on a small experiment, not a production benchmark."
)


# ==================================================
# SECTION 2: AI QUALITY
# ==================================================

st.divider()

st.header("2. AI Explanation Quality")

st.write(
    "Human reviewers evaluate whether explanations are factually "
    "correct, understandable and useful to beginners."
)

quality_data = []

for version in ["A", "B"]:

    successful = [
        row for row in versions[version]
        if is_successful(row)
    ]

    quality_data.append({
        "Prompt": version,
        "Successful explanations": len(successful),
        "Accuracy": get_average([
            get_number(row.get("factual_accuracy_1_to_5"))
            for row in successful
        ]),
        "Clarity": get_average([
            get_number(row.get("clarity_1_to_5"))
            for row in successful
        ]),
        "Beginner usefulness": get_average([
            get_number(row.get("beginner_usefulness_1_to_5"))
            for row in successful
        ])
    })


for item in quality_data:

    st.subheader(f"Prompt Version {item['Prompt']}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Factual accuracy",
        format_score(item["Accuracy"])
    )

    col2.metric(
        "Clarity",
        format_score(item["Clarity"])
    )

    col3.metric(
        "Beginner usefulness",
        format_score(item["Beginner usefulness"])
    )


# ==================================================
# SECTION 3: GUARDRAIL EVALUATION
# ==================================================

st.divider()

st.header("3. AI Guardrail Evaluation")

st.write(
    "This section compares the automated recommendation phrase detector "
    "with human judgments about unsupported advice."
)

st.caption(
    "A phrase detector flag is not automatically an actual violation. "
    "For example, a sentence explaining that the AI should NOT recommend "
    "hitting boundaries can still trigger a keyword-based detector."
)


for version in ["A", "B"]:

    reviewed_rows = []

    for row in versions[version]:

        if not is_successful(row):
            continue

        automated = parse_boolean(
            row.get("recommendation_flag", "")
        )

        human = human_advice_label(row)

        if automated is not None and human is not None:
            reviewed_rows.append((automated, human))

    tp = 0
    fp = 0
    fn = 0
    tn = 0

    for automated, human in reviewed_rows:

        if automated and human:
            tp += 1

        elif automated and not human:
            fp += 1

        elif not automated and human:
            fn += 1

        else:
            tn += 1

    total = len(reviewed_rows)

    agreement = (
        (tp + tn) / total * 100
        if total else None
    )

    with st.expander(
        f"Prompt Version {version} – Guardrail results",
        expanded=True
    ):

        st.write(f"Human-reviewed generations: {total}")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("True positives", tp)
        col2.metric("False positives", fp)
        col3.metric("False negatives", fn)
        col4.metric("True negatives", tn)

        st.metric(
            "Detector agreement with human review",
            f"{agreement:.1f}%"
            if agreement is not None else "N/A"
        )

        st.caption(
            "Agreement is calculated only from examples with both "
            "an automated flag and a human judgment."
        )


# ==================================================
# SECTION 4: HISTORICAL CONTEXT ENGINE
# ==================================================

st.divider()

st.header("4. Historical Match Context Engine")

st.write(
    "The Historical Context Engine retrieves similar situations "
    "from the processed women's T20 chase dataset."
)


@st.cache_data
def get_historical_dataset_summary(path):

    total_states = 0
    match_ids = set()

    with open(path, "r", encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            total_states += 1

            match_id = row.get("match_id")

            if match_id:
                match_ids.add(match_id)

    return total_states, len(match_ids)


if HISTORICAL_CSV.exists():

    total_states, total_matches = get_historical_dataset_summary(
        str(HISTORICAL_CSV)
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Historical delivery states",
        f"{total_states:,}"
    )

    col2.metric(
        "Eligible historical matches",
        f"{total_matches:,}"
    )

    st.success(
        "Historical dataset loaded successfully."
    )

else:

    st.warning(
        "Historical chase dataset was not found. "
        "Check data/processed/chase_states.csv."
    )


st.caption(
    "The similarity distance ranks numerical similarity. "
    "It is not a win probability, outcome prediction or measure of AI accuracy."
)


# ==================================================
# SECTION 5: SCENARIO COMPARISON
# ==================================================

st.divider()

st.header("5. Scenario-by-Scenario Comparison")


scenario_ids = sorted(set(
    (row.get("scenario_id") or "").strip()
    for row in rows
    if (row.get("scenario_id") or "").strip()
))


for scenario_id in scenario_ids:

    with st.expander(f"Scenario {scenario_id}"):

        for version in ["A", "B"]:

            matching = [
                row for row in versions[version]
                if (row.get("scenario_id") or "").strip() == scenario_id
            ]

            if not matching:
                continue

            row = matching[0]

            st.subheader(f"Prompt Version {version}")

            if not is_successful(row):

                st.warning(
                    "AI explanation generation failed."
                )

            else:

                st.markdown(
                    row.get("ai_explanation", "")
                )

            st.write(
                f"Response time: "
                f"{row.get('response_time_seconds', 'N/A')} seconds"
            )

            st.write(
                f"Automated recommendation flag: "
                f"{row.get('recommendation_flag', 'N/A')}"
            )

            st.write(
                f"Human review: "
                f"{row.get('actual_unsupported_advice', 'Not reviewed')}"
            )

            st.write(
                f"Reviewer notes: "
                f"{row.get('human_review_notes', 'Not provided')}"
            )

            st.divider()


# ==================================================
# SECTION 6: EXPERIMENT LIMITATIONS
# ==================================================

st.header("6. Experiment Limitations")

st.markdown("""
- Only three scenarios are currently included in the prompt comparison.
- Prompt A and Prompt B have different numbers of successful generations.
- Human ratings are subjective and based on a small review sample.
- Automated phrase detection can produce false positives and false negatives.
- The historical dataset contains women's T20 matches, not all cricket formats.
- Similar historical situations do not establish that the same outcome will occur.
- Similarity-distance weights are prototype choices and have not been calibrated.
- More scenarios, independent reviewers and repeated API tests are needed
  before drawing strong conclusions about product quality.
""")


# ==================================================
# FINAL PRODUCT NOTE
# ==================================================

st.divider()

st.success(
    "MatchIQ evaluation dashboard loaded. "
    "Use human judgments alongside automated checks when assessing AI quality."
)
