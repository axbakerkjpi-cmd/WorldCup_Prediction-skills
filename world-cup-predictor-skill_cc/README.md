# ⚽ World Cup Match Predictor Skill

A statistical prediction system for FIFA World Cup matches using **Bayesian inference** and **Poisson distribution**, with real-time data integration via web search.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude-Code-blueviolet)](https://claude.ai)

## 🎯 Features

- **Statistical Rigor**: Combines Poisson distribution for goal modeling with Bayesian updates
- **Real-time Data**: Fetches latest team news, injuries, and tournament stats via web search
- **Comprehensive Output**: Quick predictions + detailed statistical breakdowns
- **Multi-factor Analysis**: Considers attack/defense strengths, head-to-head history, injuries, and form
- **Probability Matrix**: Calculates likelihood of every scoreline up to 5-5
- **Market Calibration**: Compares predictions against bookmaker odds for sanity checks

## 📦 Installation

### For Claude Code Users

1. **Download the skill**:
   ```bash
   git clone https://github.com/yourusername/world-cup-predictor-skill.git
   cd world-cup-predictor-skill
   ```

2. **Copy to Claude skills directory**:
   ```bash
   # On Windows
   cp -r . "%APPDATA%/Claude/skills/world-cup-predictor"
   
   # On macOS/Linux
   cp -r . ~/Library/Application\ Support/Claude/skills/world-cup-predictor
   ```

3. **Invoke the skill in Claude Code**:
   ```
   /skill world-cup-predictor
   ```

## 🚀 Quick Start

### Example Usage

**Simple prediction request:**
```
预测明天巴西vs阿根廷的比赛
```

**Specific match with context:**
```
Predict Germany vs Spain World Cup 2026 quarterfinal match
```

**Multiple matches:**
```
分析6月30日所有淘汰赛的结果
```

## 📊 How It Works

### 1. Data Collection
The skill automatically searches for:
- Tournament statistics (goals scored/conceded per team)
- Recent injury and suspension news
- Head-to-head historical records
- Bookmaker consensus odds

### 2. Statistical Modeling

**Poisson Distribution** models goals:
```
P(X = k) = (λ^k × e^(-λ)) / k!
```

**Expected Goals (λ)** calculated from:
```
λ_A = (Team A attack) × (Team B defense) × (Tournament avg goals)
```

**Bayesian Updates** adjust probabilities:
```
Posterior ∝ Prior × Likelihood
```

### 3. Output Format

**Tier 1: Quick Prediction**
```
🏆 Brazil vs Argentina - Jun 30, 2026 - MetLife Stadium

PREDICTION: Brazil win (48.3%)
Most Likely Score: 2-1 (12.4% probability)

Key Probabilities:
• Brazil Win: 48.3%
• Draw: 27.1%
• Argentina Win: 24.6%
• Over 2.5 Goals: 54.2%
• Both Teams Score: 61.8%

Confidence: Medium
```

**Tier 2: Detailed Analysis**
- Expected goals (xG) for each team
- Attack/Defense strength ratings
- Top 10 most likely scorelines
- Bayesian adjustment breakdown
- Data sources and injury impacts

## 🧮 Statistical Methods

### Attack & Defense Strength
```python
team_attack = (goals_scored / matches) / league_average
team_defense = (goals_conceded / matches) / league_average
```

### Probability Matrix
Calculates P(i-j score) for all combinations i, j ∈ {0,1,2,3,4,5}:
```python
P(i-j) = Poisson(i|λ_A) × Poisson(j|λ_B)
```

### Outcome Probabilities
- **Win A**: Sum of P(i-j) where i > j
- **Draw**: Sum of P(i-j) where i = j  
- **Win B**: Sum of P(i-j) where i < j

## 📋 Requirements

- Claude Code CLI (with web search capability)
- Python 3.8+ (for local testing, optional)
- Internet connection (for real-time data)

## 🛠️ Configuration

No configuration needed! The skill automatically:
- Searches for latest data
- Adapts to tournament context (group stage vs knockout)
- Adjusts for injuries and suspensions
- Calibrates against market odds

## 📈 Accuracy & Limitations

### Strengths
- Grounded in probability theory
- Incorporates real-time information
- Transparent methodology
- Shows confidence intervals

### Known Limitations
- Assumes goals are independent events
- Cannot predict tactical changes mid-match
- Small sample sizes in tournaments increase variance
- Intangible factors (momentum, referee decisions) not modeled
- Historical data may not reflect recent roster changes

**Recommendation**: Use predictions as one input alongside expert analysis, not as sole decision criterion.

## 🧪 Testing

Run the example prediction:
```bash
cd examples
python test_prediction.py
```

Expected output includes win/draw/loss probabilities and most likely scorelines.

## 📝 Examples

See the `/examples` directory for:
- `brazil_argentina.md` - Full prediction walkthrough
- `test_prediction.py` - Python implementation demo
- `output_sample.md` - Example of detailed analysis output

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Add support for player-level statistics
- Implement Monte Carlo simulation for uncertainty quantification
- Add visualization of probability distributions
- Support for other tournaments (Euros, Copa America, etc.)

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Statistical methodology inspired by [Dixon-Coles model](https://www.math.mcgill.ca/~dstephens/DCModel.pdf)
- Bayesian framework based on sports analytics research
- Built for the Claude Code ecosystem

## 📧 Contact

Issues and feature requests: [GitHub Issues](https://github.com/yourusername/world-cup-predictor-skill/issues)

## 🌟 Star History

If this skill helps your World Cup predictions, consider giving it a star ⭐!

---

**Disclaimer**: This tool is for educational and entertainment purposes. Predictions are probabilistic and should not be used for gambling or financial decisions.
