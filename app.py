
import streamlit as st

from match_engine.calculations import calculate_match_metrics
from match_engine.historical_context import find_similar_situations
from ai_coach.coach_v3 import generate_historical_explanation


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MatchIQ",
    page_icon="🏏",
    layout="centered"
)

st.title("🏏 MatchIQ")

st.subheader("Understand the game, one situation at a time.")

st.write(
    "Enter the current match situation to understand the match "
    "statistics and explore similar historical situations "
    "through your AI cricket coach."
)

st.divider()


# --------------------------------------------------
# MATCH INPUT FORM
# --------------------------------------------------

with st.form("match_input_form"):

    st.subheader("Enter Match Details")

    target = st.number_input(
        "Target runs",
        min_value=1,
        value=160,
        step=1
    )

    current_runs = st.number_input(
        "Current runs",
        min_value=0,
        value=112,
        step=1
    )

    wickets_lost = st.number_input(
        "Wickets lost",
        min_value=0,
        max_value=10,
        value=5,
        step=1
    )

    overs_completed = st.number_input(
        "Overs completed",
        min_value=0,
        max_value=20,
        value=16,
        step=1
    )

    balls_in_current_over = st.number_input(
        "Balls bowled in the current over",
        min_value=0,
        max_value=5,
        value=0,
        step=1
    )

    analyse_button = st.form_submit_button(
        "Analyse Match Situation"
    )


# --------------------------------------------------
# MATCH ANALYSIS
# --------------------------------------------------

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

            st.header("📊 Match Intelligence")

            st.write(
                f"**Match Status:** {metrics['status']}"
            )

            st.write(
                f"**Pressure Classification:** {metrics['pressure']}"
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "Runs Required",
                metrics["runs_required"]
            )

            col2.metric(
                "Balls Remaining",
                metrics["balls_remaining"]
            )

            col1.metric(
                "Wickets Remaining",
                metrics["wickets_remaining"]
            )

            col2.metric(
                "Current Run Rate",
                (
                    f"{metrics['current_run_rate']:.2f}"
                    if metrics["current_run_rate"] is not None
                    else "Not available"
                )
            )

            st.metric(
                "Required Run Rate",
                (
                    f"{metrics['required_run_rate']:.2f}"
                    if metrics["required_run_rate"] is not None
                    else "Not available"
                )
            )

            st.caption(
                "Pressure categories use preliminary prototype rules, "
                "not validated cricket standards."
            )

            # ==========================================
            # CHECK WHETHER THE CHASE IS STILL ACTIVE
            # ==========================================

            chase_is_active = (
                metrics["runs_required"] > 0
                and metrics["balls_remaining"] > 0
                and metrics["wickets_remaining"] > 0
            )

            if not chase_is_active:

                st.info(
                    "Historical chase comparisons are unavailable "
                    "because this innings has reached a terminal state."
                )

            else:

                # ==========================================
                # LAYER 2: HISTORICAL CONTEXT ENGINE
                # ==========================================

                st.divider()

                st.header("📚 Historical Match Context")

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
                        "These examples are retrieved from a dataset "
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

                            st.write(
                                f"**Match ID:** {state['match_id']}"
                            )

                            st.write(
                                f"**Date:** {state['date']}"
                            )

                            st.write(
                                f"**Batting Team:** {state['batting_team']}"
                            )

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

                            st.write(
                                f"**Similarity Distance:** "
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
                # LAYER 3: EXPLAINABLE AI COACH - VERSION C
                # ==========================================

                st.divider()

                st.header("🤖 Your AI Match Coach")

                with st.spinner(
                    "Your AI coach is preparing an explanation "
                    "using match statistics and historical context..."
                ):

                    # Updated function call:
                    # The function now returns explanation and attempts.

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
