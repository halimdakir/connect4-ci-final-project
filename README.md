# Connect-4 CI/CD Pipeline with Automatic Test Selection

A Connect-4 game demonstrating Lean Software Testing principles through a CI/CD pipeline with automatic test selection using pytest-testmon.

## Overview

- **Continuous Integration** with GitHub Actions
- **Automatic Test Selection** using pytest-testmon (change-based)
- **Full Regression Testing** on schedule and main branch merges
- **Release Artifact Generation** on version tags
- **Code Coverage Reporting** with pytest-cov

## Project Structure

```
connect4-ci-final-project/
├── src/
│   └── connect4.py              # Game implementation
├── tests/
│   └── test_connect4.py         # Unit tests (20 tests)
├── .github/
│   └── workflows/
│       ├── ci-selection.yml     # Test selection on push/PR
│       ├── ci-regression.yml    # Full regression nightly + main
│       └── cd-release.yml       # Release artifact on tags
├── requirements.txt
├── pytest.ini
└── README.md
```

## CI/CD Pipeline

| Workflow | Trigger | What Runs | Purpose |
|----------|---------|-----------|---------|
| CI-Selection | Push to branches, PRs | Only impacted tests | Fast feedback |
| CI-Regression | Nightly, push to main | All tests + coverage | Full regression |
| CD-Release | Version tags (v*.*.*) | Full tests + package | Release artifact |

## Test Selection Strategy

The pipeline uses pytest-testmon for change-based test selection:

1. **Dependency Tracking**: testmon records which source lines each test executes
2. **Change Detection**: On each run, testmon identifies modified files
3. **Selective Execution**: Only tests depending on changed code run

## Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run with test selection
pytest --testmon

# Run full suite (ignore selection)
pytest --testmon-noselect

# Run with coverage
pytest --cov=src --cov-report=html
```

## Test Suite

The test suite covers:

| Category | Tests |
|----------|-------|
| Board Creation | 2 |
| Token Dropping | 2 |
| Player Turns | 2 |
| Invalid Moves | 3 |
| Win Conditions | 5 |
| Draw Conditions | 3 |
| Game State | 3 |

**Total: 20 tests**

## Artifacts

CI workflows produce downloadable artifacts:

- `test-results-selection` - JUnit XML from selection runs
- `test-results-regression` - JUnit XML from full regression
- `coverage-report-xml` - Coverage data (XML)
- `coverage-report-html` - Coverage report (HTML)
- `connect4-vX.X.X.zip` - Release packages
