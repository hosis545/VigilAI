"""
VigilAI — MLflow experiment tracking + simple drift detection helpers.
"""

from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional

import numpy as np

try:
    import mlflow
    import mlflow.sklearn
except ImportError:  # pragma: no cover
    mlflow = None


def init_mlflow(experiment_name: str = "vigilai-ids", tracking_uri: Optional[str] = None) -> None:
    if mlflow is None:
        raise RuntimeError("Install mlflow: pip install mlflow")
    uri = tracking_uri or os.getenv("MLFLOW_TRACKING_URI", "file:./mlruns")
    mlflow.set_tracking_uri(uri)
    mlflow.set_experiment(experiment_name)


def log_training_run(
    model: Any,
    params: Dict[str, Any],
    metrics: Dict[str, float],
    artifact_path: Optional[str] = None,
    tags: Optional[Dict[str, str]] = None,
) -> str:
    """Log one training run; returns run_id."""
    if mlflow is None:
        raise RuntimeError("Install mlflow: pip install mlflow")

    with mlflow.start_run() as run:
        mlflow.log_params(params)
        mlflow.log_metrics(metrics)
        if tags:
            mlflow.set_tags(tags)
        mlflow.sklearn.log_model(model, "model")
        if artifact_path and Path(artifact_path).exists():
            mlflow.log_artifact(artifact_path)
        return run.info.run_id


def population_stability_index(expected: np.ndarray, actual: np.ndarray, buckets: int = 10) -> float:
    """PSI drift score between reference and live feature distributions."""
    expected = expected.astype(float).ravel()
    actual = actual.astype(float).ravel()

    breakpoints = np.linspace(0, 100, buckets + 1)
    quantiles = np.percentile(expected, breakpoints)

    psi = 0.0
    for i in range(buckets):
        e_mask = (expected >= quantiles[i]) & (expected < quantiles[i + 1] if i < buckets - 1 else expected <= quantiles[i + 1])
        a_mask = (actual >= quantiles[i]) & (actual < quantiles[i + 1] if i < buckets - 1 else actual <= quantiles[i + 1])
        e_pct = max(e_mask.mean(), 1e-4)
        a_pct = max(a_mask.mean(), 1e-4)
        psi += (a_pct - e_pct) * np.log(a_pct / e_pct)
    return float(psi)


def detect_drift(reference: np.ndarray, live: np.ndarray, threshold: float = 0.2) -> Dict[str, Any]:
    """Feature-wise PSI drift report."""
    if reference.ndim == 1:
        reference = reference.reshape(-1, 1)
        live = live.reshape(-1, 1)

    n_features = min(reference.shape[1], live.shape[1])
    scores = []
    for i in range(n_features):
        psi = population_stability_index(reference[:, i], live[:, i])
        scores.append({"feature_index": i, "psi": psi, "drift": psi >= threshold})

    drifted = [s for s in scores if s["drift"]]
    report = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "threshold": threshold,
        "n_features": n_features,
        "n_drifted": len(drifted),
        "status": "DRIFT" if drifted else "STABLE",
        "features": scores,
    }
    return report


def save_drift_report(report: Dict[str, Any], path: str = "reports/drift_report.json") -> str:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return str(out)
