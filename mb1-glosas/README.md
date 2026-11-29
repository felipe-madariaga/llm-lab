# MB1: Bank statement description classifier (glosas)

> Status: in progress (week 1). Results will be added only from real runs.

## Problem
Bank statements describe each movement with a short, noisy text line (a *glosa*):
abbreviations, typos, amounts and tax IDs mixed into the text. Classifying them by hand
is slow. This mini-build tests whether a cheap LLM can classify synthetic glosas into
6 categories and return validated JSON, and measures accuracy, cost and errors.

All data is synthetic, with fictional banks and companies.

## Plan
1. First call to the Messages API (`hello_claude.py`) ← current step
2. Synthetic dataset of 60 labeled glosas + pydantic output model
3. Classifier with validation and one retry
4. Evaluation: accuracy, confusion matrix, tokens and USD per glosa, error cases
5. Results and limitations

## How to run (Windows, PowerShell)
From the repo root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r mb1-glosas\requirements.txt
copy .env.example .env   # then edit .env and paste your API key
python mb1-glosas\hello_claude.py
```

## Results
Pending.

## Limitations
Pending.
