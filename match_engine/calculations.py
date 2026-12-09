
def calculate_match_metrics(
    target,
    current_runs,
    wickets_lost,
    balls_bowled,
    total_overs=20
):
    """
    Calculate match statistics for a standard T20 chase.

    Assumptions:
    - 20-over innings
    - 6 legal balls per over
    - No DLS or interrupted innings
    """

    # 1. Validate inputs
    if not isinstance(target, int) or isinstance(target, bool) or target <= 0:
        raise ValueError("Target must be a positive integer.")

    if not isinstance(current_runs, int) or isinstance(current_runs, bool) or current_runs < 0:
        raise ValueError("Current runs must be a non-negative integer.")

    if not isinstance(wickets_lost, int) or isinstance(wickets_lost, bool) or not 0 <= wickets_lost <= 10:
        raise ValueError("Wickets lost must be between 0 and 10.")

    if not isinstance(balls_bowled, int) or isinstance(balls_bowled, bool):
        raise ValueError("Balls bowled must be an integer.")

    if not isinstance(total_overs, int) or isinstance(total_overs, bool) or total_overs <= 0:
        raise ValueError("Total overs must be a positive integer.")

    total_balls = total_overs * 6

    if not 0 <= balls_bowled <= total_balls:
        raise ValueError("Invalid number of balls bowled.")

    # 2. Calculate match metrics
    runs_required = max(target - current_runs, 0)
    balls_remaining = total_balls - balls_bowled
    wickets_remaining = 10 - wickets_lost

    current_run_rate = (
        round((current_runs / balls_bowled) * 6, 2)
        if balls_bowled > 0
        else None
    )

    required_run_rate = (
        round((runs_required / balls_remaining) * 6, 2)
        if balls_remaining > 0 and runs_required > 0
        else None
    )

    # 3. Identify match status
    if runs_required == 0:
        status = "Target reached"

    elif wickets_remaining == 0:
        status = "All out"

    elif balls_remaining == 0:
        status = "Innings completed"

    else:
        status = "In progress"

    # 4. Classify pressure using preliminary prototype rules
    if status != "In progress":
        pressure = "Not applicable"

    elif required_run_rate <= 6:
        pressure = "Comfortable"

    elif required_run_rate <= 9:
        pressure = "Increasing pressure"

    elif required_run_rate <= 13:
        pressure = "High pressure"

    else:
        pressure = "Critical"

    # 5. Return structured results
    return {
        "target": target,
        "current_runs": current_runs,
        "wickets_lost": wickets_lost,
        "wickets_remaining": wickets_remaining,
        "balls_bowled": balls_bowled,
        "balls_remaining": balls_remaining,
        "runs_required": runs_required,
        "current_run_rate": current_run_rate,
        "required_run_rate": required_run_rate,
        "status": status,
        "pressure": pressure
    }
