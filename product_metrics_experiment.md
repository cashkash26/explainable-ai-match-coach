
# MatchIQ: Product Metrics and Experiment Plan

## 1. Experiment Objective

Determine whether contextual, beginner-friendly explanations help users understand cricket match situations better than a conventional scorecard or fixed explanations.

The experiment will compare three experiences:

- A: Scorecard only.
- B: Scorecard with template-based explanations.
- C: Scorecard with AI-generated MatchIQ explanations.

The objective is to evaluate whether AI adds meaningful value beyond a simpler non-AI solution.

## 2. Target Audience

Beginner cricket viewers and cricket-game players who have limited experience interpreting match statistics.

An initial formative study will aim for 8–12 participants.

This sample is intended to identify usability issues and directional signals, not establish statistical significance or represent the wider player population.

## 3. North Star Metric

**Match Situation Comprehension Rate**

The percentage of users who correctly answer questions about a match situation after viewing the experience.

Example questions:

- How many runs are required?
- How many overs remain?
- What is the required run rate?
- Why do remaining wickets matter?

## 4. Primary Success Metric

### Comprehension Score

Each participant answers a fixed set of questions about a cricket match situation.

Score:

Correct answers / Total questions × 100

Compare comprehension across the three experiences.

The AI experience should demonstrate an improvement over both the scorecard-only and template-based experiences to justify the additional complexity of AI.

## 5. Secondary Metrics

| Metric | What it measures |
|---|---|
| Explanation usefulness | Whether users find the explanation helpful |
| Explanation clarity | Whether users understand the language |
| Follow-up question rate | Whether users need additional clarification |
| Task completion time | Time taken to interpret the situation |
| User confidence | How confident users feel about their answers |

## 6. Guardrail Metrics

| Guardrail | Why it matters |
|---|---|
| Factual accuracy | Prevent incorrect cricket explanations |
| Unsupported claims | Detect invented statistics or assumptions |
| Misleading certainty | Avoid presenting historical patterns as guaranteed outcomes |
| Response latency | Keep explanations practical to use |
| Cost per explanation | Ensure the AI experience is economically viable |

## 7. Experiment Design

### Experience A: Scorecard Only

Participants see the match situation and its numerical statistics.

### Experience B: Template-Based Explanation

Participants see the same match situation with explanations generated using predefined rules and templates.

### Experience C: AI Explanation

Participants see the same situation explained by MatchIQ using structured calculations, historical context and retrieval-grounded AI explanations.

All three experiences should use equivalent match situations and the same factual information.

The order of experiences should be varied where practical to reduce order effects.

## 8. Data Collection

For each participant and experience, record:

- Answers to comprehension questions.
- Time taken to complete the task.
- Perceived clarity.
- Perceived usefulness.
- Confidence in answers.
- Any incorrect or misleading explanation encountered.

Use anonymised participant IDs.

## 9. Decision Framework

These are proposed product decision rules, not results from a completed experiment.

**Continue testing if:**
- MatchIQ improves comprehension compared with scorecard-only.
- Users find explanations understandable and useful.
- No critical factual errors occur.

**Investigate further if:**
- Template explanations perform similarly to AI explanations.
- Users understand the numbers but do not find the additional explanation useful.
- AI explanations increase task completion time.

**Do not expand the feature if:**
- AI explanations introduce factual errors.
- Users become more confident without becoming more accurate.
- The additional AI cost does not create meaningful user value.

## 10. Product Decision Principle

AI should only be introduced when it creates measurable value beyond a simpler solution.

If a deterministic calculation or predefined explanation solves the user's problem equally well, prefer the simpler approach.

## 11. Experiment Limitations

- The proposed sample is small and exploratory.
- Results cannot establish population-wide preferences.
- Participants may behave differently in a real game environment.
- Comprehension immediately after an explanation does not establish long-term learning.
- No experiment results have been collected yet.

The experiment must be conducted before claiming that MatchIQ improves user comprehension.
