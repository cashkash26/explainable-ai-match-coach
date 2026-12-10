# MatchIQ — Historical Women's T20 Chase Analysis

## 1. Objective

The objective of this analysis is to understand how different match situations relate to the likelihood of a chasing team winning in women's T20 cricket.

The analysis focuses on three questions:

1. How does the chasing team's historical win rate vary as an innings progresses?
2. How does the number of wickets remaining relate to chase outcomes?
3. Does required run rate (RRR) alone adequately describe the pressure of a chase, or does wickets-in-hand context provide additional information?

The findings are intended to inform MatchIQ's Match Intelligence Engine, which explains cricket situations to beginner players and viewers.

**Important:** This is an independent analysis of historical women's T20 data. It does not use Hitwicket's internal data.

---

## 2. Dataset Overview

| Metric | Value |
|---|---:|
| Source | Historical women's T20 ball-by-ball JSON data |
| Raw JSON files processed | 2,251 |
| Valid JSON files | 2,251 |
| Invalid JSON files | 0 |
| Total innings | 4,498 |
| Ball-by-ball records | 511,763 |
| Eligible matches with chase states | 2,217 |
| Historical chase-state records | 232,225 |
| Matches successfully linked to outcomes | 2,217 / 2,217 |

The analysis database combines the processed chase-state dataset with match outcomes extracted from the original JSON files.

### Match outcome classification

| Outcome category | Matches |
|---|---:|
| Chasing team won | 1,069 |
| Chasing team lost | 1,127 |
| Tie | 13 |
| No result | 8 |
| Total | 2,217 |

The overall chasing-team win rate among decisive matches was:

**1,069 / 2,196 = 48.68%**

Tied and no-result matches are excluded from win-rate calculations.

---

## 3. Methodology

### Match outcome identification

Match outcomes were extracted from the original JSON match information, rather than inferred from individual ball-by-ball records.

The chasing team's result was determined by comparing the declared winner with the team batting in the chase.

Validation checks confirmed:

- No invalid winner records.
- No invalid chasing-team records.
- No inconsistent chase metadata.
- No unclassified matches.
- All 2,217 eligible chase matches successfully linked to their outcomes.

### Checkpoint analysis

Match situations were examined at three checkpoints:

- 6 overs completed: 36 legal balls.
- 10 overs completed: 60 legal balls.
- 15 overs completed: 90 legal balls.

One snapshot was selected per eligible match at each checkpoint, where a state existed at that exact number of completed legal balls.

Only decisive matches were included in win-rate calculations.

**Important limitation:** The number of matches available at each checkpoint differs. Some chases finish before later checkpoints. Therefore, win rates at different checkpoints should not be interpreted as a direct measure of the same teams becoming less likely to win over time.

---

## 4. Finding One — Overall Win Rates at Different Checkpoints

| Checkpoint | Matches | Wins | Losses | Win rate |
|---|---:|---:|---:|---:|
| 6 overs | 2,106 | 984 | 1,122 | 46.72% |
| 10 overs | 1,926 | 845 | 1,081 | 43.87% |
| 15 overs | 1,536 | 551 | 985 | 35.87% |

The observed win rates differ across checkpoints.

However, these checkpoints do not contain identical groups of matches. Early completed chases are absent from later checkpoints.

**Interpretation:** These figures describe the available match snapshots at each stage. They do not establish that the probability of winning necessarily declines as an innings progresses.

---

## 5. Finding Two — Wickets Remaining and Chase Outcomes

The number of wickets remaining is strongly associated with historical chase outcomes at the examined checkpoints.

### At 10 overs

| Wickets remaining | Matches | Wins | Win rate |
|---|---:|---:|---:|
| 10 | 120 | 91 | 75.83% |
| 9 | 320 | 227 | 70.94% |
| 8 | 509 | 283 | 55.60% |
| 7 | 408 | 145 | 35.54% |
| 6 | 266 | 71 | 26.69% |
| 5 | 165 | 22 | 13.33% |
| 4 | 74 | 4 | 5.41% |
| 3 | 42 | 2 | 4.76% |
| 2 | 17 | 0 | 0.00% |
| 1 | 5 | 0 | 0.00% |

The larger sample buckets show a substantial difference in historical win rates across wicket situations.

For example, teams with 9–10 wickets remaining had a combined win rate of 72.29% (318 wins from 440 matches), while teams with 4–6 wickets remaining had a combined win rate of 20.99% (97 wins from 462 matches).

**Interpretation:** Wickets remaining provide important context when explaining a chase. However, this is an association, not proof that wickets alone cause a particular outcome.

Small buckets, especially those with one or two wickets remaining, should be interpreted cautiously.

---

## 6. Finding Three — Evaluating MatchIQ's Pressure Categories

MatchIQ currently uses prototype RRR thresholds:

| Required run rate | MatchIQ classification |
|---|---|
| 0–6 | Comfortable |
| Above 6–9 | Increasing pressure |
| Above 9–13 | High |
| Above 13 | Critical |

These thresholds are prototype design choices, not established cricket standards.

To examine whether the categories correspond to different historical outcomes, win rates were calculated separately at each checkpoint.

### At 6 overs

| Pressure category | Matches | Wins | Win rate |
|---|---:|---:|---:|
| Comfortable | 945 | 763 | 80.74% |
| Increasing pressure | 758 | 208 | 27.44% |
| High | 346 | 12 | 3.47% |
| Critical | 55 | 0 | 0.00% |

### At 10 overs

| Pressure category | Matches | Wins | Win rate |
|---|---:|---:|---:|
| Comfortable | 748 | 630 | 84.22% |
| Increasing pressure | 601 | 197 | 32.78% |
| High | 420 | 16 | 3.81% |
| Critical | 155 | 0 | 0.00% |

### At 15 overs

| Pressure category | Matches | Wins | Win rate |
|---|---:|---:|---:|
| Comfortable | 435 | 388 | 89.20% |
| Increasing pressure | 313 | 141 | 45.05% |
| High | 323 | 21 | 6.50% |
| Critical | 464 | 0 | 0.00% |

### Interpretation

The observed win rates differ substantially across the four RRR categories at each checkpoint.

The results provide preliminary support for using RRR as one input into MatchIQ's explanation system.

However:

- These are descriptive results, not a formal predictive model.
- The categories contain a range of RRR values.
- Wickets remaining and match stage also matter.
- Zero observed wins in a category does not mean winning is impossible.
- The thresholds have not been validated on an independent dataset.

The thresholds should therefore remain configurable prototype thresholds rather than being presented as scientifically established pressure boundaries.

---

## 7. Finding Four — RRR and Wickets Must Be Interpreted Together

This analysis examines the relationship between RRR and wickets remaining at the 10-over checkpoint.

The purpose is to investigate whether situations with similar required run rates can have different historical outcomes depending on wickets remaining.

### Results

| RRR band | Wickets remaining | Matches | Wins | Win rate |
|---|---|---:|---:|---:|
| 0–6 | 1–3 | 7 | 2 | 28.57% |
| 0–6 | 4–6 | 116 | 73 | 62.93% |
| 0–6 | 7–8 | 368 | 313 | 85.05% |
| 0–6 | 9–10 | 257 | 242 | 94.16% |
| 6–8 | 1–3 | 11 | 0 | 0.00% |
| 6–8 | 4–6 | 101 | 16 | 15.84% |
| 6–8 | 7–8 | 221 | 94 | 42.53% |
| 6–8 | 9–10 | 100 | 61 | 61.00% |
| 8–10 | 1–3 | 12 | 0 | 0.00% |
| 8–10 | 4–6 | 115 | 7 | 6.09% |
| 8–10 | 7–8 | 144 | 17 | 11.81% |
| 8–10 | 9–10 | 39 | 13 | 33.33% |
| 10–12 | 1–3 | 12 | 0 | 0.00% |
| 10–12 | 4–6 | 66 | 0 | 0.00% |
| 10–12 | 7–8 | 106 | 4 | 3.77% |
| 10–12 | 9–10 | 24 | 1 | 4.17% |
| 12–14 | 1–3 | 10 | 0 | 0.00% |
| 12–14 | 4–6 | 48 | 0 | 0.00% |
| 12–14 | 7–8 | 45 | 0 | 0.00% |
| 12–14 | 9–10 | 12 | 0 | 0.00% |
| 14+ | 1–3 | 12 | 0 | 0.00% |
| 14+ | 4–6 | 58 | 0 | 0.00% |
| 14+ | 7–8 | 33 | 0 | 0.00% |
| 14+ | 9–10 | 7 | 0 | 0.00% |

### Key observation

Consider the 6–8 RRR band:

- 4–6 wickets remaining: 15.84% win rate.
- 7–8 wickets remaining: 42.53% win rate.
- 9–10 wickets remaining: 61.00% win rate.

The same broad RRR band contains substantially different historical win rates depending on the number of wickets remaining.

A similar pattern appears in the 8–10 RRR band.

### Product implication

A match explanation based only on required run rate would leave out important context.

MatchIQ should consider at least:

1. Runs required.
2. Balls remaining.
3. Required run rate.
4. Wickets remaining.
5. Current match stage.

The coach should explain how these factors relate to one another, rather than treating a single metric as the complete description of a match situation.

**Caution:** The RRR bands are ranges, not identical RRR values. These findings demonstrate differences between broad groups, not a controlled comparison of matches with exactly the same RRR. Some buckets also have small samples.

---

## 8. Implications for MatchIQ's Product Design

The analysis supports three product-design decisions.

### 1. Avoid single-metric explanations

MatchIQ should not describe a chase using RRR alone.

Two situations with similar RRR values may have different wicket resources and therefore deserve different explanations.

### 2. Make explanations beginner-friendly

Instead of simply saying:

"Required run rate is 9.5."

MatchIQ should explain what that number means in the context of the remaining balls and wickets.

The goal is to help beginners understand the situation, not just read another statistic.

### 3. Separate historical context from predictions

Historical win rates can help provide context, but they should not be presented as a guaranteed outcome or a prediction for the current match.

MatchIQ's current MVP explains situations. It does not provide definitive match predictions or batting recommendations.

---

## 9. Limitations

This analysis has several important limitations.

1. **Dataset scope:** The historical dataset contains women's T20 matches. Results should not automatically be generalised to men's cricket, other formats, or Hitwicket's game environment.

2. **Observational analysis:** The analysis identifies associations between match situations and outcomes. It does not establish causation.

3. **Checkpoint selection:** Matches that finish before a checkpoint cannot contribute a snapshot at that checkpoint. Therefore, checkpoint cohorts differ.

4. **Sample size:** Some combinations of RRR and wickets have relatively few matches. Small samples can produce unstable win rates.

5. **RRR bands:** The interaction analysis uses broad RRR ranges. It does not compare matches with exactly identical required run rates.

6. **Other match factors:** Batter quality, bowler quality, pitch conditions, venue, partnerships, boundaries, and other factors are not controlled for in this analysis.

7. **Pressure thresholds:** MatchIQ's RRR thresholds are prototype categories. They have not been calibrated or validated as universal cricket standards.

8. **Historical context is not prediction:** Similar historical situations do not guarantee similar outcomes.

---

## 10. Summary of Key Findings

| Finding | What the data suggests |
|---|---|
| Overall chase outcomes | 48.68% of decisive chases were won by the chasing team. |
| Wickets remaining | Historical win rates vary substantially across wicket situations. |
| RRR categories | Higher RRR categories were associated with lower historical win rates at the examined checkpoints. |
| RRR + wickets | Wickets remaining provide additional context within broad RRR bands. |
| Product implication | Match explanations should combine multiple match-state metrics rather than rely on RRR alone. |

### Final product insight

**A cricket scorecard tells a beginner what is happening. MatchIQ should help explain why the current situation matters.**

The historical analysis suggests that required run rate and wickets remaining should be interpreted together when explaining a chase.

This forms the analytical foundation for MatchIQ's beginner-focused Match Intelligence Engine.

---

*Prepared as an independent portfolio research project. Dataset scope: historical women's T20 cricket. All reported win rates are descriptive historical statistics, not predictive guarantees.*