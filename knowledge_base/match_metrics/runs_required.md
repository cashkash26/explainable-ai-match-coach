# Runs Required in Cricket

## Purpose
This document explains runs required during a cricket run chase. MatchIQ uses this metric to help beginners understand how many more runs a batting team needs to reach its target.

## 1. What are runs required?
Runs required represent the number of additional runs the batting team needs to score to reach the target.

For example:

- Target: 160 runs
- Current score: 100 runs
- Runs required: 60 runs

The batting team needs 60 more runs to reach the target.

## 2. How are runs required calculated?

Formula:

Runs required = Target - Current score

Example:

Target = 180

Current score = 125

Runs required = 180 - 125 = 55

The batting team needs another 55 runs to reach the target.

## 3. What happens when the target is reached?
When the batting team reaches the target, the chase is complete.

For example:

- Target: 160
- Current score: 160
- Runs required: 0

The team has reached the target.

A completed chase should not be described as an active run chase.

## 4. Runs required versus target
These two terms are different:

- Target: The score the chasing team needs to reach to win.
- Runs required: The additional runs needed from the team's current score.

Example:

If the target is 200 and the current score is 150:

- Target = 200
- Runs required = 50

## 5. Why do runs required matter?
Runs required show the remaining scoring requirement, but they do not explain the entire match situation.

For example, consider two situations:

Situation A:
- Runs required: 30
- Balls remaining: 30

Situation B:
- Runs required: 30
- Balls remaining: 12

Both teams need 30 runs, but the number of legal deliveries available is different.

MatchIQ should explain runs required alongside balls remaining and wickets remaining.

## 6. Runs required and extras
Runs added through extras contribute to the team's total score.

Therefore, when an extra run is awarded, runs required decrease even if the batter does not receive that run personally.

Example:

- Target: 160
- Current score: 130
- A wide adds one extra run.
- New score: 131
- New runs required: 29

## 7. MatchIQ explanation rules
MatchIQ must:
- Use the target and current team score supplied by the Match Intelligence Engine.
- Explain runs required as additional runs needed to reach the target.
- Distinguish runs required from the target itself.
- Avoid treating runs required as a prediction of the final score.
- Avoid giving batting or bowling recommendations based only on this metric.

## 8. Important limitation
Runs required alone do not indicate how difficult a chase is.

The number of legal deliveries remaining and wickets remaining provide additional context.

## Sources and scope
- MatchIQ Match Intelligence Engine: `match_engine/calculations.py`
- MCC, Laws of Cricket: https://www.lords.org/mcc/the-laws-of-cricket

This document describes MatchIQ's metric in the context of a run chase. It is a beginner-friendly explanation, not a prediction of match outcomes.