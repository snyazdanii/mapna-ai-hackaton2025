# Maintenance Scheduling Optimization

**Goal.** Turn predictions into action by scheduling inspections/spares to minimize cost & downtime.

## Data (expected layout)
- Telemetry with columns like: `timestamp, equipment_id, sensor_*`
- Optional labels: `cost parameters, predicted failures`
- Place data files under `data/` (not in Git). See `../../data/sample_schema.csv` for headers.

## Tasks
1. Implement a solid baseline in `starter/baseline.py` (feel free to add features).
2. Write a brief model card in `REPORT.md` explaining design choices.
3. Export predictions to `outputs/preds.csv` for evaluation with `scripts/evaluate.py`.

## Evaluation
- Primary: **Cost‑weighted score** combining downtime and maintenance cost
- Secondary: **On‑time rate** of interventions

## Deliverables
- `starter/baseline.py` (your final model entry point)
- `REPORT.md` (2–3 pages, methods & results)
- `outputs/preds.csv` (format described below)

## Prediction file format
- Columns: `work_order_id, scheduled_time, action, score`

## Tips
- Start with robust preprocessing (time alignment, missing values, outlier handling).
- Prefer simple, interpretable baselines first; then iterate.
- Keep validation strictly time‑aware to avoid leakage.
