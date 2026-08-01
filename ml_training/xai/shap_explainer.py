"""
VigilAI — SHAP Explainability module
Endpoint helpers for POST /explain on the ML Inference API.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

import numpy as np

try:
    import shap
except ImportError:  # pragma: no cover
    shap = None


class ShapExplainer:
    """TreeSHAP wrapper around loaded sklearn / xgboost models."""

    def __init__(self, model: Any, feature_names: Optional[List[str]] = None, background: Optional[np.ndarray] = None):
        if shap is None:
            raise RuntimeError("Install shap: pip install shap")
        self.model = model
        self.feature_names = feature_names or [f"f{i}" for i in range(77)]
        self._explainer = shap.TreeExplainer(model, data=background)

    def explain(self, X: np.ndarray, top_k: int = 10) -> Dict[str, Any]:
        """Return top contributing features for one or more rows."""
        if X.ndim == 1:
            X = X.reshape(1, -1)

        values = self._explainer.shap_values(X)

        # Binary classifiers often return [class0, class1]
        if isinstance(values, list):
            shap_vals = values[1] if len(values) > 1 else values[0]
        else:
            shap_vals = values

        row = np.asarray(shap_vals[0]).ravel()
        order = np.argsort(np.abs(row))[::-1][:top_k]

        contributions = []
        for idx in order:
            contributions.append(
                {
                    "feature": self.feature_names[idx] if idx < len(self.feature_names) else f"f{idx}",
                    "shap_value": float(row[idx]),
                    "abs_impact": float(abs(row[idx])),
                    "direction": "attack" if row[idx] > 0 else "benign",
                }
            )

        base = self._explainer.expected_value
        if isinstance(base, (list, np.ndarray)):
            base_value = float(np.asarray(base).ravel()[-1])
        else:
            base_value = float(base)

        return {
            "method": "TreeSHAP",
            "base_value": base_value,
            "top_features": contributions,
            "summary": (
                f"Top driver: {contributions[0]['feature']} "
                f"({contributions[0]['direction']}, SHAP={contributions[0]['shap_value']:.4f})"
                if contributions
                else "No contributions"
            ),
        }


def lime_fallback_explain(model: Any, X: np.ndarray, feature_names: List[str], top_k: int = 10) -> Dict[str, Any]:
    """Optional LIME explanation if SHAP is unavailable."""
    try:
        from lime.lime_tabular import LimeTabularExplainer
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("Install lime: pip install lime") from exc

    # Minimal synthetic background for student laptop demos
    background = np.tile(X.reshape(1, -1), (50, 1)) + np.random.normal(0, 0.01, size=(50, X.size))
    explainer = LimeTabularExplainer(
        background,
        feature_names=feature_names,
        class_names=["BENIGN", "ATTACK"],
        mode="classification",
    )
    exp = explainer.explain_instance(X.ravel(), model.predict_proba, num_features=top_k)
    pairs = exp.as_list()
    return {
        "method": "LIME",
        "top_features": [
            {"feature": name, "weight": float(weight), "direction": "attack" if weight > 0 else "benign"}
            for name, weight in pairs
        ],
        "summary": f"LIME top feature: {pairs[0][0]}" if pairs else "No contributions",
    }
