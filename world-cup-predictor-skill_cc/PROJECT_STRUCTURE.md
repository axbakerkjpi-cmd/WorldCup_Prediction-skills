# Project Structure

```
world-cup-predictor-skill/
├── README.md                      # Main documentation and installation guide
├── SKILL.md                       # Core skill implementation guide
├── LICENSE                        # MIT License
├── CHANGELOG.md                   # Version history and updates
├── CONTRIBUTING.md                # Contribution guidelines
├── .gitignore                     # Git ignore patterns
│
└── examples/                      # Example implementations and tutorials
    ├── test_prediction.py         # Python implementation demo
    └── brazil_argentina.md        # Complete prediction walkthrough
```

## File Descriptions

### Root Files

**README.md**
- Project overview and features
- Installation instructions for Claude Code users
- Quick start guide with usage examples
- Statistical methodology summary
- Requirements and configuration
- Links to examples and contributing guidelines

**SKILL.md**
- Complete implementation specification
- Core statistical methodology (Poisson, Bayesian)
- Step-by-step workflow for predictions
- Data collection requirements
- Output format templates
- Python code implementation guide
- Important reminders and limitations

**LICENSE**
- MIT License allowing open use and modification

**CHANGELOG.md**
- Version history
- Feature additions and changes
- Planned future features
- Update instructions

**CONTRIBUTING.md**
- How to contribute (bugs, features, code)
- Development setup instructions
- Code style guidelines
- Pull request process
- Code of conduct

**.gitignore**
- Standard Python/IDE exclusions
- Local development file patterns

### Examples Directory

**test_prediction.py**
- Standalone Python implementation
- Demonstrates core prediction algorithm
- Example with Brazil vs Argentina data
- Can be run independently for testing
- Includes formatted output function

**brazil_argentina.md**
- Comprehensive walkthrough of a prediction
- Step-by-step calculations explained
- Shows both tiers of output
- Includes interpretation and limitations
- Demonstrates how to run the example

## Usage Guide

### For End Users
1. Read **README.md** for installation
2. Reference **SKILL.md** for invocation patterns
3. Check **examples/** for usage examples

### For Contributors
1. Read **CONTRIBUTING.md** for guidelines
2. Review **SKILL.md** for implementation details
3. Check **CHANGELOG.md** before starting work
4. Test with **examples/test_prediction.py**

### For Developers Forking
1. Clone the repository
2. Review **LICENSE** (MIT - permissive)
3. Read **SKILL.md** for technical details
4. Modify **examples/** for your use case
5. Update **README.md** and **CHANGELOG.md**

## File Interdependencies

```
README.md
  ├─> Links to: SKILL.md, LICENSE, CONTRIBUTING.md, examples/
  └─> References: Installation paths, usage patterns

SKILL.md
  ├─> Core implementation reference
  ├─> Used by: Contributors, Claude Code skill loader
  └─> Contains: Statistical formulas, workflow, code templates

examples/test_prediction.py
  ├─> Implements: Algorithms from SKILL.md
  └─> Demonstrates: Output format from README.md

examples/brazil_argentina.md
  ├─> References: SKILL.md methodology
  └─> Shows: Complete workflow execution

CONTRIBUTING.md
  ├─> References: SKILL.md, examples/
  └─> Links to: CHANGELOG.md, LICENSE

CHANGELOG.md
  └─> Documents: All version changes
```

## Maintenance

When updating the skill:

1. **Add features**: Update SKILL.md → Update examples/ → Update README.md → Update CHANGELOG.md
2. **Fix bugs**: Update affected files → Add entry to CHANGELOG.md
3. **Documentation**: Update README.md and/or SKILL.md → Update CHANGELOG.md
4. **Breaking changes**: Update CHANGELOG.md prominently → Update README.md installation notes

## Deployment Checklist

Before publishing a new version:

- [ ] SKILL.md has complete implementation guide
- [ ] README.md has clear installation instructions
- [ ] examples/test_prediction.py runs without errors
- [ ] examples/brazil_argentina.md is up to date
- [ ] CHANGELOG.md has new version entry
- [ ] LICENSE is present (MIT)
- [ ] .gitignore excludes development files
- [ ] CONTRIBUTING.md reflects current process

## Minimum Viable Skill

The core required files are:
1. **SKILL.md** - Claude Code reads this for skill logic
2. **README.md** - Users read this for installation/usage

All other files enhance usability, maintainability, and community engagement but are not strictly required for the skill to function.
