"""Build the per-patch table: terrains x sun geometries x renderers."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from joblib import Parallel, delayed

from .features import ALL_FEATURES, add_context, patch_features
from .hazards import hazard_map, patch_labels
from .render import cast_shadow, observe, render_lambert, render_lunar_lambert
from .terrain import TerrainSpec, generate_terrain

RENDERERS = ("observed", "rendered", "rendered_ll")


@dataclass
class DatasetConfig:
    n_terrains: int = 16
    sun_elevations: tuple[float, ...] = (5.0, 10.0, 20.0, 35.0, 50.0)
    patch: int = 16
    max_hazard_fraction: float = 0.05
    baseline_m: float = 8.0
    slope_limit_deg: float = 10.0
    rock_limit_m: float = 0.5
    terrain_size: int = 256
    seed: int = 7
    # Forward model for the "observed" stand-in images. The defaults match the
    # lunar-Lambert calibration renderer (l = 0.6); change them for a
    # renderer-mismatch ablation. The calibration renderers are never changed.
    observe_l: float = 0.6
    observe_albedo_contrast: float = 0.12
    observe_noise: float = 0.02


def _one_terrain(tid: int, terrain_seed: int, geo_seeds: list[int], cfg: DatasetConfig, renderers,
                 keep_images: bool = False):
    terrain = generate_terrain(tid, seed=terrain_seed, spec=TerrainSpec(size=cfg.terrain_size))
    hz = hazard_map(terrain.dem, terrain.pixel_m, cfg.baseline_m, cfg.slope_limit_deg, cfg.rock_limit_m)
    labels, frac = patch_labels(hz["hazard"], cfg.patch, cfg.max_hazard_fraction)
    n_side = cfg.terrain_size // cfg.patch
    frames, images = [], {}
    for el, gs in zip(cfg.sun_elevations, geo_seeds):
        rng = np.random.default_rng(gs)
        az = float(rng.uniform(0, 360))
        shadow = cast_shadow(terrain.dem, terrain.pixel_m, az, el)
        for renderer in renderers:
            if renderer == "observed":
                img = observe(terrain.dem, terrain.pixel_m, az, el, rng, shadow=shadow,
                              lunar_lambert_l=cfg.observe_l, albedo_contrast=cfg.observe_albedo_contrast,
                              noise=cfg.observe_noise)
            elif renderer == "rendered":
                img = render_lambert(terrain.dem, terrain.pixel_m, az, el, shadow=shadow)
            elif renderer == "rendered_ll":
                img = render_lunar_lambert(terrain.dem, terrain.pixel_m, az, el, shadow=shadow)
            else:
                raise ValueError(renderer)
            if keep_images:
                images[(tid, float(el), renderer)] = (img.astype(np.float16), az)
            feats = add_context(patch_features(img, cfg.patch, az, el), n_side)
            df = pd.DataFrame(feats, columns=ALL_FEATURES)
            df["terrain_id"] = tid
            df["sun_el"] = el
            df["sun_az"] = az
            df["renderer"] = renderer
            df["patch_idx"] = np.arange(len(labels))
            df["hazard_frac"] = frac
            df["label"] = labels
            frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    return (df, images, labels.reshape(n_side, n_side)) if keep_images else df


def build_table(cfg: DatasetConfig, renderers: tuple[str, ...] = RENDERERS, n_jobs: int = -1,
                keep_images: bool = False):
    """One row per (terrain, sun elevation, renderer, patch).

    ``observed`` stands in for real orbital images; ``rendered`` (Lambert) and
    ``rendered_ll`` (lunar-Lambert) are DEM renders an operator could make for
    calibration. Labels come from the DEM only and are identical across rows of
    one patch. Seeds are drawn up front so results do not depend on n_jobs.
    """
    master = np.random.default_rng(cfg.seed)
    jobs = [(tid, int(master.integers(1 << 31)), [int(master.integers(1 << 31)) for _ in cfg.sun_elevations])
            for tid in range(cfg.n_terrains)]
    parts = Parallel(n_jobs=n_jobs)(delayed(_one_terrain)(t, s, g, cfg, renderers, keep_images) for t, s, g in jobs)
    if not keep_images:
        return pd.concat(parts, ignore_index=True)
    table = pd.concat([p[0] for p in parts], ignore_index=True)
    images = {k: v for p in parts for k, v in p[1].items()}
    grids = {int(p[0].terrain_id.iloc[0]): p[2] for p in parts}
    return table, images, grids


def split_terrains(terrain_ids, seed: int, fractions=(0.4, 0.3, 0.3)) -> dict[str, list[int]]:
    """Disjoint train / calibration / test terrains (no terrain in two splits)."""
    ids = np.array(sorted(set(int(t) for t in terrain_ids)))
    np.random.default_rng(seed).shuffle(ids)
    n_tr = int(round(fractions[0] * len(ids)))
    n_ca = int(round(fractions[1] * len(ids)))
    return {
        "train": sorted(ids[:n_tr].tolist()),
        "calib": sorted(ids[n_tr : n_tr + n_ca].tolist()),
        "test": sorted(ids[n_tr + n_ca :].tolist()),
    }
