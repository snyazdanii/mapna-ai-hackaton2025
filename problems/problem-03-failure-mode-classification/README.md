# Failure‑Mode Classification

**Goal.** Classify the most likely failure mode from fixed‑length windows of sensor features.

## Data (expected layout)
- Telemetry with columns like: `timestamp, equipment_id, sensor_*`
- Optional labels: `failure_mode (categorical int)`
- Place data files under `data/` (not in Git). See `../../data/sample_schema.csv` for headers.

## Tasks
1. Implement a solid baseline in `starter/baseline.py` (feel free to add features).
2. Write a brief model card in `REPORT.md` explaining design choices.
3. Export predictions to `outputs/preds.csv` for evaluation with `scripts/evaluate.py`.

## Evaluation
- Primary: **F1‑macro**
- Secondary: **ROC‑AUC** (one‑vs‑rest)

## Deliverables
- `starter/baseline.py` (your final model entry point)
- `REPORT.md` (2–3 pages, methods & results)
- `outputs/preds.csv` (format described below)

## Prediction file format
- Columns: `id, y_prob` (probability for the positive class) or per‑class probs

## Tips
- Start with robust preprocessing (time alignment, missing values, outlier handling).
- Prefer simple, interpretable baselines first; then iterate.
- Keep validation strictly time‑aware to avoid leakage.
