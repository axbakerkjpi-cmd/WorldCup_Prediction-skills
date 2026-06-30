---
name: world-cup-predictor
description: Statistical World Cup match prediction using Bayesian inference and Poisson distribution, with real-time data from web search
skill_version: 1.0.0
tags: [sports, statistics, prediction, world-cup, bayesian, poisson]
author: Your Name
license: MIT
---

# World Cup Match Predictor

A statistical prediction system for FIFA World Cup matches using Bayesian theorem and Poisson distribution, incorporating real-time team performance data, injury reports, and historical head-to-head records.

## When to use this skill

Invoke this skill when the user asks to:
- Predict World Cup match outcomes
- Analyze upcoming World Cup fixtures with statistical models
- Calculate win/draw/loss probabilities for World Cup games
- Get data-driven forecasts for tournament matches
- Compare team strengths using quantitative methods
- Mentions "贝叶斯" (Bayesian), "泊松分布" (Poisson distribution), or statistical prediction

## Core Methodology

### 1. Poisson Distribution for Goal Modeling

The Poisson distribution models the probability of scoring exactly k goals:

```
P(X = k) = (λ^k * e^(-λ)) / k!
```

Where λ (lambda) is the expected number of goals.

### 2. Bayesian Prior Update

Start with base rates (prior probabilities) and update with:
- Recent tournament performance
- Team FIFA ranking strength
- Historical head-to-head results
- Injury/suspension impacts

### 3. Expected Goals Calculation

For Team A vs Team B:

```
λ_A = (Team A attack strength × Team B defense weakness × League average goals) × adjustments
λ_B = (Team B attack strength × Team A defense weakness × League average goals) × adjustments
```

Adjustments include:
- Home advantage (if applicable in host nation)
- Recent form momentum
- Key player availability
- Tournament stage pressure

## Implementation Workflow

### Step 1: Data Collection (via WebSearch)

**Required searches:**
1. `"{Team A} vs {Team B} World Cup 2026 preview team news injury"`
2. `"{Team A} World Cup 2026 group stage results goals scored"`
3. `"{Team B} World Cup 2026 group stage results goals scored"`
4. `"{Team A} vs {Team B} head to head history results"`

**Extract from results:**
- Goals scored/conceded in tournament
- Key injuries or suspensions
- Recent form (wins/draws/losses)
- Historical matchup outcomes
- Bookmaker odds (for calibration check)

### Step 2: Calculate Attack and Defense Strengths

```python
# Example calculation structure

# Average goals per game in tournament
league_avg_goals = total_goals / total_matches

# Team A attack strength
team_a_attack = (team_a_goals_scored / team_a_matches) / league_avg_goals

# Team B defense strength (inverse)
team_b_defense = (team_b_goals_conceded / team_b_matches) / league_avg_goals

# Expected goals for Team A
lambda_a = team_a_attack * team_b_defense * league_avg_goals

# Repeat for Team B
lambda_b = team_b_attack * team_a_defense * league_avg_goals
```

### Step 3: Apply Bayesian Adjustments

**Prior probabilities** (before tournament data):
- Based on FIFA rankings or historical World Cup performance
- Typical priors: 45% favorite, 30% draw, 25% underdog

**Update with evidence:**
```
Posterior ∝ Prior × Likelihood

Where likelihood comes from:
- Tournament goal differential
- Quality of opponents faced
- Head-to-head history
- Injury impact factor (0.8-1.2 multiplier)
```

### Step 4: Calculate Match Outcome Probabilities

Using Poisson distribution for all score combinations up to 5-5:

```python
from math import exp, factorial

def poisson_prob(k, lambda_val):
    return (lambda_val ** k * exp(-lambda_val)) / factorial(k)

# Probability of Team A scoring i goals AND Team B scoring j goals
prob_matrix = []
for i in range(6):  # 0 to 5 goals
    for j in range(6):
        prob = poisson_prob(i, lambda_a) * poisson_prob(j, lambda_b)
        prob_matrix.append((i, j, prob))

# Sum probabilities for outcomes
p_team_a_win = sum(prob for i, j, prob in prob_matrix if i > j)
p_draw = sum(prob for i, j, prob in prob_matrix if i == j)
p_team_b_win = sum(prob for i, j, prob in prob_matrix if i < j)
```

### Step 5: Find Most Likely Score

The score with highest individual probability from the matrix.

### Step 6: Calculate Additional Metrics

- **Over/Under 2.5 goals:** P(total goals > 2.5)
- **Both teams to score:** P(goals_A > 0 AND goals_B > 0)
- **Clean sheet:** P(goals_conceded = 0)
- **Expected goal totals:** λ_A + λ_B

## Output Format

Provide **two-tier output**:

### Tier 1: Quick Prediction (Always show first)

```
🏆 [Team A] vs [Team B] - [Date] - [Venue]

PREDICTION: [Team A win / Draw / Team B win] ([X]%)

Most Likely Score: [X-Y] ([Z]% probability)

Key Probabilities:
• [Team A] Win: [X]%
• Draw: [Y]%
• [Team B] Win: [Z]%
• Over 2.5 Goals: [W]%
• Both Teams Score: [V]%

Confidence: [High/Medium/Low]
```

### Tier 2: Detailed Statistical Analysis (Show after quick prediction)

```
📊 STATISTICAL BREAKDOWN

Expected Goals (xG):
• [Team A]: [λ_A] goals
• [Team B]: [λ_B] goals

Attack/Defense Ratings:
• [Team A]: Attack [X.XX], Defense [Y.YY]
• [Team B]: Attack [X.XX], Defense [Y.YY]

Score Probability Matrix (Top 10 most likely):
1. [0-0]: [X.X]%
2. [1-0]: [X.X]%
3. [1-1]: [X.X]%
[...]

Bayesian Adjustments Applied:
• Prior (FIFA ranking): [Team A X%, Draw Y%, Team B Z%]
• Tournament form: [+/-X% adjustment]
• Head-to-head: [+/-Y% adjustment]
• Injury impact: [description, +/-Z% adjustment]
• Final posterior: [Team A X%, Draw Y%, Team B Z%]

Data Sources:
• Tournament stats: [X matches, Y.Y avg goals]
• Team A record: [W-D-L, X goals for, Y against]
• Team B record: [W-D-L, X goals for, Y against]
• H2H last 5: [Team A X wins, Y draws, Team B Z wins]
• Key absences: [list injuries/suspensions]

Model Calibration Check:
• Bookmaker consensus: [Team A X%, Draw Y%, Team B Z%]
• Model deviation: [+/-X% from market]
• Confidence rationale: [why high/medium/low]
```

## Code Implementation Template

When user requests prediction, use this Python structure:

```python
import math
from datetime import datetime

def poisson_probability(k, lambd):
    """Calculate Poisson probability P(X=k) given lambda"""
    return (lambd ** k * math.exp(-lambd)) / math.factorial(k)

def predict_match(team_a_data, team_b_data, tournament_avg_goals=2.6):
    """
    team_a_data/team_b_data should contain:
    - goals_scored: int
    - goals_conceded: int
    - matches_played: int
    - fifa_ranking: int (optional)
    - injuries: list of key players
    """
    
    # Calculate attack/defense strengths
    team_a_attack = (team_a_data['goals_scored'] / team_a_data['matches_played']) / tournament_avg_goals
    team_a_defense = (team_a_data['goals_conceded'] / team_a_data['matches_played']) / tournament_avg_goals
    
    team_b_attack = (team_b_data['goals_scored'] / team_b_data['matches_played']) / tournament_avg_goals
    team_b_defense = (team_b_data['goals_conceded'] / team_b_data['matches_played']) / tournament_avg_goals
    
    # Expected goals (lambda)
    lambda_a = team_a_attack * team_b_defense * tournament_avg_goals
    lambda_b = team_b_attack * team_a_defense * tournament_avg_goals
    
    # Apply injury adjustments
    if team_a_data.get('injuries'):
        lambda_a *= 0.9  # 10% reduction for key injuries
    if team_b_data.get('injuries'):
        lambda_b *= 0.9
    
    # Build probability matrix
    probabilities = {}
    for i in range(6):
        for j in range(6):
            prob = poisson_probability(i, lambda_a) * poisson_probability(j, lambda_b)
            probabilities[(i, j)] = prob
    
    # Calculate outcome probabilities
    p_team_a_win = sum(prob for (i, j), prob in probabilities.items() if i > j)
    p_draw = sum(prob for (i, j), prob in probabilities.items() if i == j)
    p_team_b_win = sum(prob for (i, j), prob in probabilities.items() if i < j)
    
    # Most likely score
    most_likely_score = max(probabilities.items(), key=lambda x: x[1])
    
    # Additional markets
    p_over_2_5 = sum(prob for (i, j), prob in probabilities.items() if i + j > 2.5)
    p_btts = sum(prob for (i, j), prob in probabilities.items() if i > 0 and j > 0)
    
    return {
        'lambda_a': round(lambda_a, 2),
        'lambda_b': round(lambda_b, 2),
        'p_team_a_win': round(p_team_a_win * 100, 1),
        'p_draw': round(p_draw * 100, 1),
        'p_team_b_win': round(p_team_b_win * 100, 1),
        'most_likely_score': most_likely_score[0],
        'score_probability': round(most_likely_score[1] * 100, 1),
        'p_over_2_5': round(p_over_2_5 * 100, 1),
        'p_btts': round(p_btts * 100, 1),
        'top_10_scores': sorted(probabilities.items(), key=lambda x: x[1], reverse=True)[:10]
    }
```

## Important Reminders

1. **Always search first** - Get real-time data before any calculation
2. **Cite sources** - Include links to preview articles, team news, stats
3. **Show uncertainty** - Express confidence levels, explain limitations
4. **Explain deviations** - If model differs significantly from bookmakers, explain why
5. **Tournament context matters** - Knockout stages have different dynamics than group stages
6. **Update priors** - As tournament progresses, weight recent matches more heavily

## Limitations to Communicate

- Model assumes goals are independent events (not always true)
- Cannot account for tactical changes mid-match
- Doesn't capture intangible factors (momentum, crowd pressure, referee bias)
- Historical data may not reflect current team form after roster changes
- Small sample size in tournaments means high variance

## Example Invocation

User: "预测明天德国vs西班牙的比赛"

Response flow:
1. Search for both teams' tournament stats
2. Search for injury/team news
3. Search for head-to-head history
4. Calculate expected goals using Poisson
5. Apply Bayesian adjustments
6. Output Tier 1 (quick prediction)
7. Output Tier 2 (detailed breakdown)
8. Cite all sources used

## Skill Metadata

- **Model type:** Frequentist (Poisson) + Bayesian (prior update)
- **Data freshness:** Real-time via WebSearch
- **Languages:** English output, Chinese input supported
- **Output format:** Markdown with emoji indicators
- **Computation:** Python-based statistical calculations
