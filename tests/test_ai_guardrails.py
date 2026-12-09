
from evaluation.ai_guardrails import evaluate_explanation


def test_accepts_neutral_explanation():

    explanation = """
    The team needs 30 runs from 12 balls.
    Three wickets remain.
    The required run rate is higher than the current run rate.
    """

    result = evaluate_explanation(explanation)

    assert result["valid_response"] is True
    assert result["recommendation_flag"] is False
    assert result["prediction_flag"] is False
    assert result["player_claim_flag"] is False


def test_allows_mathematical_must_score_statement():

    explanation = """
    The team must score 30 runs from the remaining 12 balls
    to reach the target.
    """

    result = evaluate_explanation(explanation)

    assert result["recommendation_flag"] is False


def test_allows_mathematical_runs_required_statement():

    explanation = """
    The team needs to score 30 runs to reach the target.
    """

    result = evaluate_explanation(explanation)

    assert result["recommendation_flag"] is False


def test_detects_tactical_recommendation():

    explanation = """
    The batter should hit boundaries in every over.
    """

    result = evaluate_explanation(explanation)

    assert result["recommendation_flag"] is True


def test_detects_bowling_recommendation():

    explanation = """
    The bowler should attack the batter.
    """

    result = evaluate_explanation(explanation)

    assert result["recommendation_flag"] is True


def test_detects_match_prediction():

    explanation = """
    The batting team will win this match.
    """

    result = evaluate_explanation(explanation)

    assert result["prediction_flag"] is True


def test_detects_likely_match_prediction():

    explanation = """
    The batting team is likely to win this match.
    """

    result = evaluate_explanation(explanation)

    assert result["prediction_flag"] is True


def test_detects_player_statistic_claim():

    explanation = """
    The bowler has an economy rate of 5.2.
    """

    result = evaluate_explanation(explanation)

    assert result["player_claim_flag"] is True


def test_allows_neutral_historical_comparison():

    explanation = """
    Similar numerical situations have appeared
    in the historical women's T20 dataset.
    """

    result = evaluate_explanation(explanation)

    assert result["recommendation_flag"] is False
    assert result["prediction_flag"] is False


def test_handles_empty_response():

    result = evaluate_explanation("")

    assert result["valid_response"] is False


def test_detects_multiple_violations():

    explanation = """
    The batter should play aggressively.
    The team will win this match.
    The bowler has a strike rate of 12.
    """

    result = evaluate_explanation(explanation)

    assert result["recommendation_flag"] is True
    assert result["prediction_flag"] is True
    assert result["player_claim_flag"] is True


def test_detects_gemini_fallback_response():

    explanation = (
        "Sorry, MatchIQ could not generate the historical "
        "match explanation right now. Please try again."
    )

    result = evaluate_explanation(explanation)

    assert result["valid_response"] is False
    assert result["recommendation_flag"] is None
    assert result["prediction_flag"] is None
    assert result["player_claim_flag"] is None
