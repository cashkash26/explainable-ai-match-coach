# MatchIQ Pressure Levels

## Purpose
This document explains how MatchIQ classifies pressure during a cricket run chase.

MatchIQ uses Required Run Rate (RRR) to assign one of four pressure categories. These categories help beginners understand the mathematical difficulty of the remaining scoring requirement.

## 1. What is match pressure?
In MatchIQ, pressure is a simplified classification of the scoring rate required to reach the target.

It is based on how many runs are required and how many legal deliveries remain.

A higher Required Run Rate means the batting team needs to score at a faster average rate from the remaining deliveries.

Important: MatchIQ's pressure classification is a prototype interpretation of match statistics. It does not measure a batter's emotions or psychological state.

## 2. MatchIQ's four pressure categories

MatchIQ currently uses four categories:

### Comfortable
Condition: Required Run Rate is less than or equal to 6.

Meaning:
The required average scoring rate is relatively low according to MatchIQ's prototype thresholds.

### Increasing Pressure
Condition: Required Run Rate is greater than 6 and less than or equal to 9.

Meaning:
The required average scoring rate is higher than the Comfortable category.

### High Pressure
Condition: Required Run Rate is greater than 9 and less than or equal to 13.

Meaning:
The batting team needs a relatively high average scoring rate from the remaining deliveries.

### Critical
Condition: Required Run Rate is greater than 13.

Meaning:
The required average scoring rate is above MatchIQ's highest prototype threshold.

## 3. Classification table

| Required Run Rate | MatchIQ category |
|---|---|
| RRR ≤ 6 | Comfortable |
| 6 < RRR ≤ 9 | Increasing pressure |
| 9 < RRR ≤ 13 | High pressure |
| RRR > 13 | Critical |

These boundaries are inclusive exactly as shown.

## 4. Examples

### Example A: Comfortable
- Runs required: 30
- Balls remaining: 36
- RRR: 5.00
- Category: Comfortable

Explanation:
The team needs to score at an average rate of five runs per over to reach the target.

### Example B: Increasing Pressure
- Runs required: 40
- Balls remaining: 24
- RRR: 10.00
- Category: High pressure

Note: This example demonstrates that a required rate of 10 belongs to High pressure, not Increasing pressure.

### Example C: High Pressure
- Runs required: 48
- Balls remaining: 24
- RRR: 12.00
- Category: High pressure

Explanation:
The team needs to score at an average rate of 12 runs per over.

### Example D: Critical
- Runs required: 30
- Balls remaining: 12
- RRR: 15.00
- Category: Critical

Explanation:
The team needs to score at an average rate of 15 runs per over.

## 5. How does MatchIQ calculate pressure?
MatchIQ follows this sequence:

1. Calculate runs required.
2. Calculate legal balls remaining.
3. Calculate Required Run Rate.
4. Compare RRR against the prototype thresholds.
5. Assign the corresponding pressure category.

The classification uses RRR only.

## 6. Why are wickets remaining separate?
Wickets remaining are important context, but they are not currently part of the pressure classification formula.

For example:

Situation A:
- RRR: 12
- Wickets remaining: 8

Situation B:
- RRR: 12
- Wickets remaining: 2

Both situations receive the same RRR-based pressure classification: High pressure.

However, their wickets remaining differ significantly.

MatchIQ should explain both metrics separately rather than claiming they represent identical match situations.

## 7. Are these official cricket pressure levels?
No.

Comfortable, Increasing pressure, High pressure and Critical are MatchIQ's own prototype categories.

They are not official ICC or MCC classifications.

The thresholds have not yet been validated through expert review or controlled beginner-user experiments.

## 8. Important limitations
- RRR does not measure psychological pressure.
- The categories do not predict whether a team will win or lose.
- The classification does not incorporate wickets remaining.
- The thresholds are design choices and may need adjustment after user research.
- Historical frequency within a category does not prove that the category predicts match outcomes.

## 9. MatchIQ explanation rules
MatchIQ must:
- Use the pressure category supplied by the Match Intelligence Engine.
- Explain that the categories are prototype classifications.
- Explain the underlying Required Run Rate.
- Display wickets remaining separately.
- Avoid claiming that a category guarantees a particular outcome.
- Avoid converting a pressure classification into batting or bowling advice.
- Avoid presenting the categories as official cricket terminology.

## 10. Sources and implementation
- MatchIQ pressure classification: `match_engine/pressure.py`
- MatchIQ calculations: `match_engine/calculations.py`
- MatchIQ historical data: `data/processed/chase_states.csv`

The Python implementation is the authoritative source for pressure classification. This document explains its behaviour in beginner-friendly language.