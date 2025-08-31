# MapnaAI Hackathon — Sustainable Production with AI

This repository is a clean, public-ready template for the **MapnaAI** hackathon focused on AI for **asset health and predictive maintenance** in oil & gas and other heavy industries (supported by Mapna Group / MOGS). It’s designed for two-person teams and a multi‑stage competition workflow (online onboarding, online qualifier, on‑site finals).

> 📌 **Note**: This repo ships _without_ proprietary data. Put any private or licensed datasets in `data/` (kept out of Git by default).

## Repository Structure

```
.
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── CONTRIBUTING.md
├── scripts/
│   └── evaluate.py
├── data/             # place raw data here (excluded by .gitignore)
│   ├── .gitkeep
│   └── sample_schema.csv
├── notebooks/        # your notebooks (excluded by .gitignore)
│   └── .gitkeep
├── docs/
│   └── event-overview.md
└── problems/
    ├── problem-01-anomaly-detection/
    ├── problem-02-rul-prediction/
    ├── problem-03-failure-mode-classification/
    ├── problem-04-root-cause-analysis/
    └── problem-05-maintenance-optimization/
```

## Quickstart

1. Create and activate a Python 3.10+ virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your data files to `data/` (see `data/sample_schema.csv` for a suggested layout).
4. Pick a problem inside `problems/`, read its README, and run the starter:
   ```bash
   python problems/problem-01-anomaly-detection/starter/baseline.py
   ```

## Problems

- **Problem 01 — Anomaly Detection**: Detect early anomalies in multivariate sensor streams before downtime.
- **Problem 02 — Remaining Useful Life (RUL)**: Estimate time‑to‑failure at the equipment or subsystem level.
- **Problem 03 — Failure‑Mode Classification**: Predict discrete failure classes from time‑windowed features.
- **Problem 04 — Root Cause Analysis**: Identify most likely driver signals (causal or high‑influence) behind alarms.
- **Problem 05 — Maintenance Optimization**: Turn predictions into action via cost‑aware scheduling of inspections and spares.

Each problem has:
- A **README** with goal, data expectations, evaluation, and deliverables
- A minimal **starter** script (pure Python) that you can extend
- A **tests** stub to help you structure your solutions

## Evaluation (suggested)

- **Regression**: MAE / RMSE / sMAPE
- **Classification**: F1 (macro), ROC‑AUC
- **Anomaly**: PR‑AUC, F1 at fixed threshold
- **Operations**: Cost‑weighted score blending model quality and maintenance cost

## Licensing & Attribution

- Code is MIT‑licensed (see `LICENSE`).
- If you publish results, please reference “MapnaAI — Sustainable Production with AI (MOGS/Mapna Group)” and your team.

— Generated on 2025-08-31.
