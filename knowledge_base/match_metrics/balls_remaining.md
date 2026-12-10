# Balls Remaining in Cricket

## Purpose
This document explains how balls remaining are calculated in a cricket run chase. MatchIQ uses this metric to explain how many legal deliveries the batting team has left to reach its target.

## 1. What are balls remaining?
Balls remaining represent the number of legal deliveries available to the batting team before its scheduled innings limit is reached.

In a standard 20-over T20 innings, there are 120 scheduled legal deliveries.

## 2. How are balls remaining calculated?

Formula:

Balls remaining = Total scheduled legal deliveries - Legal deliveries completed

For a standard T20 innings:

Total scheduled legal deliveries = 20 × 6 = 120

Example:

- Legal deliveries completed: 90
- Total scheduled legal deliveries: 120
- Balls remaining: 120 - 90 = 30

The batting team has 30 legal deliveries remaining, equivalent to five overs.

## 3. What is a legal delivery?
A legal delivery counts towards the six deliveries required to complete an over.

Wides and no-balls generally do not count towards these six legal deliveries.

Therefore, the actual number of deliveries bowled may be greater than the number of legal deliveries completed.

## 4. Why do wides and no-balls matter?
Wides and no-balls can add runs to the team's score without using up one of its scheduled legal deliveries.

Example:

A team has 12 legal balls remaining.

The bowler delivers a wide.

The batting team receives an extra run, but still has 12 legal balls remaining, assuming no other event changes the match state.

## 5. Understanding cricket over notation
Cricket uses overs-and-balls notation, not ordinary decimal notation.

Examples:

- 5.0 overs = 30 legal deliveries.
- 5.1 overs = 31 legal deliveries.
- 5.2 overs = 32 legal deliveries.
- 5.3 overs = 33 legal deliveries.
- 6.0 overs = 36 legal deliveries.

For example, 17.3 overs means 17 complete overs and three additional legal deliveries.

It represents 105 legal deliveries, not 17.3 decimal overs.

## 6. Why do balls remaining matter?
Balls remaining help explain the time available to score the required runs.

Consider two situations:

Situation A:
- Runs required: 30
- Balls remaining: 30

Situation B:
- Runs required: 30
- Balls remaining: 12

Both teams need 30 runs, but Situation B has fewer legal deliveries available.

This difference affects the required run rate.

## 7. When can balls remaining be zero?
Balls remaining becomes zero when the scheduled legal deliveries have been completed.

An innings may also end earlier if the team is all out or reaches its target.

A completed innings should not be described as an active chase.

## 8. MatchIQ calculation rules
MatchIQ must:
- Count only legal deliveries when calculating balls remaining.
- Exclude wides and no-balls from legal delivery progression.
- Interpret cricket over notation correctly.
- Use the scheduled innings length supplied by the match context.
- Avoid assuming that every T20 innings always has 120 scheduled legal deliveries, because shortened matches may have a different limit.

## 9. Dataset and prototype scope
MatchIQ's current historical chase dataset primarily represents standard 20-over women's T20 innings.

The current prototype uses a 120-legal-delivery limit for its standard T20 chase calculations.

Competition interruptions and shortened innings require separate handling.

## Sources and scope
- MatchIQ Match Intelligence Engine: `match_engine/calculations.py`
- MatchIQ historical dataset pipeline: `data_pipeline/`
- MCC, Laws of Cricket: https://www.lords.org/mcc/the-laws-of-cricket

This document explains the current MatchIQ metric and its standard T20 prototype assumptions.