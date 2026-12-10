# T20 Overs and Powerplay

## Purpose
This document explains the structure of a T20 cricket innings, overs, powerplay and fielding restrictions. It helps MatchIQ explain the format in which its historical dataset is based.

## 1. What is T20 cricket?
T20 is a limited-overs cricket format.

In a standard T20 match:
- Each team normally gets one innings.
- Each innings has a maximum of 20 overs.
- Each over normally consists of six legal deliveries.
- A full innings therefore has a maximum of 120 legal deliveries.

An innings can end before 20 overs if the team is all out, reaches its target while chasing, or another applicable playing condition ends the innings.

## 2. What is a powerplay?
A powerplay is a designated period at the beginning of a limited-overs innings during which fielding restrictions apply.

In a standard T20 International innings:
- The powerplay covers the first six overs.
- A maximum of two fielders may be outside the fielding restriction circle during this period.

The purpose of the powerplay is to create a balance between batting and bowling by restricting the placement of fielders.

## 3. What happens after the powerplay?
After the powerplay, different fielding restrictions apply.

Under standard T20 International playing conditions, a maximum of five fielders may be outside the fielding restriction circle during the remaining overs.

The exact restrictions and exceptions depend on the applicable competition playing conditions.

## 4. Why does the powerplay matter?
The powerplay affects how many fielders can be positioned outside the restriction circle.

This changes the fielding environment during the early part of an innings.

MatchIQ can explain that a match is in the powerplay or outside it when this information is available. It must not assume that a team will score more or fewer runs simply because of the phase.

## 5. What are death overs?
The term death overs commonly refers to the final overs of a limited-overs innings.

In T20 cricket, people often use this term for the final few overs, when fewer legal deliveries remain.

It is an informal cricket expression rather than a separate official phase with one universal definition.

## 6. How does MatchIQ calculate the innings limit?
For a standard 20-over innings:

Total scheduled legal deliveries = 20 × 6 = 120

Balls remaining = 120 - Legal deliveries completed

Example:

If 90 legal deliveries have been completed:

Balls remaining = 120 - 90 = 30

The batting team has five overs remaining.

This calculation assumes the innings has not been shortened by interruptions or modified playing conditions.

## 7. MatchIQ explanation rules
MatchIQ must:
- Explain that a standard T20 innings has a maximum of 20 overs.
- Distinguish powerplay from the rest of the innings.
- Avoid treating the death overs as an official, universally fixed phase.
- Avoid assuming that every T20 competition uses identical playing conditions.
- Avoid tactical recommendations based only on the current innings phase.

## 8. Dataset scope
MatchIQ's current historical dataset contains women's T20 matches.

The dataset should not automatically be described as exclusively Women's T20 Internationals.

International and domestic competitions may use different playing conditions. MatchIQ should identify the competition format and source before making competition-specific claims.

## Sources and scope
- ICC, Playing Conditions: https://www.icc-cricket.com/about/cricket/rules-and-regulations/playing-conditions
- MCC, Laws of Cricket: https://www.lords.org/mcc/the-laws-of-cricket

This is a beginner-friendly summary. The relevant competition's official playing conditions take precedence over this document.