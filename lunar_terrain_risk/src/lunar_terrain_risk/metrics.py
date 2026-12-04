from __future__ import annotations

import numpy as np
from sklearn.metrics import brier_score_loss, roc_auc_score


def ece(y: np.ndarray, p: np.ndarray, bins: int = 10) -> float:
    edges = np.linspace(0, 1, bins + 1)
    idx = np.clip(np.digitize(p, edges) - 1, 0, bins - 1)
    total = 0.0
    for b in range(bins):
        m = idx == b
        if m.any():
            total += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(total)


def certificate_metrics(y: np.ndarray, certified_safe: np.ndarray) -> dict:
    haz, safe = y == 1, y == 0
    return {
        "false_safe_rate": float(certified_safe[haz].mean()) if haz.any() else float("nan"),
        "safe_yield": float(certified_safe[safe].mean()) if safe.any() else float("nan"),
        "n_hazardous": int(haz.sum()),
        "n_safe": int(safe.sum()),
    }


def score_metrics(y: np.ndarray, p: np.ndarray) -> dict:
    return {
        "auroc": float(roc_auc_score(y, p)) if len(np.unique(y)) == 2 else float("nan"),
        "brier": float(brier_score_loss(y, p)),
        "ece": ece(y, p),
    }


def per_unit(values_by_unit: dict) -> dict:
    """Mean and min/max across held-out units (terrains), not across patches."""
    v = np.array([x for x in values_by_unit.values() if np.isfinite(x)])
    if v.size == 0:
        return {"mean": float("nan"), "min": float("nan"), "max": float("nan"), "n_units": 0}
    return {"mean": float(v.mean()), "min": float(v.min()), "max": float(v.max()), "n_units": int(v.size)}
