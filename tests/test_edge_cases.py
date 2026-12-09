
import pytest

from match_engine.calculations import calculate_match_metrics


def test_target_already_reached():
    metrics = calculate_match_metrics(
        target=160,
        current_runs=160,
        wickets_lost=5,
        balls_bowled=90
    )

    assert metrics["status"] == "Target reached"
    assert metrics["runs_required"] == 0
    assert metrics["required_run_rate"] is None
    assert metrics["pressure"] == "Not applicable"


def test_all_wickets_lost():
    metrics = calculate_match_metrics(
        target=160,
        current_runs=100,
        wickets_lost=10,
        balls_bowled=90
    )

    assert metrics["status"] == "All out"
    assert metrics["wickets_remaining"] == 0
    assert metrics["runs_required"] == 60
    assert metrics["pressure"] == "Not applicable"


def test_innings_completed_with_balls_remaining_zero():
    metrics = calculate_match_metrics(
        target=160,
        current_runs=140,
        wickets_lost=5,
        balls_bowled=120
    )

    assert metrics["status"] == "Innings completed"
    assert metrics["balls_remaining"] == 0
    assert metrics["runs_required"] == 20
    assert metrics["required_run_rate"] is None


def test_first_ball_of_innings():
    metrics = calculate_match_metrics(
        target=160,
        current_runs=0,
        wickets_lost=0,
        balls_bowled=0
    )

    assert metrics["status"] == "In progress"
    assert metrics["current_run_rate"] is None
    assert metrics["balls_remaining"] == 120
    assert metrics["runs_required"] == 160


def test_rejects_more_balls_than_t20_limit():
    with pytest.raises(ValueError):
        calculate_match_metrics(
            target=160,
            current_runs=100,
            wickets_lost=2,
            balls_bowled=121
        )


def test_rejects_negative_balls_bowled():
    with pytest.raises(ValueError):
        calculate_match_metrics(
            target=160,
            current_runs=100,
            wickets_lost=2,
            balls_bowled=-1
        )


def test_rejects_invalid_wickets():
    with pytest.raises(ValueError):
        calculate_match_metrics(
            target=160,
            current_runs=100,
            wickets_lost=11,
            balls_bowled=60
        )
