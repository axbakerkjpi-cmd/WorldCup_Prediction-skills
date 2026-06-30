"""
World Cup Match Predictor - Example Implementation
Demonstrates the Poisson-Bayesian prediction model
"""

import math
from typing import Dict, List, Tuple

def poisson_probability(k: int, lambd: float) -> float:
    """
    Calculate Poisson probability P(X=k) given lambda.

    Args:
        k: Number of goals
        lambd: Expected number of goals (lambda parameter)

    Returns:
        Probability of exactly k goals
    """
    return (lambd ** k * math.exp(-lambd)) / math.factorial(k)


def calculate_expected_goals(
    team_attack: float,
    opponent_defense: float,
    tournament_avg: float = 2.6
) -> float:
    """
    Calculate expected goals (lambda) for a team.

    Args:
        team_attack: Team's attack strength relative to average
        opponent_defense: Opponent's defense strength relative to average
        tournament_avg: Average goals per game in tournament

    Returns:
        Expected goals (lambda)
    """
    return team_attack * opponent_defense * tournament_avg


def predict_match(
    team_a_data: Dict,
    team_b_data: Dict,
    tournament_avg_goals: float = 2.6
) -> Dict:
    """
    Predict match outcome using Poisson distribution.

    Args:
        team_a_data: Dict with keys 'goals_scored', 'goals_conceded', 'matches_played', 'injuries'
        team_b_data: Dict with keys 'goals_scored', 'goals_conceded', 'matches_played', 'injuries'
        tournament_avg_goals: Average goals per game in tournament

    Returns:
        Dict with prediction results
    """
    # Calculate attack/defense strengths
    team_a_attack = (team_a_data['goals_scored'] / team_a_data['matches_played']) / tournament_avg_goals
    team_a_defense = (team_a_data['goals_conceded'] / team_a_data['matches_played']) / tournament_avg_goals

    team_b_attack = (team_b_data['goals_scored'] / team_b_data['matches_played']) / tournament_avg_goals
    team_b_defense = (team_b_data['goals_conceded'] / team_b_data['matches_played']) / tournament_avg_goals

    # Expected goals (lambda)
    lambda_a = calculate_expected_goals(team_a_attack, team_b_defense, tournament_avg_goals)
    lambda_b = calculate_expected_goals(team_b_attack, team_a_defense, tournament_avg_goals)

    # Apply injury adjustments
    if team_a_data.get('injuries', []):
        lambda_a *= 0.9  # 10% reduction for key injuries
    if team_b_data.get('injuries', []):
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

    # Top 10 scores
    top_10_scores = sorted(probabilities.items(), key=lambda x: x[1], reverse=True)[:10]

    return {
        'lambda_a': round(lambda_a, 2),
        'lambda_b': round(lambda_b, 2),
        'team_a_attack': round(team_a_attack, 2),
        'team_a_defense': round(team_a_defense, 2),
        'team_b_attack': round(team_b_attack, 2),
        'team_b_defense': round(team_b_defense, 2),
        'p_team_a_win': round(p_team_a_win * 100, 1),
        'p_draw': round(p_draw * 100, 1),
        'p_team_b_win': round(p_team_b_win * 100, 1),
        'most_likely_score': most_likely_score[0],
        'score_probability': round(most_likely_score[1] * 100, 1),
        'p_over_2_5': round(p_over_2_5 * 100, 1),
        'p_btts': round(p_btts * 100, 1),
        'top_10_scores': [(score, round(prob * 100, 1)) for score, prob in top_10_scores]
    }


def format_prediction_output(team_a: str, team_b: str, results: Dict) -> str:
    """Format prediction results as readable output."""

    # Determine winner
    if results['p_team_a_win'] > max(results['p_draw'], results['p_team_b_win']):
        prediction = f"{team_a} win"
        confidence = results['p_team_a_win']
    elif results['p_draw'] > max(results['p_team_a_win'], results['p_team_b_win']):
        prediction = "Draw"
        confidence = results['p_draw']
    else:
        prediction = f"{team_b} win"
        confidence = results['p_team_b_win']

    # Confidence level
    if confidence > 50:
        conf_level = "High"
    elif confidence > 40:
        conf_level = "Medium"
    else:
        conf_level = "Low"

    output = f"""
🏆 {team_a} vs {team_b}

PREDICTION: {prediction} ({confidence}%)
Most Likely Score: {results['most_likely_score'][0]}-{results['most_likely_score'][1]} ({results['score_probability']}% probability)

Key Probabilities:
• {team_a} Win: {results['p_team_a_win']}%
• Draw: {results['p_draw']}%
• {team_b} Win: {results['p_team_b_win']}%
• Over 2.5 Goals: {results['p_over_2_5']}%
• Both Teams Score: {results['p_btts']}%

Confidence: {conf_level}

---

📊 STATISTICAL BREAKDOWN

Expected Goals (xG):
• {team_a}: {results['lambda_a']} goals
• {team_b}: {results['lambda_b']} goals

Attack/Defense Ratings:
• {team_a}: Attack {results['team_a_attack']}, Defense {results['team_a_defense']}
• {team_b}: Attack {results['team_b_attack']}, Defense {results['team_b_defense']}

Score Probability Matrix (Top 10 most likely):
"""

    for idx, (score, prob) in enumerate(results['top_10_scores'], 1):
        output += f"{idx}. {score[0]}-{score[1]}: {prob}%\n"

    return output


# Example usage
if __name__ == "__main__":
    # Example: Brazil vs Argentina
    # (These are hypothetical tournament stats)

    brazil_data = {
        'goals_scored': 9,      # 9 goals in 3 group matches
        'goals_conceded': 1,    # 1 goal conceded
        'matches_played': 3,
        'injuries': []          # No key injuries
    }

    argentina_data = {
        'goals_scored': 7,      # 7 goals in 3 group matches
        'goals_conceded': 3,    # 3 goals conceded
        'matches_played': 3,
        'injuries': ['Messi']   # Key player injured
    }

    # Run prediction
    results = predict_match(brazil_data, argentina_data, tournament_avg_goals=2.6)

    # Print formatted output
    print(format_prediction_output("Brazil", "Argentina", results))

    print("\n" + "="*60)
    print("Model Parameters Used:")
    print(f"Tournament average goals/game: 2.6")
    print(f"Injury adjustment factor: 0.9 (10% reduction)")
    print(f"Score matrix: 6x6 (0-5 goals each)")
