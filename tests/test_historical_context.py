
from match_engine.historical_context import find_similar_situations


def get_test_results():
    return find_similar_situations(
        current_runs_required=30,
        current_balls_remaining=12,
        current_wickets_remaining=3,
        limit=5
    )


def test_returns_five_historical_situations():
    results = get_test_results()

    assert len(results) == 5


def test_historical_matches_are_unique():
    results = get_test_results()

    match_ids = [state["match_id"] for state in results]

    assert len(match_ids) == len(set(match_ids))


def test_results_are_sorted_by_similarity():
    results = get_test_results()

    distances = [
        state["similarity_distance"]
        for state in results
    ]

    assert distances == sorted(distances)


def test_exact_match_has_zero_distance():
    results = get_test_results()

    assert results[0]["similarity_distance"] == 0.0


def test_historical_results_contain_required_fields():
    results = get_test_results()

    required_fields = [
        "match_id",
        "date",
        "batting_team",
        "runs_required",
        "balls_remaining",
        "wickets_remaining",
        "similarity_distance"
    ]

    for state in results:
        for field in required_fields:
            assert field in state
