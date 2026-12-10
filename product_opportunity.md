
# MatchIQ: Product Opportunity

## 1. Product Context

MatchIQ is a beginner-friendly, explainable cricket match coach.

It uses structured match data, historical match situations and retrieval-grounded explanations to help users understand what is happening in a cricket match.

The goal is not to tell players what they must do. It is to explain the numbers and cricket concepts behind a match situation in simple language.

## 2. Problem Hypothesis

Cricket beginners and less experienced players may find it difficult to interpret changing match situations.

Metrics such as required run rate, current run rate, wickets remaining and match pressure can be difficult to understand in isolation.

A scorecard communicates what is happening numerically, but may not always help a beginner understand what those numbers mean in the context of a match.

**Hypothesis:** A beginner-friendly explanation layer could help users understand the significance of a match situation rather than simply displaying match statistics.

This is a product hypothesis to investigate, not a confirmed Hitwicket user problem.

## 3. Exploratory Player Review Research

A preliminary review sample of 23 publicly visible Google Play and Apple App Store review records was collected.

Recurring topics in the sample included:

- Perceived fairness of shot outcomes and displayed probabilities.
- Frustration with player progression and equipment.
- Crashes, disconnections and other technical issues.
- Matchmaking and monetisation concerns.
- Requests for clearer onboarding and gameplay understanding.

### Important limitations

- This is a small, non-representative sample of publicly visible reviews.
- Several entries are paraphrased summaries, not verbatim player quotations.
- The spreadsheet still contains some incomplete or inconsistent theme labels.
- Review frequency cannot establish how common an issue is among all Hitwicket players.
- Complaints about probability do not prove that the game engine is unfair or that users need an AI explanation feature.

The reviews are being used to explore possible product questions, not to claim a validated market need.

## 4. Proposed Product Opportunity

### Explainable Match Situations

MatchIQ could help beginners interpret a live or simulated cricket match situation through simple, contextual explanations.

For example:

**Match situation**
- 72 runs required
- 48 balls remaining
- 6 wickets remaining

Instead of showing only the scorecard, MatchIQ explains:

- What the required run rate means.
- How many runs per over are needed.
- Why the remaining wickets matter.
- How the current situation compares with similar historical situations.
- What the historical data can and cannot tell us.

The explanation should distinguish mathematical facts from historical observations and uncertainty.

## 5. Proposed User Experience

1. The user enters or selects a cricket match situation.
2. The Match Intelligence Engine calculates match metrics.
3. The system retrieves comparable historical situations.
4. The AI Coach explains the situation in beginner-friendly language.
5. The user can ask follow-up questions about unfamiliar cricket terms or metrics.

The system must not invent player statistics, make unsupported claims or present historical outcomes as guaranteed predictions.

## 6. Why MatchIQ?

The prototype combines three layers:

**Match Intelligence Engine**
- Calculates current run rate, required run rate, balls remaining, wickets remaining and pressure indicators.
- Uses structured match data rather than relying on an LLM for arithmetic.

**Explainable AI Coach**
- Explains cricket concepts and match situations in simple language.
- Uses retrieved information and structured calculations to ground explanations.

**Evaluation Layer**
- Tests answer quality, factual accuracy, reasoning, response time and cost.
- Tracks unsupported claims and recommendation-style language.

## 7. What Still Needs Validation?

Before treating this as a validated product opportunity, further research is required:

- Interview beginner cricket-game players.
- Test whether users understand match situations from a scorecard alone.
- Compare scorecard-only explanations with template-based and AI-generated explanations.
- Measure comprehension, usefulness and user preference.
- Check whether the feature improves understanding without introducing misleading explanations.

## 8. Scope and Limitations

- The historical analysis currently uses women's T20 match data.
- Historical similarity is not a calibrated prediction model.
- Pressure thresholds are experimental prototype thresholds, not established cricket standards.
- The prototype is independent and is not integrated with Hitwicket.
- No internal Hitwicket analytics, user research or product data has been accessed.
- The proposed opportunity remains a hypothesis until tested with users.

## 9. Product Principle

**Explain the situation. Show where the numbers come from. Communicate uncertainty. Never pretend to know more than the data supports.**
## 10. Positioning for Hitwicket

MatchIQ is an independent AI product prototype exploring how cricket-game experiences can become easier for beginners to understand.

Rather than building another commentary generator, MatchIQ focuses on explaining the reasoning behind match situations.

Its differentiators are:

- Transparent, deterministic match calculations.
- Comparisons with historical match situations.
- Beginner-friendly explanations grounded in retrieved cricket knowledge.
- Explicit communication of uncertainty and limitations.
- Evaluation of factual accuracy and explanation quality.

The project is not a claim that Hitwicket has a confirmed user problem or that this feature should necessarily be integrated into its product.

It demonstrates how I approach an AI product opportunity: identify a potential user need, build a working prototype, ground its outputs in data, evaluate its limitations and define how the experience should be validated.