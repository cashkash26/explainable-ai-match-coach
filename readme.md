
# MatchIQ – Explainable AI Match Coach 🏏

MatchIQ is an AI-powered cricket match understanding tool designed to help beginner cricket players understand what is happening during a T20 run chase.

Instead of simply displaying a scorecard, MatchIQ combines deterministic match calculations, historical match-situation retrieval, and generative AI to explain match situations in simple language.

**Core idea:** Help beginners understand the numbers behind a cricket match without giving unsupported tactical advice or making predictions.

## 🎯 Problem Statement

Cricket scorecards contain useful information such as runs required, balls remaining, wickets remaining, and run rates.

However, beginners may struggle to understand:
- What the required run rate means.
- Why a team might be under pressure.
- How wickets remaining affect the match situation.
- How the current situation compares with historical match situations.

MatchIQ aims to bridge this understanding gap through beginner-friendly AI explanations.

## 👥 Target Users

Beginner cricket players and viewers who want to understand match situations beyond the scorecard.

## ⚙️ How MatchIQ Works

MatchIQ consists of three main components:

### 1. Match Intelligence Engine
A deterministic Python engine that:
- Validates match inputs.
- Calculates runs required and balls remaining.
- Calculates current and required run rates.
- Classifies match pressure using prototype thresholds.
- Retrieves similar historical match situations.

### 2. Explainable AI Coach
Uses Google's Gemini API to:
- Explain match metrics in beginner-friendly language.
- Describe why a match situation matters.
- Explain relevant historical comparisons.
- Avoid unsupported player claims, tactical recommendations, and match outcome predictions.

### 3. AI Evaluation System
Evaluates the quality and reliability of AI-generated explanations through:
- Scenario-based evaluation.
- Prompt comparison.
- Human review of factual accuracy, clarity, and usefulness.
- Automated phrase-based guardrail checks.
- Live reliability tracking, including response time and retry attempts.

## 🏗️ Architecture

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
          +------> Historical Situation Retrieval
          |
          v
Gemini AI Coach
          |
          v
AI Guardrail Checks
          |
          v
Beginner-friendly Explanation
          |
          v
Evaluation and Reliability Logging
```

## 📊 Dataset

The historical context engine uses a dataset of women's T20 cricket matches.

Dataset preparation:
- 2,251 source JSON match files audited.
- 2,217 eligible matches with valid second-innings targets.
- 232,225 historical chase-delivery states extracted.
- Validation checks performed on runs, wickets, legal deliveries, and run-rate calculations.

The dataset is used to retrieve similar historical match situations, not to predict match outcomes.
## 📈 Historical Match Analysis

Beyond building the match explanation engine, I conducted a match-level analysis of historical women's T20 chases using SQLite.

### Analysis scope

- 232,225 historical chase states.
- 2,217 eligible matches linked to their actual outcomes.
- 2,196 decisive matches used for the overall win-rate calculation.
- 1,069 chasing-team wins and 1,127 losses.
- Overall chasing-team win rate: **48.68%**.

### Key findings

**1. Wickets remaining provide important context**

At the 10-over checkpoint, historical win rates varied substantially depending on wickets remaining. For example, teams with 9–10 wickets remaining won 72.27% of decisive matches in that group, compared with 19.21% for teams with 4–6 wickets remaining.

**2. Pressure categories show different historical outcomes**

The prototype RRR categories showed different win rates across the 6-, 10- and 15-over checkpoints. These are descriptive associations, not validated prediction thresholds.

**3. RRR and wickets should be interpreted together**

Within the 6–8 required-run-rate band at 10 overs, historical win rates ranged from 15.84% with 4–6 wickets remaining to 61.00% with 9–10 wickets remaining.

This supports a product-design decision: MatchIQ should explain required run rate alongside wickets remaining, rather than treating RRR as a complete measure of match pressure.

### Visual analysis

**Win rate by wickets remaining**

![Win rate by wickets remaining](visualizations/01_win_rate_by_wickets.svg)

**Win rate by pressure category**

![Win rate by pressure category](visualizations/02_win_rate_by_pressure.svg)

**RRR and wickets interaction**

![RRR and wickets heatmap](visualizations/03_rrr_wickets_heatmap.svg)

Full methodology, checkpoint results, sample sizes and limitations: [Read the detailed analysis](findings.md).

### Analytical limitations

- The dataset contains women's T20 matches only.
- Checkpoint cohorts differ because some matches finish before later checkpoints.
- Small sample buckets can produce unstable win rates.
- The analysis is observational and does not establish causation.
- RRR categories are prototype thresholds, not universal cricket standards.
- Historical win rates are not predictions of future match outcomes.

## 🧪 AI Evaluation

The project includes:
- Multiple prompt versions and prompt comparison.
- Scenario-based testing.
- Automated guardrail checks.
- Human evaluation of AI explanations.
- Live API reliability and latency logging.

The current evaluation framework is a prototype. Automated phrase matching is heuristic-based and may produce false positives or miss contextual violations. Human review remains important.

## 🛠️ Technology Stack

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- CSV and JSON
- Pytest
- Git and GitHub

## 🚀 Running Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd explainable-ai-match-coach
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Never commit your `.env` file or expose your API key.

### 6. Run the application

```bash
python -m streamlit run app.py
```

## ⚠️ Current Limitations

- The historical dataset contains women's T20 matches and may not represent every cricket format or playing context.
- Similar historical situations do not imply similar outcomes.
- Pressure classification thresholds are prototype rules and require further validation.
- Historical retrieval uses a simple weighted distance metric that has not yet been calibrated.
- AI guardrails use phrase matching and are not a complete semantic safety system.
- AI explanations may require human review.
- The project does not provide tactical recommendations or predict match outcomes.

## 🔭 Future Improvements

- Retrieval-Augmented Generation (RAG) for grounded cricket knowledge explanations.
- Improved AI evaluation and regression testing.
- Automated testing and deployment through GitHub Actions.
- Latency and API cost optimisation.
- Beginner-user experiments to measure improvement in match understanding.
- Public deployment and user feedback collection.

## 📌 Project Status

An independently developed AI product prototype exploring explainable AI, cricket match intelligence, and responsible AI evaluation.

This is not an official integration with any cricket gaming company.

---

**Built as an AI Product Management portfolio project.**
