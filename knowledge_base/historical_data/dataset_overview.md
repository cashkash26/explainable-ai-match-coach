# MatchIQ Historical Dataset Overview

## Purpose
This document describes the historical cricket dataset used by MatchIQ.

It explains the dataset's coverage, structure, processing and intended use so that the AI assistant can accurately describe the historical evidence behind its explanations.

## 1. What is the MatchIQ historical dataset?
MatchIQ uses a ball-by-ball cricket dataset containing women's T20 match information.

The dataset is processed into individual match situations from the second innings of eligible matches.

These situations help MatchIQ find historical examples that resemble a user's current match situation.

## 2. Dataset coverage

The initial dataset audit identified:

- Raw JSON match files: 2,251
- Valid JSON files: 2,251
- Invalid JSON files: 0
- Innings represented: 4,498
- Recorded deliveries: 511,763
- Match format: T20
- Gender classification: Female

Important:

The dataset contains women's T20 matches. It should not automatically be described as exclusively Women's T20 International matches.

## 3. How was the historical chase dataset created?

The original match files were processed through a data pipeline.

The pipeline performed the following steps:

1. Read the raw JSON match files.
2. Extract innings and delivery-level information.
3. Identify the second innings of eligible matches.
4. Identify the target score for each chase.
5. Exclude Super Over situations.
6. Exclude innings without valid target information.
7. Calculate match metrics after each delivery.
8. Store the resulting chase situations in a processed CSV file.

The main processed historical dataset is:

`data/processed/chase_states.csv`

## 4. Final historical dataset size

After processing:

- Eligible matches: 2,217
- Historical chase states: 232,225
- Excluded states associated with Super Overs: 0
- Excluded states because of missing target information: 376

The resulting dataset contains 232,225 delivery-level match situations across 2,217 eligible matches.

A match can contribute multiple historical situations because a new state is recorded as the innings progresses.

## 5. What is a historical match state?

A historical match state represents the situation of a match at a particular point during a run chase.

It includes information such as:

- Match ID
- Match date
- Batting team
- Target score
- Current runs
- Runs required
- Legal balls completed
- Balls remaining
- Wickets lost
- Wickets remaining
- Current Run Rate
- Required Run Rate

These values allow MatchIQ to compare a current match situation with previously recorded situations.

## 6. What is a delivery-level dataset?

A delivery-level dataset records match information after individual deliveries.

For example, a hypothetical chase might progress as follows:

| State | Current score | Runs required | Balls remaining |
|---|---:|---:|---:|
| Initial state | 0 | 160 | 120 |
| After first legal ball | 1 | 159 | 119 |
| After second legal ball | 5 | 155 | 118 |
| After third legal ball | 5 | 155 | 117 |

Each row represents a different point in the match.

These are illustrative values, not actual historical match records.

## 7. Why does MatchIQ use historical match states?

Historical match states provide examples of situations that have occurred in previous matches.

For example, if a user enters:

- Runs required: 30
- Balls remaining: 12
- Wickets remaining: 3

MatchIQ can search its historical dataset for situations with similar values.

The AI assistant can then explain what those historical situations looked like.

## 8. What can historical data establish?

Historical data can establish:
- Whether similar numerical match situations occurred previously.
- Which historical matches contained those situations.
- What the recorded match metrics were at those points.
- How closely a historical situation matches the current numerical inputs.

Historical similarity does not establish that the current match will have the same outcome.

## 9. Dataset validation

The dataset pipeline included validation checks for:

- Legal delivery progression.
- Runs required.
- Required Run Rate.
- Current Run Rate.
- Wickets remaining.
- Negative or invalid match-state values.
- Super Over exclusion.

The final validation reported:

- 232,225 historical states.
- 2,217 eligible matches.
- Zero errors in the tested runs-required calculations.
- Zero errors in the tested legal-ball progression checks.

Some boundary states do not have a calculable Current Run Rate or Required Run Rate, such as states where no legal balls have been bowled or no balls remain.

## 10. Important dataset limitations

- The dataset contains women's T20 matches, not every cricket format.
- It does not represent all men's and women's cricket.
- It should not be assumed to contain only international matches.
- It contains historical match situations, not a complete model of every factor affecting a cricket match.
- Historical similarity is not a win probability.
- Historical examples should not be presented as predictions.

## 11. MatchIQ explanation rules

The AI assistant must:
- Describe the dataset as women's T20 historical data.
- Use the actual dataset counts documented here.
- Never invent historical match records.
- Never invent match outcomes or player statistics.
- Distinguish historical examples from predictions.
- Explain that the dataset is limited in format and coverage.
- Treat the processed historical dataset as the source of historical match-state examples.

## 12. Project files

Relevant project files:

- Raw match data: `data/raw/`
- Extracted delivery data: `data/processed/ball_by_ball_states.csv`
- Historical chase data: `data/processed/chase_states.csv`
- Data extraction pipeline: `data_pipeline/`
- Historical retrieval implementation: `match_engine/historical_context.py`

## Source and provenance note

This document describes the dataset audit and processing results recorded during MatchIQ development.

The original data provider, dataset licence and source URL should be documented separately using the actual acquisition records. Do not assume that the dataset is public-domain or unrestricted for redistribution.