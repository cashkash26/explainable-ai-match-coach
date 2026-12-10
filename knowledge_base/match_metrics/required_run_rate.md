# Required Run Rate in Cricket

## Purpose
This document explains Required Run Rate (RRR), which measures the average scoring rate a batting team needs from its remaining legal deliveries to reach the target.

MatchIQ uses RRR as an important indicator when explaining the pressure of a run chase.

## 1. What is Required Run Rate?
Required Run Rate, commonly called RRR, is the average number of runs per over that a team needs to score from the remaining deliveries to reach its target.

For example:

- Target: 160
- Current score: 130
- Runs required: 30
- Balls remaining: 12

The team needs 30 runs from its remaining 12 legal deliveries.

Since 12 legal deliveries equal 2 overs:

RRR = 30 / 2 = 15.00

The team needs to score at an average rate of 15 runs per over.

## 2. How is Required Run Rate calculated?

Formula:

RRR = Runs required / Overs remaining

Since cricket overs are based on six legal deliveries:

RRR = (Runs required × 6) / Balls remaining

Example:

- Runs required: 48
- Balls remaining: 24
- Overs remaining: 24 / 6 = 4

RRR = 48 / 4 = 12.00

The team needs an average of 12 runs per over.

## 3. What does a high Required Run Rate mean?
A high RRR means the batting team needs to score runs at a faster average rate from the remaining deliveries.

A low RRR means the required average scoring rate is lower.

However, a high RRR does not automatically mean that the team will lose, and a low RRR does not guarantee that the team will win.

RRR describes the mathematical scoring requirement, not the eventual match outcome.

## 4. Why does Required Run Rate increase?
RRR can increase when:
- The batting team scores fewer runs than its required scoring pace.
- Legal deliveries are completed without enough runs being added.
- The number of remaining legal deliveries decreases while runs are still required.

Example:

Initially:
- Runs required: 30
- Balls remaining: 18
- RRR = (30 × 6) / 18 = 10.00

After one legal delivery with no runs:
- Runs required: 30
- Balls remaining: 17
- RRR = (30 × 6) / 17 = 10.59

The required scoring rate has increased because one legal delivery was used without reducing the runs required.

## 5. Why can Required Run Rate decrease?
RRR can decrease when the batting team scores enough runs relative to the deliveries used.

Example:

Initially:
- Runs required: 30
- Balls remaining: 18
- RRR = 10.00

After one legal delivery resulting in a boundary:
- Runs required: 26
- Balls remaining: 17
- RRR = (26 × 6) / 17 = 9.18

The required scoring rate has decreased.

## 6. What happens after a wide or no-ball?
A wide or no-ball can add runs without using a legal delivery.

Example:

- Runs required: 30
- Balls remaining: 12
- A wide adds one extra run.
- New runs required: 29.
- Balls remaining: 12.

New RRR = (29 × 6) / 12 = 14.50

The required scoring rate decreases because the team score increases while the number of legal balls remaining stays the same.

## 7. How MatchIQ interprets pressure

MatchIQ currently uses these prototype pressure categories based on Required Run Rate:

| Required Run Rate | MatchIQ pressure category |
|---|---|
| 6 or below | Comfortable |
| Above 6 to 9 | Increasing pressure |
| Above 9 to 13 | High pressure |
| Above 13 | Critical |

These thresholds are prototype classification rules, not officially recognised cricket standards.

They have not yet been validated against expert assessments or beginner-user research.

## 8. Why are wickets remaining displayed separately?
RRR describes the required scoring rate, but it does not account for wickets remaining.

For example:

Situation A:
- Runs required: 30
- Balls remaining: 12
- Wickets remaining: 8

Situation B:
- Runs required: 30
- Balls remaining: 12
- Wickets remaining: 2

Both situations have the same RRR, but the number of remaining wickets differs.

MatchIQ displays wickets remaining separately rather than automatically combining it with the RRR-based pressure category.

## 9. What happens when no balls remain?
If balls remaining is zero and runs are still required, RRR cannot be calculated using the standard formula.

MatchIQ should treat this as a completed or expired chase situation, not produce an ordinary numerical RRR.

If the target has already been reached, the chase is complete.

## 10. MatchIQ explanation rules
MatchIQ must:
- Use runs required and legal balls remaining supplied by the Match Intelligence Engine.
- Calculate RRR using legal deliveries.
- Explain RRR as a required average scoring rate, not a prediction.
- Describe pressure categories as MatchIQ prototype classifications.
- Display wickets remaining separately.
- Never assume that a particular RRR guarantees a win or loss.
- Never turn a mathematical requirement into a tactical batting or bowling recommendation.

## 11. Sources and scope
- MatchIQ Match Intelligence Engine: `match_engine/calculations.py`
- MatchIQ pressure classification: `match_engine/pressure.py`
- MatchIQ historical dataset pipeline: `data_pipeline/`
- MCC, Laws of Cricket: https://www.lords.org/mcc/the-laws-of-cricket

The Python Match Intelligence Engine is the authoritative source for numerical calculations. This document explains those calculations in beginner-friendly language.