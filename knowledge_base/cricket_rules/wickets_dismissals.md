# Wickets and Dismissals in Cricket

## Purpose
This document explains wickets, dismissals and wickets remaining in cricket. It helps MatchIQ explain how losing batters affects a team's remaining batting resources.

## 1. What is a dismissal?
A dismissal occurs when a batter is out under the Laws of Cricket.

A dismissed batter generally cannot continue batting in that innings, subject to specific exceptions in the playing conditions.

## 2. Common ways a batter can be dismissed

### Bowled
A batter is bowled when a legal delivery hits the stumps and dislodges at least one bail, subject to the Laws of Cricket.

### Caught
A batter is caught when a fielder catches the ball after it has touched the bat, without the ball touching the ground first, subject to the Laws of Cricket.

### Run out
A batter is run out when a fielder puts down a wicket while the batter is outside the relevant ground and no part of the batter's bat or person is grounded behind the popping crease, subject to the Laws of Cricket.

### LBW (Leg Before Wicket)
A batter may be given out LBW when the ball hits the batter's person rather than the bat and the conditions in the Laws of Cricket are satisfied.

### Stumped
A batter can be stumped when the wicketkeeper puts down the wicket while the batter is outside the relevant ground and is not attempting a run, subject to the Laws of Cricket.

### Hit wicket
A batter can be dismissed hit wicket if the batter breaks their own wicket in the circumstances specified by the Laws of Cricket.

## 3. What is a wicket lost?
A wicket lost means one batter has been dismissed and the batting team has lost one of its available wickets.

In a standard innings, a team normally has ten wickets available.

For example:
- 0 wickets lost: No batter has been dismissed.
- 3 wickets lost: Three batters have been dismissed.
- 7 wickets lost: Seven batters have been dismissed.

## 4. What are wickets remaining?
Wickets remaining represent how many of the team's available wickets have not yet been lost.

For a standard innings:

Wickets remaining = 10 - Wickets lost

Example:

If a team has lost 7 wickets:

Wickets remaining = 10 - 7 = 3

The team has three wickets remaining.

## 5. Why do wickets remaining matter?
Wickets remaining provide context about the batting team's remaining resources.

For example, consider two teams in similar situations:

- Team A needs 30 runs from 12 balls with 8 wickets remaining.
- Team B needs 30 runs from 12 balls with 2 wickets remaining.

Both teams need the same number of runs from the same number of legal deliveries, but their remaining wickets are different.

MatchIQ should explain this difference without claiming that either team will definitely win or lose.

## 6. When does an innings end?
A standard T20 innings can end when:
- The scheduled overs have been completed.
- The batting team loses all ten wickets.
- The target is reached.
- Another applicable playing condition causes the innings to end.

Some matches may have interruptions or special playing conditions that affect the innings.

## 7. Important exceptions
Not every event that looks like a dismissal counts as a wicket lost.

Examples include:
- Retired hurt: The batter may leave the field because of injury or illness. This is not automatically recorded as a wicket lost.
- Retired out: This is treated as a dismissal under the Laws of Cricket.
- Retired not out: This is not a dismissal.

The circumstances and official scoring classification matter.

## 8. MatchIQ explanation rules
MatchIQ must:
- Calculate wickets remaining from the number of wickets lost.
- Never count retired hurt as a wicket lost merely because the batter left the field.
- Explain wickets remaining as context, not as a direct prediction of match outcome.
- Avoid inventing batter abilities or claiming that a team has a guaranteed advantage because of its remaining wickets.

## Sources and scope
- MCC, Laws of Cricket: https://www.lords.org/mcc/the-laws-of-cricket
- ICC, Playing Conditions: https://www.icc-cricket.com/about/cricket/rules-and-regulations/playing-conditions

This document is a beginner-friendly summary. The official Laws and applicable competition playing conditions determine dismissal decisions and exceptions.