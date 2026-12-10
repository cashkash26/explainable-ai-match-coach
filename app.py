
import streamlit as st

from match_engine.calculations import calculate_match_metrics
from match_engine.historical_context import find_similar_situations
from ai_coach.coach_v3 import generate_historical_explanation


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="MatchIQ | AI Cricket Coach",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# 2. MATCHIQ DARK THEME
# ==================================================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #0B1220;
        color: #F1F5F9;
    }

    .block-container {
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3 {
        color: #F1F5F9 !important;
        font-weight: 700 !important;
    }

    p, label {
        color: #CBD5E1;
    }

    div[data-testid="stMetric"] {
        background-color: #151F2E;
        border: 1px solid #263548;
        padding: 18px;
        border-radius: 14px;
    }

    div[data-testid="stMetricValue"] {
        color: #22C55E !important;
    }

    div[data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
    }

    div.stButton > button,
    div.stFormSubmitButton > button {
        background-color: #22C55E;
        color: #07111D;
        border: none;
        border-radius: 9px;
        font-weight: 700;
        padding: 0.65rem 1.2rem;
    }

    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover {
        background-color: #16A34A;
        color: #FFFFFF;
        border: none;
    }

    div[data-testid="stForm"] {
        background-color: #111B2A;
        border: 1px solid #263548;
        padding: 22px;
        border-radius: 14px;
    }

    div[data-baseweb="input"] {
        background-color: #151F2E;
    }

    input {
        color: #F1F5F9 !important;
    }

    div[data-testid="stExpander"] {
        background-color: #151F2E;
        border: 1px solid #263548;
        border-radius: 12px;
    }

    hr {
        border-color: #263548;
    }

    .stCaption {
        color: #94A3B8 !important;
    }

    .matchiq-logo {
        font-size: 2.2rem;
        font-weight: 800;
        color: #F8FAFC;
        letter-spacing: -1px;
    }

    .matchiq-tagline {
        color: #94A3B8;
        font-size: 0.95rem;
        margin-bottom: 24px;
    }

    .coach-panel {
        background: linear-gradient(135deg, #152A2B, #13212C);
        border: 1px solid #285044;
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 14px;
    }

    .coach-heading {
        color: #86EFAC;
        font-size: 1.1rem;
        font-weight: 700;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# 3. MATCHIQ HEADER
# ==================================================

st.markdown(
    """
    <div class="matchiq-logo">
        🏏 Match<span style="color:#22C55E">IQ</span>
    </div>

    <div class="matchiq-tagline">
        Understand the game, one situation at a time.
        Your beginner-friendly AI cricket companion.
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# 4. MATCH INPUT FORM
# ==================================================

st.subheader("Enter Match Details")

st.caption(
    "Tell MatchIQ what's happening in the current innings."
)

with st.form("match_input_form"):

    col1, col2 = st.columns(2)

    with col1:

        target = st.number_input(
            "🎯 Target runs",
            min_value=1,
            value=160,
            step=1
        )

        current_runs = st.number_input(
            "🏃 Current runs",
            min_value=0,
            value=112,
            step=1
        )

        wickets_lost = st.number_input(
            "🏏 Wickets lost",
            min_value=0,
            max_value=10,
            value=5,
            step=1
        )

    with col2:

        overs_completed = st.number_input(
            "⏱️ Overs completed",
            min_value=0,
            max_value=20,
            value=16,
            step=1
        )

        balls_in_current_over = st.number_input(
            "Balls bowled in current over",
            min_value=0,
            max_value=5,
            value=0,
            step=1
        )

    analyse_button = st.form_submit_button(
        "Analyse Match Situation →",
        use_container_width=True
    )


# ==================================================
# 5. MATCH ANALYSIS
# ==================================================

if analyse_button:

    if overs_completed == 20 and balls_in_current_over != 0:

        st.error(
            "After 20 overs, there cannot be additional balls "
            "in the current over."
        )

    else:

        balls_bowled = (
            overs_completed * 6 + balls_in_current_over
        )

        try:

            # ==========================================
            # LAYER 1: MATCH INTELLIGENCE ENGINE
            # ==========================================

            metrics = calculate_match_metrics(
                target=target,
                current_runs=current_runs,
                wickets_lost=wickets_lost,
                balls_bowled=balls_bowled
            )

            st.divider()

            st.header("🏟️ Current Match Situation")

            st.caption(
                "Here's what's happening in the match right now."
            )

            # ==========================================
            # PRESSURE STYLING
            # ==========================================

            pressure = str(metrics["pressure"])
            pressure_lower = pressure.lower()

            if "comfortable" in pressure_lower:
                pressure_class = "pressure-comfortable"
                pressure_color = "#86EFAC"

            elif "increasing" in pressure_lower:
                pressure_class = "pressure-increasing"
                pressure_color = "#FDE68A"

            elif "critical" in pressure_lower:
                pressure_class = "pressure-critical"
                pressure_color = "#FDA4AF"

            elif "high" in pressure_lower:
                pressure_class = "pressure-high"
                pressure_color = "#FDBA74"

            else:
                pressure_class = "pressure-default"
                pressure_color = "#CBD5E1"

            # ==========================================
            # SCOREBOARD HTML
            # ==========================================

            current_score = f"{current_runs}/{wickets_lost}"

            current_overs = (
                f"{overs_completed}.{balls_in_current_over}"
            )

            scoreboard_html = f"""
            <style>

            .scoreboard {{
                background: linear-gradient(135deg, #172638, #111B2A);
                border: 1px solid #2C4056;
                border-radius: 20px;
                padding: 28px;
                margin-top: 12px;
                margin-bottom: 22px;
                color: #F8FAFC;
                font-family: sans-serif;
            }}

            .scoreboard-label {{
                color: #94A3B8;
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 1.5px;
            }}

            .main-score {{
                color: #F8FAFC;
                font-size: clamp(42px, 6vw, 68px);
                font-weight: 800;
                margin-top: 8px;
                line-height: 1.2;
            }}

            .target-text {{
                color: #CBD5E1;
                font-size: 15px;
                margin-top: 8px;
            }}

            .scoreboard-divider {{
                border-top: 1px solid #34465A;
                margin: 22px 0;
            }}

            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 12px;
                margin-top: 14px;
            }}

            .score-stat {{
                background: rgba(255,255,255,0.04);
                border: 1px solid #34465A;
                border-radius: 12px;
                padding: 16px;
                min-width: 0;
            }}

            .score-stat-value {{
                color: #F8FAFC;
                font-size: 30px;
                font-weight: 800;
            }}

            .score-stat-label {{
                color: #94A3B8;
                font-size: 11px;
                margin-top: 5px;
                letter-spacing: 0.5px;
            }}

            .pressure-badge {{
                display: inline-block;
                padding: 8px 14px;
                border-radius: 30px;
                font-size: 13px;
                font-weight: 700;
                margin-top: 12px;
            }}

            .pressure-comfortable {{
                background: #123C2A;
                color: #86EFAC;
            }}

            .pressure-increasing {{
                background: #403417;
                color: #FDE68A;
            }}

            .pressure-high {{
                background: #48291B;
                color: #FDBA74;
            }}

            .pressure-critical {{
                background: #471D27;
                color: #FDA4AF;
            }}

            .pressure-default {{
                background: #263548;
                color: #CBD5E1;
            }}

            @media (max-width: 500px) {{
                .scoreboard {{
                    padding: 18px;
                }}

                .stats-grid {{
                    grid-template-columns: 1fr;
                }}
            }}

            </style>

            <div class="scoreboard">

                <div class="scoreboard-label">
                    CURRENT SCORE
                </div>

                <div class="main-score">
                    {current_score}
                    <span style="color:#22C55E">
                        / {target}
                    </span>
                </div>

                <div class="target-text">
                    Target: {target} runs
                    &nbsp; | &nbsp;
                    Overs: {current_overs}
                </div>

                <div class="scoreboard-divider"></div>

                <div class="scoreboard-label">
                    WHAT THE BATTING TEAM NEEDS
                </div>

                <div class="stats-grid">

                    <div class="score-stat">
                        <div class="score-stat-value">
                            {metrics['runs_required']}
                        </div>
                        <div class="score-stat-label">
                            RUNS REQUIRED
                        </div>
                    </div>

                    <div class="score-stat">
                        <div class="score-stat-value">
                            {metrics['balls_remaining']}
                        </div>
                        <div class="score-stat-label">
                            BALLS REMAINING
                        </div>
                    </div>

                    <div class="score-stat">
                        <div class="score-stat-value">
                            {metrics['wickets_remaining']}
                        </div>
                        <div class="score-stat-label">
                            WICKETS REMAINING
                        </div>
                    </div>

                </div>

                <div style="margin-top:22px;">

                    <div class="scoreboard-label">
                        MATCH PRESSURE
                    </div>

                    <div class="pressure-badge {pressure_class}">
                        {pressure}
                    </div>

                </div>

            </div>
            """

            # FIX: Render scoreboard as HTML, not Markdown.
            st.html(scoreboard_html)

            # ==========================================
            # PROGRESS TOWARDS TARGET
            # ==========================================

            st.markdown("**Progress towards the target**")

            progress = min(
                max(current_runs / target, 0.0),
                1.0
            )

            st.progress(progress)

            st.caption(
                f"{current_runs} of {target} target runs scored "
                f"({progress * 100:.1f}%)."
            )

            # ==========================================
            # MATCH STATUS
            # ==========================================

            st.write(
                f"**Match Status:** {metrics['status']}"
            )

            # ==========================================
            # METRIC EXPLANATIONS
            # ==========================================

            st.divider()

            st.subheader("📊 Understand the Match Statistics")

            st.caption(
                "Important numbers that explain the current chase."
            )

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "🏃 Runs Required",
                    metrics["runs_required"]
                )

                st.caption(
                    "How many more runs the batting team needs "
                    "to reach the target."
                )

            with col2:

                st.metric(
                    "⏳ Balls Remaining",
                    metrics["balls_remaining"]
                )

                st.caption(
                    "How many legal deliveries are left."
                )

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "🏏 Wickets Remaining",
                    metrics["wickets_remaining"]
                )

                st.caption(
                    "How many more batters can get out before "
                    "the innings ends."
                )

            with col2:

                st.metric(
                    "📈 Current Run Rate",
                    (
                        f"{metrics['current_run_rate']:.2f}"
                        if metrics["current_run_rate"] is not None
                        else "Not available"
                    )
                )

                st.caption(
                    "Average runs scored per over so far."
                )

            st.metric(
                "🎯 Required Run Rate",
                (
                    f"{metrics['required_run_rate']:.2f}"
                    if metrics["required_run_rate"] is not None
                    else "Not available"
                )
            )

            st.caption(
                "Average runs per over needed from now on "
                "to reach the target."
            )

            # ==========================================
            # BEGINNER CRICKET GLOSSARY
            # ==========================================

            with st.expander(
                "💡 New to cricket? Understand these terms"
            ):

                st.markdown(
                    """
                    **Runs Required**

                    The number of additional runs the batting team
                    needs to reach the target.

                    **Balls Remaining**

                    A standard T20 innings has a maximum of 120
                    legal deliveries (20 overs of 6 legal balls).

                    **Wickets Remaining**

                    A team has 10 wickets available in a standard
                    innings. Once all 10 are lost, the innings ends.

                    **Current Run Rate (CRR)**

                    The average number of runs scored per over so far.

                    **Required Run Rate (RRR)**

                    The average number of runs per over needed for
                    the rest of the innings to reach the target.

                    **Example:**

                    If a team needs 48 runs from 24 balls, it needs
                    to score an average of 12 runs per over.
                    """
                )

            st.caption(
                "Pressure categories use preliminary prototype rules, "
                "not validated cricket standards."
            )

            # ==========================================
            # CHECK WHETHER THE CHASE IS ACTIVE
            # ==========================================

            chase_is_active = (
                metrics["runs_required"] > 0
                and metrics["balls_remaining"] > 0
                and metrics["wickets_remaining"] > 0
            )

            if not chase_is_active:

                st.divider()

                st.info(
                    "Historical chase comparisons are unavailable "
                    "because this innings has reached a terminal state."
                )

            else:

                # ==========================================
                # LAYER 2: HISTORICAL CONTEXT ENGINE
                # ==========================================

                st.divider()

                st.header("📚 Similar Historical Situations")

                st.caption(
                    "Explore real situations from previous women's "
                    "T20 matches that had similar match conditions."
                )

                with st.spinner(
                    "Searching historical cricket situations..."
                ):

                    historical_situations = find_similar_situations(
                        current_runs_required=metrics["runs_required"],
                        current_balls_remaining=metrics["balls_remaining"],
                        current_wickets_remaining=metrics["wickets_remaining"],
                        limit=5
                    )

                if historical_situations:

                    st.success(
                        f"Found {len(historical_situations)} "
                        "similar historical situations."
                    )

                    st.caption(
                        "The examples below come from a dataset "
                        "of women's T20 matches."
                    )

                    for index, state in enumerate(
                        historical_situations,
                        start=1
                    ):

                        with st.expander(
                            f"Historical Match {index} — "
                            f"{state['batting_team']}"
                        ):

                            col1, col2 = st.columns(2)

                            with col1:

                                st.write(
                                    f"**Match ID:** {state['match_id']}"
                                )

                                st.write(
                                    f"**Date:** {state['date']}"
                                )

                                st.write(
                                    f"**Batting Team:** "
                                    f"{state['batting_team']}"
                                )

                            with col2:

                                st.write(
                                    f"**Runs Required:** "
                                    f"{state['runs_required']}"
                                )

                                st.write(
                                    f"**Balls Remaining:** "
                                    f"{state['balls_remaining']}"
                                )

                                st.write(
                                    f"**Wickets Remaining:** "
                                    f"{state['wickets_remaining']}"
                                )

                            st.caption(
                                f"Similarity distance: "
                                f"{state['similarity_distance']}"
                            )

                else:

                    st.warning(
                        "No similar historical situations were found."
                    )

                st.caption(
                    "Similarity distance measures numerical similarity. "
                    "It is not a win probability or match prediction."
                )

                # ==========================================
                # LAYER 3: EXPLAINABLE AI COACH
                # ==========================================

                st.divider()

                st.header("🤖 Your AI Match Coach")

                st.html(
                    """
                    <div style="
                        background: linear-gradient(135deg, #152A2B, #13212C);
                        border: 1px solid #285044;
                        border-radius: 16px;
                        padding: 20px;
                        margin-bottom: 14px;
                    ">
                        <div style="
                            color: #86EFAC;
                            font-size: 18px;
                            font-weight: 700;
                        ">
                            Your cricket learning companion
                        </div>

                        <div style="
                            color: #CBD5E1;
                            margin-top: 6px;
                        ">
                            Let's break down this match situation
                            in simple language.
                        </div>
                    </div>
                    """
                )

                with st.spinner(
                    "Your AI coach is preparing an explanation "
                    "using match statistics and historical context..."
                ):

                    explanation, attempts = generate_historical_explanation(
                        metrics,
                        historical_situations
                    )

                if explanation.startswith("Sorry, MatchIQ"):

                    st.warning(explanation)

                else:

                    st.markdown(explanation)

                    st.caption(
                        "Educational explanation only. "
                        "Historical similarities do not predict "
                        "future match outcomes or provide tactical advice."
                    )

        except ValueError as error:

            st.error(
                f"Invalid match information: {error}"
            )

        except Exception as error:

            st.error(
                "Something went wrong while analysing the match. "
                "Please check the terminal for details."
            )

            print("Application error:", error)
