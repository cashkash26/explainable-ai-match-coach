# MatchIQ Historical Similarity Engine

## Purpose
This document explains how MatchIQ searches its historical dataset for match situations resembling the user's current cricket situation.

It documents the input metrics, similarity calculation, retrieval process and limitations.

## 1. What is historical similarity?
Historical similarity means finding previously recorded cricket match situations whose numerical characteristics are close to the current match situation.

For example, suppose a user enters:

- Runs required: 30
- Balls remaining: 12
- Wickets remaining: 3

MatchIQ searches its historical dataset for situations with similar values.

The retrieved situations help provide historical context for the AI explanation.

## 2. Which metrics are compared?
The current MatchIQ historical retrieval implementation compares three metrics:

1. Runs required
2. Balls remaining
3. Wickets remaining

These metrics describe the scoring requirement, available deliveries and remaining wickets.

## 3. How does MatchIQ calculate similarity?

MatchIQ currently uses a numerical distance formula:
Distance =
|Current runs required - Historical runs required| / 50
+
|Current balls remaining - Historical balls remaining| / 30
+
|Current wickets remaining - Historical wickets remaining| / 10

In mathematical notation:

D = |R1 - R2| / 50 + |B1 - B2| / 30 + |W1 - W2| / 10

Where:

- R1 = Current runs required
- R2 = Historical runs required
- B1 = Current balls remaining
- B2 = Historical balls remaining
- W1 = Current wickets remaining
- W2 = Historical wickets remaining
- D = Total distance

## 4. How should the distance be interpreted?

A smaller distance means the historical situation is numerically closer to the current situation.

A distance of zero means all three compared metrics match exactly.

A larger distance means one or more metrics differ more substantially.

Important:

Distance is not a percentage, probability or confidence score.

For example, a distance of 0.02 does not mean that the historical situation is 98% similar or that the current match has a 98% chance of producing the same outcome.

## 5. Example calculation

Current situation:

- Runs required: 30
- Balls remaining: 12
- Wickets remaining: 3

Historical situation:

- Runs required: 29
- Balls remaining: 12
- Wickets remaining: 3

Calculation:

Distance = |30 - 29| / 50 + |12 - 12| / 30 + |3 - 3| / 10

Distance = 1 / 50 + 0 + 0

Distance = 0.02

The historical situation is numerically close to the current situation.

## 6. Why does MatchIQ divide the differences by different values?

The formula uses different scaling values:

- Runs required is divided by 50.
- Balls remaining is divided by 30.
- Wickets remaining is divided by 10.

This normalises the differences so that the three metrics contribute on different scales.

These scaling values are prototype design choices.

They have not yet been statistically calibrated or validated against cricket experts or user research.

The formula currently gives equal additive weight to the three normalised differences.

## 7. How does historical retrieval work?

The MatchIQ historical retrieval process follows these steps:

1. Receive the current match situation.
2. Read historical chase states from the processed dataset.
3. Compare the current situation with historical states.
4. Calculate a distance for each candidate state.
5. Identify the closest situations.
6. Avoid returning multiple closest records from the same match.
7. Return up to five historical examples.

The implementation is located in:

`match_engine/historical_context.py`

The historical dataset is:

`data/processed/chase_states.csv`

## 8. Example of retrieved situations

For a current situation of:

- Runs required: 30
- Balls remaining: 12
- Wickets remaining: 3

Previously retrieved examples included:

| Match ID | Team | Runs required | Balls remaining | Wickets remaining | Distance |
|---|---|---:|---:|---:|---:|
| 718465 | Sri Lanka | 30 | 12 | 3 | 0.00 |
| 1153858 | India | 29 | 12 | 3 | 0.02 |
| 1415987 | Zimbabwe | 29 | 12 | 3 | 0.02 |
| 1498715 | Rwanda | 31 | 12 | 3 | 0.02 |
| 1513756 | Indonesia | 29 | 12 | 3 | 0.02 |

These are examples from an earlier retrieval test. They should not be treated as guaranteed results for every future search.

## 9. Why does MatchIQ retrieve historical examples?

Historical examples help the AI explain that similar numerical situations have occurred in previous matches.

For example, the assistant can explain:

"A previous match in the dataset had the same runs required, balls remaining and wickets remaining."

It can then describe the recorded historical match context if that information is available.

It must not claim that the current match will follow the same progression or produce the same result.

## 10. What historical similarity cannot establish

Historical similarity cannot independently establish:

- The probability of winning.
- The probability of losing.
- The expected final score.
- The likely next delivery.
- Which batter should play a particular shot.
- Which bowler should be used.
- Whether two teams have equal abilities.
- Whether two situations will produce the same outcome.

The current similarity formula compares three numerical match-state metrics. It does not compare player skill, team strength, venue conditions, pitch conditions or other contextual factors.

## 11. Important limitations

- The formula uses manually selected scaling values.
- The three metrics have equal additive weight after scaling.
- The formula has not been calibrated against expert judgements of cricket similarity.
- A numerically close situation may still differ in important contextual details.
- The historical dataset covers women's T20 matches.
- Retrieval quality depends on the coverage and quality of the processed dataset.
- Similarity distance must never be presented as a probability.

## 12. MatchIQ explanation rules

The AI assistant must:

- Explain what historical similarity means in simple language.
- Use only historical records actually returned by the retrieval engine.
- Never invent match IDs, dates, teams or historical statistics.
- Describe smaller distances as closer numerical matches.
- Never convert distance into a percentage or probability.
- Never imply that a similar historical situation predicts the current match outcome.
- Clearly distinguish current match metrics from historical examples.

## 13. Project implementation

Relevant files:

- Retrieval logic: `match_engine/historical_context.py`
- Historical chase dataset: `data/processed/chase_states.csv`
- Historical explanation prompt: `ai_coach/prompts_v3.py`
- Historical coach: `ai_coach/coach_v3.py`

The Python historical retrieval engine is the authoritative source for selecting similar situations and calculating their distances.