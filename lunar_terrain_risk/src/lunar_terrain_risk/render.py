"""Orthographic, nadir-looking image formation from a DEM.

Two renderers are provided on purpose:

* ``observe``  - the stand-in for a real orbital image: lunar-Lambert photometry,
  spatially varying albedo, cast shadows, auto-exposure and sensor noise.
* ``render_lambert`` - the cheap physics renderer an operator would run on a
  DEM to synthesize calibration images at a planned sun geometry: pure Lambert,
  uniform albedo, cast shadows, no albedo texture.

The gap between them is a deliberately small sim-to-real gap; real NAC images
differ from any renderer far more.

Conventions: rows increase southward, columns eastward; azimuth is measured
clockwise from north; elevation is above the local horizon.
"""

from __future__ import annotations

import numpy as np
from scipy import ndimage


def _normals(z: np.ndarray, pixel_m: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    dz_drow, dz_dcol = np.gradient(z, pixel_m)
    gx, gy = dz_dcol, -dz_drow  # east, north
    norm = np.sqrt(gx**2 + gy**2 + 1.0)
    return -gx / norm, -gy / norm, 1.0 / norm


def sun_vector(az_deg: float, el_deg: float) -> np.ndarray:
    az, el = np.radians(az_deg), np.radians(el_deg)
    return np.array([np.sin(az) * np.cos(el), np.cos(az) * np.cos(el), np.sin(el)])


def cast_shadow(z: np.ndarray, pixel_m: float, az_deg: float, el_deg: float, max_steps: int = 200) -> np.ndarray:
    """Boolean mask of pixels whose line of sight to the sun is blocked."""
    az = np.radians(az_deg)
    d_row, d_col = -np.cos(az), np.sin(az)  # one pixel step toward the sun
    rise = pixel_m * np.tan(np.radians(el_deg))
    relief = float(z.max() - z.min())
    steps = int(min(max_steps, np.ceil(relief / max(rise, 1e-9))))
    shadow = np.zeros(z.shape, dtype=bool)
    for k in range(1, steps + 1):
        ahead = ndimage.shift(z, (-k * d_row, -k * d_col), order=1, mode="nearest")
        shadow |= ahead > z + k * rise + 1e-6
    return shadow


def _incidence(z: np.ndarray, pixel_m: float, az_deg: float, el_deg: float) -> tuple[np.ndarray, np.ndarray]:
    nx, ny, nz = _normals(z, pixel_m)
    s = sun_vector(az_deg, el_deg)
    cos_i = np.clip(nx * s[0] + ny * s[1] + nz * s[2], 0.0, None)
    return cos_i, nz  # nadir camera: cos(emission) = nz


def _expose(radiance: np.ndarray, rng: np.random.Generator | None, noise: float) -> np.ndarray:
    scale = np.percentile(radiance, 99.5)
    img = radiance / max(scale, 1e-9)
    if rng is not None and noise > 0:
        img = img + rng.normal(0.0, noise, img.shape)
    return np.clip(img, 0.0, 1.0)


def _lunar_lambert(cos_i: np.ndarray, cos_e: np.ndarray, l: float) -> np.ndarray:
    ls = cos_i / np.clip(cos_i + cos_e, 1e-6, None)
    return 2.0 * l * ls + (1.0 - l) * cos_i


def observe(
    z: np.ndarray,
    pixel_m: float,
    az_deg: float,
    el_deg: float,
    rng: np.random.Generator,
    lunar_lambert_l: float = 0.6,
    albedo_contrast: float = 0.12,
    noise: float = 0.02,
    shadow: np.ndarray | None = None,
) -> np.ndarray:
    """Stand-in for a real orbital image (lunar-Lambert, albedo texture, noise)."""
    cos_i, cos_e = _incidence(z, pixel_m, az_deg, el_deg)
    photometric = _lunar_lambert(cos_i, cos_e, lunar_lambert_l)
    albedo = 1.0 + albedo_contrast * ndimage.gaussian_filter(rng.normal(size=z.shape), 6.0) * 6.0
    if shadow is None:
        shadow = cast_shadow(z, pixel_m, az_deg, el_deg)
    scatter = 0.015  # faint secondary illumination inside shadows
    return _expose(albedo * photometric * np.where(shadow, 0.0, 1.0) + scatter, rng, noise)


def render_lambert(z, pixel_m, az_deg, el_deg, shadow: np.ndarray | None = None) -> np.ndarray:
    """Cheapest calibration renderer: pure Lambert, uniform albedo, no noise."""
    cos_i, _ = _incidence(z, pixel_m, az_deg, el_deg)
    if shadow is None:
        shadow = cast_shadow(z, pixel_m, az_deg, el_deg)
    return _expose(cos_i * np.where(shadow, 0.0, 1.0), None, 0.0)


def render_lunar_lambert(z, pixel_m, az_deg, el_deg, lunar_lambert_l: float = 0.6,
                         shadow: np.ndarray | None = None) -> np.ndarray:
    """Better calibration renderer: correct photometric function, but still no
    albedo texture or noise (a renderer never knows the real albedo map)."""
    cos_i, cos_e = _incidence(z, pixel_m, az_deg, el_deg)
    if shadow is None:
        shadow = cast_shadow(z, pixel_m, az_deg, el_deg)
    return _expose(_lunar_lambert(cos_i, cos_e, lunar_lambert_l) * np.where(shadow, 0.0, 1.0) + 0.015, None, 0.0)
