# Root‑Cause / Driver Signal Analysis

**Goal.** Identify the most influential signals behind alarms to help engineers triage quickly.

## Data (expected layout)
- Telemetry with columns like: `timestamp, equipment_id, sensor_*`
- Optional labels: `is_alarm (0/1), optional driver labels`
- Place data files under `data/` (not in Git). See `../../data/sample_schema.csv` for headers.

## Tasks
1. Implement a solid baseline in `starter/baseline.py` (feel free to add features).
2. Write a brief model card in `REPORT.md` explaining design choices.
3. Export predictions to `outputs/preds.csv` for evaluation with `scripts/evaluate.py`.

## Evaluation
- Primary: **Top‑k precision@5** for suggested driver signals
- Secondary: **PR‑AUC** on alarm detection

## Deliverables
- `starter/baseline.py` (your final model entry point)
- `REPORT.md` (2–3 pages, methods & results)
- `outputs/preds.csv` (format described below)

## Prediction file format
- Columns: `alarm_id, driver_signal, score` (higher = more likely driver)

## Tips
- Start with robust preprocessing (time alignment, missing values, outlier handling).
- Prefer simple, interpretable baselines first; then iterate.
- Keep validation strictly time‑aware to avoid leakage.
