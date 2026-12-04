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
    rows, diag, logs = run_unet_repeat(to_arrays(table), images, grids, repeat=0, alpha=0.1, eps=0.1, delta=0.2,
                                       source_min_el=20.0, patch=16, n_val_terrains=3,
                                       unet_kw={"steps": 4, "eval_every": 2, "crop": 64, "batch": 4})
    calibs = {r["calibration"] for r in rows}
    assert {"source_patch", "weighted_patch", "rendered_crc", "rendered_ll_crc", "oracle_tq"} <= calibs
    assert {r["regime"] for r in rows} == {"source_only", "augmented"}
    assert all(np.isfinite(r["auroc"]) for r in rows)
