"""Hand-crafted per-patch image features plus known sun geometry.

Sun azimuth/elevation are mission metadata (known at image time), so using
them as inputs is legitimate. Nothing here touches the DEM.
"""

from __future__ import annotations

import numpy as np
from scipy import ndimage

FEATURE_NAMES = [
    "mean", "std", "p05", "p95", "shadow_frac", "dark_frac", "bright_frac",
    "grad_mean", "grad_p95", "sun_grad_abs", "sun_grad_std", "lap_std",
    "mean_over_sin_el", "std_over_sin_el", "sun_el_deg", "cot_el",
]


def _blocks(a: np.ndarray, p: int) -> np.ndarray:
    h, w = a.shape
    a = a[: h - h % p, : w - w % p]
    return a.reshape(h // p, p, w // p, p).transpose(0, 2, 1, 3).reshape(-1, p * p)


def patch_features(img: np.ndarray, patch: int, sun_az_deg: float, sun_el_deg: float) -> np.ndarray:
    d_row, d_col = np.gradient(img)
    az = np.radians(sun_az_deg)
    sun_grad = d_row * -np.cos(az) + d_col * np.sin(az)
    grad = np.hypot(d_row, d_col)
    lap = ndimage.laplace(img)

    b_img, b_grad, b_sun, b_lap = (_blocks(x, patch) for x in (img, grad, sun_grad, lap))
    sin_el = np.sin(np.radians(sun_el_deg))
    n = b_img.shape[0]
    cols = [
        b_img.mean(1), b_img.std(1),
        np.percentile(b_img, 5, axis=1), np.percentile(b_img, 95, axis=1),
        (b_img < 0.05).mean(1), (b_img < 0.15).mean(1), (b_img > 0.85).mean(1),
        b_grad.mean(1), np.percentile(b_grad, 95, axis=1),
        np.abs(b_sun).mean(1), b_sun.std(1), b_lap.std(1),
        b_img.mean(1) / sin_el, b_img.std(1) / sin_el,
        np.full(n, sun_el_deg), np.full(n, 1.0 / np.tan(np.radians(sun_el_deg))),
    ]
    return np.column_stack(cols)


CONTEXT_BASE = ["mean", "std", "shadow_frac", "grad_p95", "sun_grad_std", "lap_std"]


def add_context(feats: np.ndarray, n_side: int) -> np.ndarray:
    """Append 3x3-neighbourhood means of a few features (patch grid is row-major).

    Hazards such as crater rims span patch borders, so a patch's neighbours carry
    signal. Uses only image-derived features, never the DEM.
    """
    idx = [FEATURE_NAMES.index(n) for n in CONTEXT_BASE]
    grid = feats[:, idx].reshape(n_side, n_side, len(idx))
    ctx = np.stack([ndimage.uniform_filter(grid[..., j], size=3, mode="nearest") for j in range(len(idx))], axis=-1)
    return np.hstack([feats, ctx.reshape(-1, len(idx))])


CONTEXT_NAMES = [f"ctx_{n}" for n in CONTEXT_BASE]
ALL_FEATURES = FEATURE_NAMES + CONTEXT_NAMES
