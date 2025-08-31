from __future__ import annotations
import argparse, json, pathlib
import numpy as np
import pandas as pd

def main():
    parser = argparse.ArgumentParser(description="Simple evaluator stub")
    parser.add_argument("--pred", required=True, help="Path to predictions CSV")
    parser.add_argument("--truth", required=True, help="Path to ground-truth CSV")
    parser.add_argument("--task", choices=["regression","classification","anomaly"], required=True)
    args = parser.parse_args()

    pred = pd.read_csv(args.pred)
    truth = pd.read_csv(args.truth)

    if args.task == "regression":
        diff = pred['y'] - truth['y']
        mae = np.abs(diff).mean()
        rmse = np.sqrt((diff**2).mean())
        print(json.dumps({"mae": float(mae), "rmse": float(rmse)}, indent=2))
    elif args.task == "classification":
        # expects columns: y_true, y_prob
        from sklearn.metrics import roc_auc_score, f1_score
        y_true = truth['y_true'].astype(int)
        y_prob = pred['y_prob'].astype(float)
        y_pred = (y_prob >= 0.5).astype(int)
        print(json.dumps({
            "roc_auc": float(roc_auc_score(y_true, y_prob)),
            "f1_macro": float(f1_score(y_true, y_pred, average="macro"))}, indent=2))
    else:
        # anomaly: expects columns y_true (0/1), y_score in predictions
        from sklearn.metrics import average_precision_score, f1_score
        y_true = truth['y_true'].astype(int)
        y_score = pred['y_score'].astype(float)
        y_pred = (y_score >= 0.5).astype(int)
        ap = average_precision_score(y_true, y_score)
        f1 = f1_score(y_true, y_pred)
        print(json.dumps({"pr_auc": float(ap), "f1@0.5": float(f1)}, indent=2))

if __name__ == "__main__":
    main()
