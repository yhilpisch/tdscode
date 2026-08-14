# Software Engineering Practices for Data Scientists (Module 4)

## What this folder contains
- `data_4.tex` and `data_4.pdf`: the book source and compiled PDF.
- `data/`: canonical dataset `capstone_project_health.csv`.
- `src/`: reusable helpers (`data_checks.py`) and the Streamlit app (`dashboard_app.py`).
- `notebooks/`: companion notebooks that mirror the chapter flow.
- `figures/`: generated figures or screenshots.
- `chapters/`: LaTeX chapters.

## Quick install
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

In Colab, add a top cell:
```text
%pip install -q -r requirements.txt
```

## Run the dashboard
```bash
streamlit run src/dashboard_app.py
```

## Compile the book
From `4_data/`:
```bash
make fast   # single pass
make pdf    # full two-pass build
```

## Smoke tests
```bash
pytest
```

## Notes
- Keep raw data in `data/`; write derived outputs to `figures/` or a `data/processed/` subfolder.
- Update `requirements.txt` when dependencies change and re-run the smoke tests.
