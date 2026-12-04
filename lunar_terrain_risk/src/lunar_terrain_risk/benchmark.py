"""Synthetic benchmark, v2: repeated terrain splits, terrain-level guarantees.

Protocol (one *repeat* = one random terrain split of a fixed terrain pool):

* Train on observed images of the train terrains at sun elevation >= 20 deg
  (``source_only``), or additionally on Lambert-rendered low-sun images of the
  same train terrains (``augmented``).
* Test on observed images of held-out test terrains at every sun elevation.
* Calibrate the "certified safe" threshold with:
    source_patch      patch-level, observed high-sun calibration images (ignores shift)
    weighted_patch    patch-level weighted conformal toward the test domain
                      (Tibshirani et al. 2019), weights from a domain classifier
    {r}_patch         patch-level, Mondrian by sun elevation, calibration images r
    {r}_crc           terrain-level conformal risk control: E[terrain FS] <= alpha
    {r}_tq            terrain-level tolerance: P(terrain FS <= eps) >= 1 - delta
  for r in rendered (Lambert), rendered_ll (lunar-Lambert), oracle (observed
  images at the test sun elevation; needs real low-sun imagery).

These are SYNTHETIC results for checking the pipeline, never scientific claims.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.stats import ks_2samp
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from .conformal import (
    certify_mondrian, crc_terrain_threshold, false_safe_threshold, mondrian_terrain,
    mondrian_thresholds, quantile_terrain_threshold, weighted_certify,
)
from .dataset import split_terrains
from .features import ALL_FEATURES, FEATURE_NAMES
from .metrics import ece
from sklearn.metrics import roc_auc_score

_SHADOW = ALL_FEATURES.index("shadow_frac")
_GRAD = ALL_FEATURES.index("grad_p95")


class ShadowGradientRule:
    """Trivial baseline: hazard score = mean percentile of shadow fraction and p95 gradient."""

    def fit(self, X, y):
        self.ref_ = [np.sort(X[:, _SHADOW]), np.sort(X[:, _GRAD])]
        return self

    def predict_proba(self, X):
        s = (np.searchsorted(self.ref_[0], X[:, _SHADOW]) / len(self.ref_[0])
             + np.searchsorted(self.ref_[1], X[:, _GRAD]) / len(self.ref_[1])) / 2
        return np.column_stack([1 - s, s])


def make_models(seed: int) -> dict:
    base = [ALL_FEATURES.index(f) for f in FEATURE_NAMES]
    return {
        "shadow_gradient_rule": (ShadowGradientRule(), slice(None)),
        "logistic": (make_pipeline(StandardScaler(), LogisticRegression(max_iter=3000)), base),
        "gbt_ctx": (HistGradientBoostingClassifier(max_iter=300, learning_rate=0.06, random_state=seed), slice(None)),
        "mlp_ctx": (make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(64, 32), alpha=1e-3,
                                                                  early_stopping=True, max_iter=300,
                                                                  random_state=seed)), slice(None)),
    }


def _domain_weights(X_src, X_tgt, X_eval, seed):
    """w(x) = p(target|x)/p(source|x) * n_src/n_tgt, from a logistic domain classifier."""
    X = np.vstack([X_src, X_tgt])
    d = np.r_[np.zeros(len(X_src)), np.ones(len(X_tgt))]
    clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, C=1.0))
    clf.fit(X, d)
    p = np.clip(clf.predict_proba(X_eval)[:, 1], 1e-6, 1 - 1e-6)
    return np.clip(p / (1 - p) * len(X_src) / len(X_tgt), 0, 1e6)


def _terrain_values(y, cert, terrains):
    """Per test terrain: false-safe rate (0 when the terrain has no hazards, the
    unit CRC bounds), whether it has hazards, and safe yield (NaN with no safe patches)."""
    out = []
    for t in np.unique(terrains):
        m = terrains == t
        h, s = (y[m] == 1), (y[m] == 0)
        out.append({"terrain_id": int(t), "has_hazard": bool(h.any()),
                    "fs": float(cert[m][h].mean()) if h.any() else 0.0,
                    "yield": float(cert[m][s].mean()) if s.any() else np.nan})
    return out


def _per_terrain_stats(y, cert, terrains, eps):
    vals = _terrain_values(y, cert, terrains)
    fs = np.array([v["fs"] for v in vals])
    haz = np.array([v["has_hazard"] for v in vals], dtype=bool)
    yl = np.array([v["yield"] for v in vals])
    yl = yl[np.isfinite(yl)]
    nan = float("nan")
    return {
        # CRC bounds E[FS] over all new terrains, with hazard-free terrains at 0.
        "terrain_fs_mean": float(fs.mean()) if fs.size else nan,
        "terrain_fs_mean_hazardous": float(fs[haz].mean()) if haz.any() else nan,
        "terrain_fs_max": float(fs.max()) if fs.size else nan,
        # The tolerance guarantee is P(FS_new <= eps) over all terrains, hazard-free ones included.
        "terrain_fs_exceed_eps": float((fs > eps).mean()) if fs.size else nan,
        "terrain_yield_mean": float(yl.mean()) if yl.size else nan,
        "n_terrains": int(fs.size),
        "n_terrains_with_hazard": int(haz.sum()),
    }


def threshold_status(tau) -> str:
    """Label a certificate threshold so vacuous results are visible, not averaged in silently."""
    if tau is None or np.isnan(float(tau)):  # float() also covers np.float32 NaN
        return "n/a"
    if tau == -np.inf:
        return "certifies_nothing"
    if tau == np.inf:
        return "certifies_all"
    return "ok"


def _evaluate(arr, splits, score_all, name, regime, cols, repeat, alpha, eps, delta, source_min_el):
    """Shared calibration + metrics for any model, given its scores for calib/test rows."""
    X, y, tid, el, rend = arr["X"], arr["y"], arr["terrain_id"], arr["sun_el"], arr["renderer"]
    in_ = {k: np.isin(tid, v) for k, v in splits.items()}
    obs = rend == "observed"
    test = in_["test"] & obs
    te_el, te_y, te_t = el[test], y[test], tid[test]
    cal_src = in_["calib"] & obs & (el >= source_min_el)
    cal_sets = {"rendered": in_["calib"] & (rend == "rendered"),
                "rendered_ll": in_["calib"] & (rend == "rendered_ll"),
                "oracle": in_["calib"] & obs}
    score = lambda m: score_all[m]  # noqa: E731
    p_test = score(test)
    rows, diag, certs, terr_rows = [], [], {}, []
    status = {}  # calibration name -> {sun_el: threshold status}
    test_els = np.unique(te_el)

    tau_src = false_safe_threshold(score(cal_src)[y[cal_src] == 1], alpha)
    certs["source_patch"] = p_test < tau_src
    status["source_patch"] = {e: threshold_status(tau_src) for e in test_els}

    # weighted conformal: per test elevation, reweight source calibration toward that domain
    w_cert = np.zeros(test.sum(), dtype=bool)
    cal_h = cal_src & (y == 1)
    s_cal_h = score(cal_h)
    for e in np.unique(te_el):
        m_e = te_el == e
        X_te = X[test][m_e][:, cols]
        w_cal = _domain_weights(X[cal_src][:, cols], X_te, X[cal_h][:, cols], seed=repeat)
        w_te = _domain_weights(X[cal_src][:, cols], X_te, X_te, seed=repeat)
        w_cert[m_e] = weighted_certify(s_cal_h, w_cal, p_test[m_e], w_te, alpha)
    certs["weighted_patch"] = w_cert
    status["weighted_patch"] = {e: "n/a" for e in test_els}

    for r, cm in cal_sets.items():
        s_c, y_c, e_c, t_c = score(cm), y[cm], el[cm], tid[cm]
        ths = {f"{r}_patch": mondrian_thresholds(s_c, y_c, e_c, alpha),
               f"{r}_crc": mondrian_terrain(crc_terrain_threshold, s_c, y_c, t_c, e_c, alpha=alpha),
               f"{r}_tq": mondrian_terrain(quantile_terrain_threshold, s_c, y_c, t_c, e_c, eps=eps, delta=delta)}
        for cname, th in ths.items():
            certs[cname] = certify_mondrian(p_test, te_el, th)
            # an unseen elevation group falls back to -inf in certify_mondrian
            status[cname] = {e: threshold_status(th.get(e, -np.inf)) for e in test_els}
        if r != "oracle":  # renderer gap diagnostic on hazardous calibration patches
            for e in np.unique(e_c):
                a = score(cal_sets["oracle"] & (el == e) & (y == 1))
                b = s_c[(e_c == e) & (y_c == 1)]
                diag.append({"repeat": repeat, "regime": regime, "model": name, "renderer": r,
                             "sun_el": e, "ks": float(ks_2samp(a, b).statistic),
                             "median_shift": float(np.median(b) - np.median(a))})

    for e in np.unique(te_el):
        m = te_el == e
        yy, pp = te_y[m], p_test[m]
        base = {"repeat": repeat, "regime": regime, "model": name, "sun_el": e,
                "auroc": float(roc_auc_score(yy, pp)) if len(np.unique(yy)) == 2 else float("nan"),
                "ece": ece(yy, pp)}
        nan = float("nan")
        for cname, c in certs.items():
            cc = c[m]
            rows.append({**base, "calibration": cname,
                         "threshold_status": status[cname][e],
                         "n_certified": int(cc.sum()),
                         "pooled_fs": float(cc[yy == 1].mean()) if (yy == 1).any() else nan,
                         "pooled_yield": float(cc[yy == 0].mean()) if (yy == 0).any() else nan,
                         **_per_terrain_stats(yy, cc, te_t[m], eps)})
            for v in _terrain_values(yy, cc, te_t[m]):
                terr_rows.append({"repeat": repeat, "regime": regime, "model": name, "sun_el": e,
                                  "calibration": cname, **v})
    return rows, diag, terr_rows


def _train_mask(arr, splits, regime, source_min_el, terrains=None):
    tid, el, rend = arr["terrain_id"], arr["sun_el"], arr["renderer"]
    terr = np.isin(tid, splits["train"] if terrains is None else terrains)
    m = terr & (rend == "observed") & (el >= source_min_el)
    if regime == "augmented":
        m |= terr & (rend == "rendered") & (el < source_min_el)
    return m


def run_repeat(arr: dict, repeat: int, alpha: float, eps: float, delta: float,
               source_min_el: float, regimes=("source_only", "augmented")) -> tuple[list, list, list]:
    X, y, tid = arr["X"], arr["y"], arr["terrain_id"]
    splits = split_terrains(np.unique(tid), seed=1000 + repeat)
    need = np.isin(tid, splits["calib"] + splits["test"])
    rows, diag, terr = [], [], []
    for regime in regimes:
        train = _train_mask(arr, splits, regime, source_min_el)
        for name, (model, cols) in make_models(seed=repeat).items():
            model.fit(X[train][:, cols], y[train])
            score_all = np.full(len(y), np.nan)
            score_all[need] = model.predict_proba(X[need][:, cols])[:, 1]
            r, d, t = _evaluate(arr, splits, score_all, name, regime, cols, repeat, alpha, eps, delta,
                                source_min_el)
            rows += r
            diag += d
            terr += t
    return rows, diag, terr


def run_unet_repeat(arr: dict, images: dict, grids: dict, repeat: int, alpha: float, eps: float, delta: float,
                    source_min_el: float, patch: int, regimes=("source_only", "augmented"),
                    n_val_terrains: int = 8, unet_kw: dict | None = None) -> tuple[list, list, list, list]:
    """Same splits, regimes and calibration as run_repeat; the U-Net replaces the feature model.

    Model selection uses ``n_val_terrains`` taken out of the *train* terrains,
    at source sun angles, observed images only.
    """
    from .unet import make_input, predict_patch_probs, train_unet

    tid = arr["terrain_id"]
    splits = split_terrains(np.unique(tid), seed=1000 + repeat)
    rng = np.random.default_rng(2000 + repeat)
    train_terr = list(rng.permutation(splits["train"]))
    val_terr, fit_terr = sorted(train_terr[:n_val_terrains]), sorted(train_terr[n_val_terrains:])

    def stack(keys):
        x = np.stack([make_input(images[k][0].astype(np.float32), images[k][1], k[1]) for k in keys])
        yv = np.stack([grids[k[0]] for k in keys]).astype(np.float32)
        return x, yv

    def keys_for(terrains, regime):
        ks = [k for k in images if k[0] in terrains and k[2] == "observed" and k[1] >= source_min_el]
        if regime == "augmented":
            ks += [k for k in images if k[0] in terrains and k[2] == "rendered" and k[1] < source_min_el]
        return sorted(ks)

    val_keys = sorted(k for k in images if k[0] in val_terr and k[2] == "observed" and k[1] >= source_min_el)
    vx, vy = stack(val_keys)
    eval_keys = sorted(k for k in images if k[0] in splits["calib"] + splits["test"])
    ex, _ = stack(eval_keys)

    rows, diag, logs, terr = [], [], [], []
    cols = slice(None)  # weighted-conformal domain classifier uses the hand features as covariates
    for regime in regimes:
        tx, ty = stack(keys_for(fit_terr, regime))
        model, log = train_unet(tx, ty, vx, vy, patch=patch, seed=repeat, **(unet_kw or {}))
        probs = predict_patch_probs(model, ex, patch)
        score_all = np.full(len(arr["y"]), np.nan)
        for k, pr in zip(eval_keys, probs):
            idx = arr["groups"][k]
            score_all[idx] = pr[arr["patch_idx"][idx]]
        r, d, t = _evaluate(arr, splits, score_all, "unet", regime, cols, repeat, alpha, eps, delta, source_min_el)
        rows += r
        diag += d
        terr += t
        logs.append({"repeat": repeat, "regime": regime, **log, "n_train_images": len(tx)})
    return rows, diag, logs, terr


def to_arrays(table: pd.DataFrame) -> dict:
    groups = {(int(k[0]), float(k[1]), str(k[2])): v
              for k, v in table.groupby(["terrain_id", "sun_el", "renderer"]).indices.items()}
    return {"X": table[ALL_FEATURES].to_numpy(np.float32), "y": table["label"].to_numpy(np.int8),
            "terrain_id": table["terrain_id"].to_numpy(np.int32), "sun_el": table["sun_el"].to_numpy(np.float32),
            "renderer": table["renderer"].to_numpy(str), "patch_idx": table["patch_idx"].to_numpy(np.int32),
            "groups": groups}


def run(table: pd.DataFrame, n_repeats: int = 10, alpha: float = 0.05, eps: float = 0.10, delta: float = 0.10,
        source_min_el: float = 20.0, n_jobs: int = 5) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Returns (metrics per repeat, renderer-gap diagnostics, per-terrain values)."""
    arr = to_arrays(table)
    out = Parallel(n_jobs=n_jobs)(
        delayed(run_repeat)(arr, r, alpha, eps, delta, source_min_el) for r in range(n_repeats))
    rows = [x for o in out for x in o[0]]
    diag = [x for o in out for x in o[1]]
    terr = [x for o in out for x in o[2]]
    return pd.DataFrame(rows), pd.DataFrame(diag), pd.DataFrame(terr)


def run_unet(table, images, grids, n_repeats=10, alpha=0.05, eps=0.10, delta=0.10, source_min_el=20.0,
             patch=16, unet_kw=None):
    """U-Net repeats run sequentially (torch already uses all cores)."""
    arr = to_arrays(table)
    rows, diag, logs, terr = [], [], [], []
    for r in range(n_repeats):
        a, b, c, d = run_unet_repeat(arr, images, grids, r, alpha, eps, delta, source_min_el, patch, unet_kw=unet_kw)
        rows += a
        diag += b
        logs += c
        terr += d
    return pd.DataFrame(rows), pd.DataFrame(diag), pd.DataFrame(logs), pd.DataFrame(terr)


KEYS = ["regime", "model", "calibration"]
SUMMARY_COLS = ("pooled_fs", "terrain_fs_mean", "terrain_fs_exceed_eps", "pooled_yield", "terrain_yield_mean")


def summarize(res: pd.DataFrame, cols=SUMMARY_COLS) -> pd.DataFrame:
    """Mean and the 2.5/97.5 percentile *range across splits* per cell.

    The repeats re-split one terrain pool, so they are not independent samples;
    this range shows split-to-split variability, not a confidence interval
    (see ``terrain_bootstrap`` for that). ``<col>_n`` counts non-missing repeats,
    and ``frac_certifies_nothing`` is the share of repeats whose threshold was -inf
    (false-safe 0 and yield 0 by construction, not by merit).
    """
    cols = [c for c in cols if c in res.columns]
    g = res.groupby(KEYS + ["sun_el"])
    parts = [g[cols].mean().add_suffix("_mean"),
             g[cols].quantile(0.025).add_suffix("_lo"),
             g[cols].quantile(0.975).add_suffix("_hi"),
             g[cols].count().add_suffix("_n"),
             g.size().rename("n_repeats")]
    parts += _vacuity(g, res)
    return pd.concat(parts, axis=1).sort_index(axis=1)


def _vacuity(g, res) -> list:
    """Share of rows whose threshold certified nothing, and mean patches certified.
    ``n_certified`` also exposes methods without a threshold (weighted_patch, status n/a)."""
    out = []
    if "threshold_status" in res.columns:
        out.append(g["threshold_status"].apply(lambda s: float((s == "certifies_nothing").mean()))
                   .rename("frac_certifies_nothing"))
    if "n_certified" in res.columns:
        out.append(g["n_certified"].mean().rename("n_certified_mean"))
    return out


def write_reports(out, res: pd.DataFrame, diag: pd.DataFrame, terr: pd.DataFrame,
                  low_sun=(5.0, 10.0), n_boot: int = 2000) -> None:
    """Write every derived table from the raw per-repeat and per-terrain results."""
    from pathlib import Path
    out = Path(out)
    res.to_csv(out / "metrics_by_repeat.csv", index=False)
    diag.to_csv(out / "renderer_gap.csv", index=False)
    terr.to_csv(out / "terrain_values.csv.gz", index=False)
    summarize(res).to_csv(out / "summary.csv")
    low_sun_summary(res, low_sun).to_csv(out / "low_sun_summary.csv")
    pd.concat([terrain_bootstrap(terr, n_boot=n_boot),
               terrain_bootstrap(terr, n_boot=n_boot, pool_elevations=low_sun)],
              ignore_index=True).to_csv(out / "terrain_bootstrap.csv", index=False)


def low_sun_summary(res: pd.DataFrame, elevations=(5.0, 10.0), cols=SUMMARY_COLS) -> pd.DataFrame:
    """Headline low-sun numbers: average the listed elevations within each repeat,
    then report the mean and min/max across repeats."""
    cols = [c for c in cols if c in res.columns]
    low = res[res["sun_el"].isin(elevations)]
    per_rep = low.groupby(KEYS + ["repeat"])[cols].mean()
    g = per_rep.groupby(level=KEYS)
    out = pd.concat([g.mean().add_suffix("_mean"), g.min().add_suffix("_min"), g.max().add_suffix("_max")]
                    + _vacuity(low.groupby(KEYS), low), axis=1)
    out["sun_el"] = "+".join(f"{e:g}" for e in elevations)
    return out.sort_index(axis=1)


def terrain_bootstrap(terr: pd.DataFrame, n_boot: int = 2000, seed: int = 0, pool_elevations=None,
                      level: float = 0.95) -> pd.DataFrame:
    """Confidence intervals with the *terrain* as the unit (preregistered "CIs over sites").

    Each test terrain's false-safe rate and yield are first averaged over the
    repeats (and, with ``pool_elevations``, the elevations) in which it was a
    test terrain; the terrain means are then resampled with replacement. This
    accounts for terrains reappearing across repeats. Caveats:

    * The calibration draw is averaged out, so this is not a bound on a single deployment.
    * Terrains tested in the same repeat share one threshold and are not fully
      independent, so the interval is somewhat too narrow.
    * It describes this pool's terrains; terrains tested in few repeats weigh as much
      as terrains tested in many.
    * It covers mean false-safe (the CRC quantity), not the exceedance probability
      that the tolerance method (``_tq``) bounds.
    ``fs_n`` / ``yield_n`` give the number of terrains behind each interval.
    """
    d = terr
    if pool_elevations is not None:
        d = d[d["sun_el"].isin(pool_elevations)].copy()
        d["sun_el"] = "+".join(f"{e:g}" for e in pool_elevations)
    per_t = d.groupby(KEYS + ["sun_el", "terrain_id"])[["fs", "yield"]].mean().reset_index()
    rng = np.random.default_rng(seed)
    a = (1 - level) / 2
    out = []
    for key, g in per_t.groupby(KEYS + ["sun_el"]):
        row = dict(zip(KEYS + ["sun_el"], key))
        row["n_terrains"] = len(g)
        for c in ("fs", "yield"):
            v = g[c].to_numpy(float)
            v = v[np.isfinite(v)]
            row[f"{c}_n"] = int(v.size)
            if v.size == 0:
                row.update({f"{c}_mean": np.nan, f"{c}_lo": np.nan, f"{c}_hi": np.nan})
                continue
            boots = v[rng.integers(0, v.size, size=(n_boot, v.size))].mean(axis=1)
            row.update({f"{c}_mean": float(v.mean()), f"{c}_lo": float(np.quantile(boots, a)),
                        f"{c}_hi": float(np.quantile(boots, 1 - a))})
        out.append(row)
    return pd.DataFrame(out)
