"""Certificates for "safe" at three levels of rigour.

All methods decide *certified safe* iff a patch's hazard score is below a
threshold tau. A patch-level false-safe event is: hazardous AND certified safe.

1. ``false_safe_threshold`` (patch-level, label-conditional split conformal)
       P(certified safe | hazardous) <= alpha
   Valid only if hazardous calibration and test *patches* are exchangeable.
   Patches on one terrain are strongly correlated, so this is optimistic.

2. ``crc_terrain_threshold`` (terrain-level conformal risk control,
   Angelopoulos et al., ICLR 2024, arXiv:2208.02814). With terrains as the
   exchangeable units and per-terrain loss L_t(tau) = false-safe rate on
   terrain t (monotone in tau, bounded by 1):
       E[ L_new_terrain(tau_hat) ] <= alpha
   Feasible only if 1/(n+1) <= alpha, i.e. n >= 1/alpha - 1 calibration
   terrains (19 for alpha = 0.05).

3. ``quantile_terrain_threshold`` (terrain-level tolerance guarantee). With
   tau_t* = largest threshold keeping terrain t's false-safe rate <= eps:
       P( false-safe rate on a new terrain <= eps ) >= 1 - delta
   Needs n >= 1/delta - 1 terrains.

4. ``weighted_pvalues`` (weighted conformal under covariate shift, Tibshirani
   et al., NeurIPS 2019, arXiv:1904.06019), patch-level, using estimated
   likelihood-ratio weights.
"""

from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------- patch level

def false_safe_threshold(hazard_scores_of_hazardous: np.ndarray, alpha: float) -> float:
    s = np.sort(np.asarray(hazard_scores_of_hazardous, dtype=float))
    k = int(np.floor(alpha * (s.size + 1)))
    if k < 1:
        return -np.inf  # too few hazardous examples: certify nothing
    return float(s[k - 1])


def certify_safe(scores: np.ndarray, threshold: float) -> np.ndarray:
    return np.asarray(scores) < threshold


def mondrian_thresholds(scores, labels, groups, alpha: float) -> dict:
    scores, labels, groups = map(np.asarray, (scores, labels, groups))
    return {g: false_safe_threshold(scores[(groups == g) & (labels == 1)], alpha) for g in np.unique(groups)}


def certify_mondrian(scores: np.ndarray, groups: np.ndarray, thresholds: dict) -> np.ndarray:
    t = np.array([thresholds.get(g, -np.inf) for g in groups])
    return np.asarray(scores) < t


# -------------------------------------------------------------- terrain level

def _per_terrain_hazard_scores(scores, labels, terrains) -> list[np.ndarray]:
    scores, labels, terrains = map(np.asarray, (scores, labels, terrains))
    return [np.sort(scores[(terrains == t) & (labels == 1)]) for t in np.unique(terrains)]


def crc_terrain_threshold(scores, labels, terrains, alpha: float) -> float:
    """Largest tau with (n/(n+1)) * mean_t FS_t(tau) + 1/(n+1) <= alpha."""
    per = _per_terrain_hazard_scores(scores, labels, terrains)
    n = len(per)
    if n == 0 or 1.0 / (n + 1) > alpha:
        return -np.inf
    cands = np.unique(np.concatenate([p for p in per if p.size] or [np.array([])]))
    if cands.size == 0:
        return np.inf
    # FS_t(tau) = #{hazardous s < tau} / n_t ; terrains without hazards contribute 0.
    fs = np.zeros(cands.size)
    for p in per:
        if p.size:
            fs += np.searchsorted(p, cands, side="left") / p.size
    risk = (n / (n + 1)) * (fs / n) + 1.0 / (n + 1)
    ok = np.nonzero(risk <= alpha)[0]
    if ok.size == 0:
        return -np.inf
    # risk is non-decreasing in tau, so the feasible set is a prefix; take its end.
    return float(cands[ok[-1]])


def _terrain_tolerance_tau(p: np.ndarray, eps: float) -> float:
    if p.size == 0:
        return np.inf
    m = int(np.floor(eps * p.size))  # may certify at most m of this terrain's hazards
    return np.inf if m >= p.size else float(p[m])


def quantile_terrain_threshold(scores, labels, terrains, eps: float, delta: float) -> float:
    taus = np.sort([_terrain_tolerance_tau(p, eps) for p in _per_terrain_hazard_scores(scores, labels, terrains)])
    k = int(np.floor(delta * (taus.size + 1)))
    if k < 1:
        return -np.inf
    return float(taus[k - 1])


def mondrian_terrain(fn, scores, labels, terrains, groups, **kw) -> dict:
    scores, labels, terrains, groups = map(np.asarray, (scores, labels, terrains, groups))
    return {g: fn(scores[groups == g], labels[groups == g], terrains[groups == g], **kw) for g in np.unique(groups)}


# ------------------------------------------------------------ weighted (shift)

def weighted_certify(cal_haz_scores, cal_w, test_scores, test_w, alpha: float) -> np.ndarray:
    """Certify safe iff the weighted conformal p-value for 'hazardous' is <= alpha.

    p(x) = (sum_{i: s_i <= s(x)} w_i + w(x)) / (sum_i w_i + w(x))
    """
    order = np.argsort(cal_haz_scores)
    s = np.asarray(cal_haz_scores)[order]
    cw = np.concatenate([[0.0], np.cumsum(np.asarray(cal_w)[order])])
    below = cw[np.searchsorted(s, test_scores, side="right")]
    p = (below + test_w) / (cw[-1] + test_w)
    return p <= alpha
