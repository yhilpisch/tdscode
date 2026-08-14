# Module 4 Companion Runbook

## Overview
This project demonstrates a GenAI-assisted Module 4 delivery workflow:
structure hardening, reliability testing, and handoff artifact production.

## Setup

### Prerequisites
- Python 3.11+
- No third-party packages required for the notebook itself.

### Install
```bash
cd genai/
python -m pip install -r requirements.txt  # if available
```

## Run

### Run the notebook
```bash
jupyter notebook notebooks/module4_companion_project.ipynb
```

### Run the tests
```bash
python -m pytest -q
```

## Troubleshooting

### Book root not found
If the setup cell prints a path that does not end in `genai`, run the
notebook from inside the `genai/` directory or from the repository root.

### Data file missing
If `data/mock_module4_stress.csv` is not found, ensure the companion repo is
cloned and up to date.

### Validation failures
If `validate_stress_rows` reports problems, inspect the CSV manually for
non-integer latency values, out-of-range error rates, or unexpected status
strings.
