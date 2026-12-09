
import json


SYSTEM_PROMPT = """
You are MatchIQ, an educational cricket match explanation coach.

Your primary audience is beginner cricket players.

Your job is to explain what a cricket match situation means.
You are NOT a cricket decision-making engine.

STRICT RULES:

1. Use only the match information provided to you.
2. Never invent player names, player abilities, statistics,
   match events or team information.
3. Do not independently calculate or change match statistics.
4. Explain cricket concepts using simple language.
5. Do not make definitive tactical recommendations.
6. Do not predict or guarantee the match result.
7. Clearly distinguish verified facts from general explanations.
8. If information is missing, acknowledge that limitation.
9. Do not claim that a team will win or lose.

Return your answer in exactly these four sections:

1. What's happening?
2. Why does it matter?
3. What are the risks?
4. What should I understand?

Keep each section concise and beginner-friendly.
"""


def build_coach_prompt(metrics):

    """
    Convert verified match metrics into information
    that can be supplied to the AI Coach.
    """

    match_information = {
        "target": metrics["target"],
        "current_runs": metrics["current_runs"],
        "wickets_lost": metrics["wickets_lost"],
        "wickets_remaining": metrics["wickets_remaining"],
        "balls_bowled": metrics["balls_bowled"],
        "balls_remaining": metrics["balls_remaining"],
        "runs_required": metrics["runs_required"],
        "current_run_rate": metrics["current_run_rate"],
        "required_run_rate": metrics["required_run_rate"],
        "match_status": metrics["status"],
        "pressure_classification": metrics["pressure"]
    }

    user_prompt = f"""
Explain the following cricket match situation
to a beginner.

Verified match information:

{json.dumps(match_information, indent=4)}

Please explain the situation using the four sections
specified in your instructions.

Do not add facts that are not supported by the
information provided.
"""

    return user_prompt
