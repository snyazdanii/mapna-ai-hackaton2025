# Anomaly Detection in Multivariate Sensor Time Series

**Goal.** Detect anomalies early to prevent unplanned downtime using multivariate time‑series telemetry.

## Data (expected layout)
- Telemetry with columns like: `timestamp, equipment_id, sensor_*`
- Optional labels: `is_alarm (0/1)`
- Place data files under `data/` (not in Git). See `../../data/sample_schema.csv` for headers.

## Tasks
1. Implement a solid baseline in `starter/baseline.py` (feel free to add features).
2. Write a brief model card in `REPORT.md` explaining design choices.
3. Export predictions to `outputs/preds.csv` for evaluation with `scripts/evaluate.py`.

## Evaluation
- Primary: **PR‑AUC**
- Secondary: **F1@0.5**

## Deliverables
- `starter/baseline.py` (your final model entry point)
- `REPORT.md` (2–3 pages, methods & results)
- `outputs/preds.csv` (format described below)

## Prediction file format
- Columns: `timestamp, equipment_id, y_score`
- `y_score` ∈ [0,1] anomaly likelihood

## Tips
- Start with robust preprocessing (time alignment, missing values, outlier handling).
- Prefer simple, interpretable baselines first; then iterate.
- Keep validation strictly time‑aware to avoid leakage.
