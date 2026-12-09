
import pytest

from match_engine.calculations import calculate_match_metrics


def test_basic_match_calculation():
    result = calculate_match_metrics(
        target=160,
        current_runs=112,
        wickets_lost=5,
        balls_bowled=96
    )

    assert result["runs_required"] == 48
    assert result["balls_remaining"] == 24
    assert result["wickets_remaining"] == 5
    assert result["required_run_rate"] == 12
    assert result["current_run_rate"] == 7


def test_target_reached():
    result = calculate_match_metrics(
        target=160,
        current_runs=160,
        wickets_lost=4,
        balls_bowled=100
    )

    assert result["status"] == "Target reached"
    assert result["runs_required"] == 0
    assert result["pressure"] == "Not applicable"


def test_all_out():
    result = calculate_match_metrics(
        target=160,
        current_runs=120,
        wickets_lost=10,
        balls_bowled=90
    )

    assert result["status"] == "All out"
    assert result["wickets_remaining"] == 0


def test_innings_completed():
    result = calculate_match_metrics(
        target=160,
        current_runs=140,
        wickets_lost=5,
        balls_bowled=120
    )

    assert result["status"] == "Innings completed"
    assert result["balls_remaining"] == 0
    assert result["required_run_rate"] is None


def test_invalid_wickets():
    with pytest.raises(ValueError):
        calculate_match_metrics(
            target=160,
            current_runs=112,
            wickets_lost=11,
            balls_bowled=96
        )


def test_invalid_balls():
    with pytest.raises(ValueError):
        calculate_match_metrics(
            target=160,
            current_runs=112,
            wickets_lost=5,
            balls_bowled=121
        )
