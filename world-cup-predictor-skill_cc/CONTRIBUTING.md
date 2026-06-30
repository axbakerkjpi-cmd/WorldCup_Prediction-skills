# Contributing to World Cup Match Predictor

Thank you for considering contributing to this project! We welcome contributions from the community.

## Ways to Contribute

### 1. Bug Reports
If you find a bug, please open an issue with:
- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Claude Code version)

### 2. Feature Requests
We're open to new features! Please open an issue describing:
- The feature you'd like to see
- Why it would be useful
- Any implementation ideas you have

### 3. Code Contributions

#### Areas for Improvement
- **Player-level statistics**: Incorporate individual player performance data
- **Monte Carlo simulation**: Add uncertainty quantification
- **Visualization**: Create probability distribution charts
- **Multi-tournament support**: Extend to Euros, Copa America, etc.
- **Advanced models**: Implement Dixon-Coles adjustments, time-decay for form
- **Tactical analysis**: Add formation and playing style factors

#### Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/world-cup-predictor-skill.git
   cd world-cup-predictor-skill
   ```

3. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

4. Make your changes

5. Test your changes:
   ```bash
   cd examples
   python test_prediction.py
   ```

6. Commit with clear messages:
   ```bash
   git commit -m "Add: player-level statistics integration"
   ```

7. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

8. Open a Pull Request

## Code Style Guidelines

### Python Code
- Follow PEP 8 style guide
- Use type hints where possible
- Include docstrings for functions
- Keep functions focused and small (<50 lines)
- Add comments for complex statistical calculations

### Markdown Documentation
- Use clear headings
- Include code examples
- Add links to references
- Keep line length reasonable (~100 chars)

### SKILL.md Updates
- Maintain the existing structure
- Add new features to "Implementation Workflow" section
- Update examples if methodology changes
- Document any new configuration options

## Testing

Before submitting a PR, ensure:
- [ ] Example script runs without errors
- [ ] Output format matches specification
- [ ] Documentation is updated
- [ ] No breaking changes to existing functionality (or documented if necessary)

## Pull Request Process

1. **Title**: Use descriptive PR titles (e.g., "Add Monte Carlo simulation for uncertainty")
2. **Description**: Explain what changes and why
3. **Testing**: Describe how you tested the changes
4. **Documentation**: Note any documentation updates needed

## Statistical Methodology

If adding or modifying statistical models:
- Cite academic sources for new methods
- Explain assumptions clearly
- Compare against baseline (current Poisson model)
- Show validation/backtesting results if possible

## Code of Conduct

### Our Standards
- Be respectful and inclusive
- Welcome newcomers
- Accept constructive criticism
- Focus on what's best for the project

### Unacceptable Behavior
- Harassment or discriminatory comments
- Trolling or insulting remarks
- Publishing others' private information
- Other unprofessional conduct

## Questions?

Open an issue with the "question" label, or reach out via [GitHub Discussions](https://github.com/yourusername/world-cup-predictor-skill/discussions).

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
