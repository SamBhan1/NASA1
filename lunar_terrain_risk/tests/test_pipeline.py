import numpy as np
import pytest

from lunar_terrain_risk.conformal import certify_safe, false_safe_threshold, mondrian_thresholds
from lunar_terrain_risk.dataset import DatasetConfig, build_table, split_terrains
from lunar_terrain_risk.features import FEATURE_NAMES, patch_features
from lunar_terrain_risk.hazards import hazard_map, patch_labels
from lunar_terrain_risk.render import cast_shadow, observe, render_lambert
from lunar_terrain_risk.terrain import generate_terrain


# --- hazards ---------------------------------------------------------------

def test_flat_ground_is_safe():
    hz = hazard_map(np.zeros((64, 64)), pixel_m=2.0)
    assert not hz["hazard"].any()


def test_steep_plane_is_hazardous_and_gentle_plane_is_not():
    x = np.arange(64)[None, :] * 2.0
    steep = np.repeat(np.tan(np.radians(20)) * x, 64, axis=0)
    gentle = np.repeat(np.tan(np.radians(5)) * x, 64, axis=0)
    assert hazard_map(steep, 2.0)["hazard"][8:-8, 8:-8].all()
    assert not hazard_map(gentle, 2.0)["hazard"][8:-8, 8:-8].any()


def test_single_boulder_is_flagged():
    z = np.zeros((64, 64))
    z[32, 32] = 1.0
    assert hazard_map(z, 2.0)["hazard"][32, 32]


def test_patch_labels_threshold():
    h = np.zeros((32, 32), dtype=bool)
    h[:16, :16] = True
    labels, frac = patch_labels(h, 16, 0.05)
    assert labels.tolist() == [1, 0, 0, 0] and frac[0] == 1.0


# --- rendering -------------------------------------------------------------

def test_flat_plane_has_no_shadow_even_at_low_sun():
    assert not cast_shadow(np.zeros((32, 32)), 2.0, az_deg=90, el_deg=3).any()


def test_wall_casts_shadow_on_side_away_from_sun():
    z = np.zeros((40, 40))
    z[:, 20] = 10.0  # north-south wall
    sh = cast_shadow(z, 2.0, az_deg=90, el_deg=10)  # sun in the east
    assert sh[20, 10:19].any()       # west side shadowed
    assert not sh[20, 22:].any()     # east side lit


def test_renderers_are_bounded_and_illumination_dependent():
    t = generate_terrain(0, seed=1)
    rng = np.random.default_rng(0)
    lo = observe(t.dem, t.pixel_m, 45, 5, rng)
    hi = observe(t.dem, t.pixel_m, 45, 50, rng)
    lam = render_lambert(t.dem, t.pixel_m, 45, 5)
    for img in (lo, hi, lam):
        assert img.min() >= 0 and img.max() <= 1
    assert (lo < 0.05).mean() > (hi < 0.05).mean()  # more shadow at low sun


def test_features_shape():
    img = np.random.default_rng(0).uniform(size=(64, 64))
    f = patch_features(img, 16, 30.0, 10.0)
    assert f.shape == (16, len(FEATURE_NAMES)) and np.isfinite(f).all()


# --- conformal certificate -------------------------------------------------

def test_false_safe_bound_holds_under_exchangeability():
    rng = np.random.default_rng(0)
    alpha, rates = 0.1, []
    for _ in range(300):
        cal = rng.beta(4, 2, size=200)   # hazard scores of hazardous calibration patches
        test = rng.beta(4, 2, size=200)  # same distribution at test time
        t = false_safe_threshold(cal, alpha)
        rates.append(certify_safe(test, t).mean())
    assert np.mean(rates) <= alpha + 0.01
    assert np.mean(rates) >= 0.5 * alpha  # power: a threshold of -inf would fail here


def test_too_few_hazardous_examples_certifies_nothing():
    t = false_safe_threshold(np.array([0.9, 0.8]), alpha=0.05)
    assert not certify_safe(np.array([0.0, 0.1]), t).any()


def test_mondrian_groups_independent():
    scores = np.array([0.1, 0.2, 0.9, 0.95])
    labels = np.array([1, 1, 1, 1])
    groups = np.array([5, 5, 50, 50])
    th = mondrian_thresholds(scores, labels, groups, alpha=0.5)
    assert th[5] < th[50]


# --- leakage ---------------------------------------------------------------

def test_terrain_splits_are_disjoint_and_complete():
    s = split_terrains(range(16), seed=3)
    tr, ca, te = map(set, (s["train"], s["calib"], s["test"]))
    assert not (tr & ca or tr & te or ca & te)
    assert tr | ca | te == set(range(16))


@pytest.fixture(scope="module")
def small_table():
    return build_table(DatasetConfig(n_terrains=4, terrain_size=64, sun_elevations=(5.0, 35.0)))


def test_labels_do_not_change_with_illumination_or_renderer(small_table):
    g = small_table.groupby(["terrain_id", "patch_idx"])["label"].nunique()
    assert (g == 1).all()


def test_no_terrain_crosses_splits_in_table(small_table):
    s = split_terrains(small_table.terrain_id.unique(), seed=7)
    for a, b in (("train", "test"), ("train", "calib"), ("calib", "test")):
        assert not set(small_table[small_table.terrain_id.isin(s[a])].terrain_id) & set(s[b])


def test_features_do_not_use_dem(small_table):
    leaked = {"slope", "relief", "hazard", "dem", "elev"}
    assert not any(any(k in f for k in leaked) for f in FEATURE_NAMES)


# --- terrain-level guarantees ----------------------------------------------

from lunar_terrain_risk.conformal import (  # noqa: E402
    crc_terrain_threshold, quantile_terrain_threshold, weighted_certify,
)


def _clustered_terrains(rng, n_terrains, n_haz=60):
    """Hazard scores with a strong per-terrain offset (spatial correlation)."""
    s, t = [], []
    for k in range(n_terrains):
        off = rng.normal(0, 0.15)
        s.append(np.clip(rng.beta(4, 2, n_haz) + off, 0, 1))
        t.append(np.full(n_haz, k))
    return np.concatenate(s), np.concatenate(t)


def _terrain_fs(scores_by_terrain, tau):
    return np.array([(s < tau).mean() for s in scores_by_terrain])


def test_crc_controls_expected_terrain_false_safe_under_clustering():
    rng = np.random.default_rng(1)
    alpha, risks = 0.10, []
    for _ in range(400):
        s, t = _clustered_terrains(rng, 20)
        tau = crc_terrain_threshold(s, np.ones_like(s, dtype=int), t, alpha)
        s_new, _ = _clustered_terrains(rng, 1)
        risks.append((s_new < tau).mean())
    assert np.mean(risks) <= alpha + 0.01
    assert np.mean(risks) >= 0.25 * alpha  # power: certifying nothing would fail here


def test_patch_level_threshold_is_optimistic_under_clustering():
    """The patch-level method does NOT give per-terrain control when terrains differ."""
    rng = np.random.default_rng(2)
    alpha, exceed = 0.10, []
    for _ in range(300):
        s, _ = _clustered_terrains(rng, 6)
        tau = false_safe_threshold(s, alpha)
        s_new, _ = _clustered_terrains(rng, 1)
        exceed.append((s_new < tau).mean() > 2 * alpha)
    assert np.mean(exceed) > 0.1  # a sizeable share of new terrains see > 2x the target


def test_quantile_terrain_tolerance_guarantee():
    rng = np.random.default_rng(3)
    eps, delta, viol = 0.10, 0.10, []
    for _ in range(400):
        s, t = _clustered_terrains(rng, 20)
        tau = quantile_terrain_threshold(s, np.ones_like(s, dtype=int), t, eps, delta)
        s_new, _ = _clustered_terrains(rng, 1)
        viol.append((s_new < tau).mean() > eps)
    assert np.mean(viol) <= delta + 0.03
    assert np.isfinite(tau)  # power: the guarantee is not met by certifying nothing


def test_crc_infeasible_with_too_few_terrains():
    s = np.random.default_rng(0).uniform(size=100)
    t = np.repeat(np.arange(10), 10)
    assert crc_terrain_threshold(s, np.ones(100, dtype=int), t, alpha=0.05) == -np.inf  # needs n >= 19


def test_weighted_equals_unweighted_with_unit_weights():
    rng = np.random.default_rng(4)
    cal, test = rng.uniform(size=200), rng.uniform(size=500)
    a = weighted_certify(cal, np.ones(200), test, np.ones(500), alpha=0.1)
    b = certify_safe(test, false_safe_threshold(cal, 0.1))
    assert (a == b).mean() > 0.99


# --- U-Net -------------------------------------------------------------------

torch = pytest.importorskip("torch")


def test_unet_patch_output_shape_and_order():
    from lunar_terrain_risk.unet import UNet, patch_logits, predict_patch_probs
    m = UNet().eval()
    x = np.random.default_rng(0).uniform(size=(2, 4, 64, 64)).astype(np.float32)
    assert tuple(patch_logits(m, torch.from_numpy(x), 16).shape) == (2, 4, 4)
    p = predict_patch_probs(m, x, 16)
    assert p.shape == (2, 16) and np.all((p >= 0) & (p <= 1))


def test_unet_input_has_no_dem_channel():
    from lunar_terrain_risk.unet import make_input
    x = make_input(np.zeros((32, 32)), 90.0, 10.0)
    assert x.shape == (4, 32, 32)  # image + 3 sun-geometry channels only


def test_unet_end_to_end_mini_run_uses_same_protocol():
    from lunar_terrain_risk.benchmark import run_unet_repeat, to_arrays
    table, images, grids = build_table(DatasetConfig(n_terrains=24, terrain_size=128, sun_elevations=(5.0, 35.0)),
                                       keep_images=True, n_jobs=1)
    rows, diag, logs, terr = run_unet_repeat(to_arrays(table), images, grids, repeat=0, alpha=0.1, eps=0.1,
                                             delta=0.2, source_min_el=20.0, patch=16, n_val_terrains=3,
                                             unet_kw={"steps": 4, "eval_every": 2, "crop": 64, "batch": 4})
    calibs = {r["calibration"] for r in rows}
    assert {"source_patch", "weighted_patch", "rendered_crc", "rendered_ll_crc", "oracle_tq"} <= calibs
    assert {r["regime"] for r in rows} == {"source_only", "augmented"}
    assert all(np.isfinite(r["auroc"]) for r in rows)
    assert {t["calibration"] for t in terr} == calibs and all(0 <= t["fs"] <= 1 for t in terr)


# --- reporting: metric unit, vacuous certificates, NaN counts, bootstrap ------

import pandas as pd  # noqa: E402

from lunar_terrain_risk.benchmark import (  # noqa: E402
    _per_terrain_stats, low_sun_summary, summarize, terrain_bootstrap, threshold_status,
)


def test_terrain_fs_counts_hazard_free_terrains_as_zero():
    # terrain 0: 2 hazards, 1 certified -> FS 0.5 ; terrain 1: no hazards -> FS 0 (the unit CRC bounds)
    y = np.array([1, 1, 0, 0, 0])
    cert = np.array([True, False, True, True, False])
    t = np.array([0, 0, 0, 1, 1])
    s = _per_terrain_stats(y, cert, t, eps=0.1)
    assert s["terrain_fs_mean"] == pytest.approx(0.25)        # all terrains, hazard-free = 0
    assert s["terrain_fs_mean_hazardous"] == pytest.approx(0.5)  # conditional on having hazards
    assert s["n_terrains"] == 2 and s["n_terrains_with_hazard"] == 1
    assert s["terrain_fs_exceed_eps"] == pytest.approx(0.5)


def test_threshold_status_flags_vacuous_certificates():
    assert threshold_status(-np.inf) == "certifies_nothing"
    assert threshold_status(np.inf) == "certifies_all"
    assert threshold_status(0.3) == "ok"
    assert threshold_status(np.nan) == "n/a"


def test_small_pool_marks_crc_rows_vacuous():
    from lunar_terrain_risk.benchmark import run_repeat, to_arrays
    table = build_table(DatasetConfig(n_terrains=12, terrain_size=128, sun_elevations=(5.0, 35.0)), n_jobs=1)
    rows, _, terr = run_repeat(to_arrays(table), 0, alpha=0.05, eps=0.1, delta=0.1, source_min_el=20.0,
                               regimes=("source_only",))
    crc = [r for r in rows if r["calibration"].endswith("_crc")]
    assert crc and all(r["threshold_status"] == "certifies_nothing" for r in crc)  # 4 calib terrains < 19
    assert all(r["n_certified"] == 0 for r in crc)
    assert {t["terrain_id"] for t in terr} == set(split_terrains(range(12), seed=1000)["test"])  # test only


def test_summarize_reports_counts_and_vacuous_share():
    res = pd.DataFrame({
        "regime": "a", "model": "m", "calibration": "c", "sun_el": 5.0,
        "pooled_fs": [0.1, np.nan, 0.3], "terrain_fs_mean": [0.0, 0.1, 0.2],
        "terrain_fs_exceed_eps": [0.0, 0.0, 0.0], "pooled_yield": [0.5, 0.5, 0.5],
        "terrain_yield_mean": [0.5, 0.5, 0.5],
        "threshold_status": ["certifies_nothing", "ok", "ok"],
    })
    s = summarize(res).iloc[0]
    assert s["pooled_fs_n"] == 2 and s["n_repeats"] == 3
    assert s["frac_certifies_nothing"] == pytest.approx(1 / 3)
    assert s["pooled_fs_mean"] == pytest.approx(0.2)


def _terrain_rows():
    rows = []
    for rep in range(4):
        for t in range(6):
            for el in (5.0, 10.0):
                rows.append({"repeat": rep, "regime": "a", "model": "m", "calibration": "c", "sun_el": el,
                             "terrain_id": t, "fs": 0.1 * (t % 3), "yield": 0.5})
    return pd.DataFrame(rows)


def test_terrain_bootstrap_resamples_terrains_not_repeats():
    b = terrain_bootstrap(_terrain_rows(), n_boot=500, seed=0).iloc[0]
    assert b["n_terrains"] == 6                       # unit = terrain, repeats averaged within terrain
    assert b["fs_mean"] == pytest.approx(0.1)
    assert b["fs_lo"] <= b["fs_mean"] <= b["fs_hi"] and b["fs_hi"] - b["fs_lo"] > 0


def test_terrain_bootstrap_pools_low_sun_per_terrain():
    b = terrain_bootstrap(_terrain_rows(), n_boot=200, seed=0, pool_elevations=(5.0, 10.0))
    assert len(b) == 1 and b.iloc[0]["sun_el"] == "5+10" and b.iloc[0]["n_terrains"] == 6


def test_low_sun_summary_pools_within_repeat_first():
    res = pd.DataFrame({"regime": "a", "model": "m", "calibration": "c",
                        "repeat": [0, 0, 1, 1], "sun_el": [5.0, 10.0, 5.0, 10.0],
                        "terrain_fs_mean": [0.0, 0.2, 0.2, 0.4]})
    s = low_sun_summary(res, cols=("terrain_fs_mean",)).iloc[0]
    assert s["terrain_fs_mean_mean"] == pytest.approx(0.2)  # repeat means 0.1 and 0.3
    assert s["terrain_fs_mean_min"] == pytest.approx(0.1) and s["terrain_fs_mean_max"] == pytest.approx(0.3)


# --- provenance ----------------------------------------------------------------

from lunar_terrain_risk.provenance import check_repeat_set, file_sha256  # noqa: E402


def test_check_repeat_set_rejects_gaps_and_extras():
    check_repeat_set([0, 1, 2], 3)
    with pytest.raises(ValueError):
        check_repeat_set([0, 2], 3)
    with pytest.raises(ValueError):
        check_repeat_set([0, 1, 2, 3], 3)


def test_file_sha256_changes_with_content(tmp_path):
    p = tmp_path / "a.bin"
    p.write_bytes(b"x")
    h1 = file_sha256(p)
    p.write_bytes(b"y")
    assert file_sha256(p) != h1 and len(h1) == 64


# --- renderer-mismatch ablation -------------------------------------------------

def test_observe_parameters_come_from_config():
    base = DatasetConfig(n_terrains=1, terrain_size=64, sun_elevations=(35.0,))
    alt = DatasetConfig(n_terrains=1, terrain_size=64, sun_elevations=(35.0,), observe_l=0.3,
                        observe_albedo_contrast=0.2, observe_noise=0.04)
    a = build_table(base, n_jobs=1)
    b = build_table(alt, n_jobs=1)
    obs = lambda d: d[d.renderer == "observed"]  # noqa: E731
    ren = lambda d: d[d.renderer == "rendered_ll"]  # noqa: E731
    assert not np.allclose(obs(a)[FEATURE_NAMES].to_numpy(), obs(b)[FEATURE_NAMES].to_numpy())
    assert np.allclose(ren(a)[FEATURE_NAMES].to_numpy(), ren(b)[FEATURE_NAMES].to_numpy())  # renderer unchanged


def test_threshold_status_handles_float32_nan():
    assert threshold_status(np.float32("nan")) == "n/a"
    assert threshold_status(np.float32(0.2)) == "ok"


def test_summaries_expose_vacuous_rows_in_low_sun_headline():
    res = pd.DataFrame({"regime": "a", "model": "m", "calibration": "c", "repeat": [0, 0],
                        "sun_el": [5.0, 10.0], "terrain_fs_mean": [0.0, 0.04],
                        "threshold_status": ["certifies_nothing", "ok"], "n_certified": [0, 30]})
    s = low_sun_summary(res, cols=("terrain_fs_mean",)).iloc[0]
    assert s["frac_certifies_nothing"] == pytest.approx(0.5) and s["n_certified_mean"] == pytest.approx(15)
