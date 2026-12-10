# MatchIQ | Explainable AI Match Coach

**An independent AI product prototype exploring how generative AI and historical match data can make T20 cricket easier to understand.**

[Repository](https://github.com/cashkash26/explainable-ai-match-coach)

---

## 1. Overview

MatchIQ is an AI-powered cricket match understanding tool designed to help beginner cricket viewers interpret situations during a T20 run chase.

A conventional scorecard displays runs, wickets, overs and run rates. MatchIQ adds a contextual explanation layer that connects these metrics and explains what they mean together.

The system combines:
- Deterministic cricket match calculations.
- Retrieval of comparable historical match situations.
- Gemini-powered, beginner-friendly explanations.
- Automated evaluation and reliability checks.

**Product principle:** Explain the match situation, not predict its outcome or prescribe definitive tactical decisions.

## 2. Product Opportunity

Beginners may understand individual scorecard values without fully understanding how they interact.

For example:
- What does the required run rate indicate?
- Why does the number of wickets remaining matter?
- Why can the same required run rate represent different match situations?
- How does the current situation compare with historical matches?

MatchIQ explores whether contextual, AI-generated explanations can help bridge this understanding gap.

This is an independent product hypothesis. It has not been validated using internal Hitwicket user data.

## 3. How It Works

MatchIQ has three principal components.

### A. Match Intelligence Engine

A deterministic Python engine that:
- Validates match inputs.
- Calculates runs required and balls remaining.
- Calculates current and required run rates.
- Classifies match pressure using prototype thresholds.
- Retrieves similar historical match situations.

### B. Explainable AI Coach

Uses Google's Gemini API to:
- Explain match metrics in beginner-friendly language.
- Connect different match variables.
- Explain relevant historical comparisons.
- Use retrieved cricket knowledge as supporting context.
- Avoid unsupported player claims, tactical recommendations and match outcome predictions.

### C. Evaluation and Reliability Layer

Assesses system behaviour through:
- Scenario-based evaluation.
- Prompt comparison.
- RAG answer-quality evaluation.
- Automated phrase-based guardrail checks.
- Human review of factual accuracy, clarity and usefulness.
- Response-time and retry logging.

### Architecture

```text
User enters match situation
          |
          v
    Input Validation
          |
          v
 Match Intelligence Engine
          |
          +------> Match Metrics
          |
          +------> Historical Retrieval
          |
          v
     Gemini AI Coach
          |
          +------> Retrieved Cricket Knowledge
          |
          v
    Guardrail Checks
          |
          v
 Beginner-friendly Explanation
          |
          v
 Evaluation and Reliability Logging
```

The match calculations are performed separately from the language model. This gives the AI structured inputs rather than relying on it to perform cricket arithmetic independently.

## 4. Historical Dataset and Analysis

The historical context engine uses women's T20 cricket data.

### Dataset preparation

| Processing stage | Volume |
|:---|---:|
| Source JSON files audited | 2,251 |
| Innings processed | 4,498 |
| Ball-by-ball records processed | 511,763 |
| Eligible matches | 2,217 |
| Historical chase states extracted | 232,225 |
| Match outcomes successfully joined | 2,217 / 2,217 |

Validation included checks on runs, wickets, legal deliveries and run-rate calculations.

### Historical outcome analysis

I also conducted match-level analysis using SQLite to investigate how wickets remaining and required run rate relate to historical chase outcomes.

| Outcome measure | Result |
|:---|---:|
| Eligible matches | 2,217 |
| Decisive matches | 2,196 |
| No-result matches | 8 |
| Tied matches | 13 |
| Chasing-team wins | 1,069 |
| Chasing-team losses | 1,127 |
| Overall chasing-team win rate among decisive matches | 48.68% |

### Key findings

**Finding 1 — Wickets remaining provide important context.**

At the 10-over checkpoint, the following historical win rates were observed:

| Wickets remaining | Wins | Matches | Win rate |
|:---|---:|---:|---:|
| 9–10 | 318 | 440 | 72.27% |
| 4–6 | 97 | 505 | 19.21% |

**Finding 2 — Required run rate and wickets should be interpreted together.**

Within the 6–8 runs-per-over required-rate category at 10 overs:

| Wickets remaining | Wins | Matches | Win rate |
|:---|---:|---:|---:|
| 9–10 | 61 | 100 | 61.00% |
| 4–6 | 16 | 101 | 15.84% |

**Product implication:** Required run rate alone does not communicate the full context of a chase. Match explanations should also consider wickets remaining.

These results are descriptive historical associations, not predictions or calibrated probabilities.

### Visual analysis

**Win rate by wickets remaining**

![Win rate by wickets remaining](visualizations/01_win_rate_by_wickets.svg)

**Win rate by pressure category**

![Win rate by pressure category](visualizations/02_win_rate_by_pressure.svg)

**Required run rate and wickets interaction**

![Required run rate and wickets heatmap](visualizations/03_rrr_wickets_heatmap.svg)

For the full methodology, checkpoint results, sample sizes and limitations, see [findings.md](findings.md).

### Analytical limitations

- The dataset contains women's T20 matches only.
- Checkpoint cohorts differ because some matches finish before later checkpoints.
- Small sample buckets can produce unstable win rates.
- The analysis is observational and does not establish causation.
- Required-run-rate categories are prototype thresholds, not universal cricket standards.
- Historical win rates must not be interpreted as predictions of future match outcomes.

## 5. AI Evaluation

The project includes scenario-based testing, prompt comparison, RAG evaluation and automated guardrail checks.

### Initial evaluation snapshot

| Evaluation measure | Result |
|:---|---:|
| Expected system actions | 10 / 10 |
| Abstention-reason checks | 3 / 3 |
| Exact concept coverage | 2 / 26 |
| Equivalent-aware concept coverage | 24 / 26 |
| Forbidden-claim pattern matches | 0 / 10 |
| Automated Python tests | 45 passed |

**Interpreting the results**

- Equivalent-aware concept coverage is 92.31%. It recognises semantically equivalent answers, not only exact wording.
- This is a concept-coverage measure, not a factual accuracy score.
- Forbidden-claim checks use phrase-based patterns and cannot guarantee detection of every contextual violation.
- The automated test suite covers implemented test cases, not every possible real-world situation.

These are prototype evaluation results, not guarantees of production reliability. Human review remains important.

## 6. Product Research and Validation

The project also includes exploratory product research and a proposed user-validation plan.

### Exploratory player-review research

A preliminary sample of 23 publicly visible Google Play and Apple App Store review records was collected.

Topics explored included:
- Perceived fairness.
- Matchmaking.
- Technical reliability.
- Progression and monetisation.
- Onboarding and gameplay.

Some entries are paraphrased summaries rather than verbatim quotations. The sample is not representative of the entire Hitwicket player base and does not establish a confirmed user problem.

### Planned beginner-user study

A formative study with five beginner participants is designed to compare three experiences:

| Variant | Experience |
|:---|:---|
| A | Conventional scorecard |
| B | Scorecard with predefined explanations |
| C | MatchIQ AI-generated explanations |

Proposed measures include comprehension, time to understand, clarity, usefulness and confidence.

**Status: Planned, not conducted. No user-study results or measured comprehension improvements are claimed.**

### Product documentation

| Document | Purpose |
|:---|:---|
| [Product opportunity](product_opportunity.md) | Problem hypothesis and exploratory research |
| [Product metrics and experiment](product_metrics_experiment.md) | Proposed success metrics and experiment design |
| [User test plan](user_test_plan.md) | Beginner-user testing methodology |
| [User test scenarios](user_test_scenarios.md) | Standardised scenarios and answer keys |
| [Historical findings](findings.md) | Data methodology and analytical results |

## 7. Technology Stack

| Area | Technology |
|:---|:---|
| Programming language | Python |
| Application interface | Streamlit |
| Generative AI | Google Gemini API |
| AI integration | Google Gen AI SDK |
| Historical analysis | SQLite |
| Data formats | CSV, JSON |
| Retrieval | Retrieval-Augmented Generation (RAG) |
| Testing | Pytest |
| Version control | Git, GitHub |

## 8. Run Locally

### Prerequisites
- Python installed.
- A Google Gemini API key.

### Step 1 — Clone the repository

```bash
git clone https://github.com/cashkash26/explainable-ai-match-coach.git
cd explainable-ai-match-coach
```

### Step 2 — Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure the API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Never commit your `.env` file or expose your API key.

### Step 5 — Run MatchIQ

```bash
python -m streamlit run app.py
```

## 9. Current Limitations and Future Work

| Current limitation | Potential next step |
|:---|:---|
| Women's T20 dataset only | Expand to additional formats and datasets |
| Uncalibrated historical similarity metric | Validate and improve retrieval distance |
| Prototype pressure thresholds | Evaluate thresholds across more match situations |
| Limited RAG evaluation set | Expand factuality and answer-quality testing |
| Phrase-based guardrails | Improve contextual evaluation and human review |
| Beginner comprehension hypothesis unvalidated | Conduct the planned usability study |
| No public deployment | Deploy and collect feedback |

MatchIQ does not currently provide tactical recommendations, predict match outcomes or integrate with Hitwicket.

## 10. Project Status

**Completed:** Historical data processing, SQLite analysis, match intelligence engine, AI explanation prototype, initial RAG evaluation, automated tests and product experiment design.

**Pending:** Beginner-user validation, broader reliability evaluation, retrieval calibration and public deployment.

The project follows an end-to-end AI product development approach:

**Explore a product opportunity → Analyse historical data → Design the experience → Build the prototype → Evaluate AI behaviour → Plan user validation.**

---

*MatchIQ is an independently developed AI Product Management portfolio project. It is not an official Hitwicket product or integration.*