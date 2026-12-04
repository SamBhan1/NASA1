"""Landing-hazard ground truth derived from elevation, never from the image.

A pixel is hazardous if the slope over the lander baseline exceeds the slope
limit or if local relief inside the baseline (a rock/rim proxy) exceeds the
rock limit. Labels therefore do not change with illumination, which is what
lets the benchmark test illumination shift without label shift.
"""

from __future__ import annotations

import numpy as np
from scipy import ndimage


def hazard_map(
    z: np.ndarray,
    pixel_m: float,
    baseline_m: float = 8.0,
    slope_limit_deg: float = 10.0,
    rock_limit_m: float = 0.5,
) -> dict[str, np.ndarray]:
    w = max(1, int(round(baseline_m / pixel_m)))
    smooth = ndimage.uniform_filter(z, size=w, mode="nearest")
    d_row, d_col = np.gradient(smooth, pixel_m)
    slope_deg = np.degrees(np.arctan(np.hypot(d_row, d_col)))
    relief = ndimage.maximum_filter(np.abs(z - smooth), size=w, mode="nearest")
    hazard = (slope_deg > slope_limit_deg) | (relief > rock_limit_m)
    return {"slope_deg": slope_deg, "relief_m": relief, "hazard": hazard}


def patch_labels(hazard: np.ndarray, patch: int, max_hazard_fraction: float) -> tuple[np.ndarray, np.ndarray]:
    """Return (label, hazard_fraction) per non-overlapping patch, row-major."""
    h, w = hazard.shape
    blocks = hazard[: h - h % patch, : w - w % patch].reshape(h // patch, patch, w // patch, patch)
    frac = blocks.mean(axis=(1, 3)).ravel()
    return (frac > max_hazard_fraction).astype(int), frac
