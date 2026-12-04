"""Procedural lunar-like digital elevation models (DEMs).

The generator is a stand-in for real LOLA / LROC NAC DTM tiles. It combines a
self-affine (fractal) background, power-law crater populations with fresh and
degraded morphologies, and boulder fields concentrated around fresh craters.
All heights are in metres; ``pixel_m`` is the ground sample distance.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass
class TerrainSpec:
    size: int = 256
    pixel_m: float = 2.0
    hurst: float = 0.8
    background_rms_m: float = 2.5
    regional_tilt_deg: float = 3.0
    n_craters: int = 70
    crater_min_d_m: float = 6.0
    crater_max_d_m: float = 160.0
    crater_size_exponent: float = 1.8
    n_background_boulders: int = 60
    boulders_per_fresh_crater: int = 25


@dataclass
class Terrain:
    terrain_id: int
    dem: np.ndarray
    pixel_m: float
    craters: list[dict] = field(default_factory=list)
    n_boulders: int = 0


def fractal_surface(size: int, rng: np.random.Generator, hurst: float, rms_m: float) -> np.ndarray:
    """Isotropic self-affine surface via spectral synthesis."""
    k = np.sqrt(np.fft.fftfreq(size)[None, :] ** 2 + np.fft.fftfreq(size)[:, None] ** 2)
    k[0, 0] = np.inf
    amplitude = k ** (-(hurst + 1.0))
    phase = rng.uniform(0.0, 2.0 * np.pi, (size, size))
    z = np.fft.ifft2(amplitude * np.exp(1j * phase)).real
    z -= z.mean()
    return z * (rms_m / z.std())


def _add_crater(z: np.ndarray, cy: float, cx: float, d_m: float, pixel_m: float, freshness: float) -> None:
    r_px = d_m / 2.0 / pixel_m
    half = int(np.ceil(2.5 * r_px)) + 1
    y0, y1 = max(0, int(cy) - half), min(z.shape[0], int(cy) + half + 1)
    x0, x1 = max(0, int(cx) - half), min(z.shape[1], int(cx) + half + 1)
    if y0 >= y1 or x0 >= x1:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1]
    rr = np.hypot(yy - cy, xx - cx) / max(r_px, 1e-6)
    depth = (0.08 + 0.12 * freshness) * d_m  # d/D ~0.2 fresh, ~0.08 degraded
    rim = (0.01 + 0.03 * freshness) * d_m
    inside = depth * (rr**2 - 1.0) + rim
    outside = rim * np.clip(rr, 1.0, None) ** -3.0
    z[y0:y1, x0:x1] += np.where(rr < 1.0, inside, outside)


def _add_boulder(z: np.ndarray, cy: float, cx: float, height_m: float, sigma_px: float) -> None:
    half = int(np.ceil(3 * sigma_px)) + 1
    y0, y1 = max(0, int(cy) - half), min(z.shape[0], int(cy) + half + 1)
    x0, x1 = max(0, int(cx) - half), min(z.shape[1], int(cx) + half + 1)
    if y0 >= y1 or x0 >= x1:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1]
    z[y0:y1, x0:x1] += height_m * np.exp(-((yy - cy) ** 2 + (xx - cx) ** 2) / (2 * sigma_px**2))


def generate_terrain(terrain_id: int, seed: int, spec: TerrainSpec | None = None) -> Terrain:
    spec = spec or TerrainSpec()
    rng = np.random.default_rng(seed)
    n = spec.size
    z = fractal_surface(n, rng, spec.hurst, spec.background_rms_m)

    tilt = np.tan(np.radians(rng.uniform(0, spec.regional_tilt_deg)))
    tilt_dir = rng.uniform(0, 2 * np.pi)
    yy, xx = np.mgrid[0:n, 0:n] * spec.pixel_m
    z += tilt * (np.cos(tilt_dir) * xx + np.sin(tilt_dir) * yy)

    craters: list[dict] = []
    u = rng.uniform(size=spec.n_craters)
    diameters = spec.crater_min_d_m * (1 - u) ** (-1.0 / spec.crater_size_exponent)
    diameters = np.clip(diameters, spec.crater_min_d_m, spec.crater_max_d_m)
    for d_m in sorted(diameters, reverse=True):  # large first so small ones superpose
        cy, cx = rng.uniform(-0.1 * n, 1.1 * n, size=2)
        freshness = float(rng.beta(1.2, 2.0))
        _add_crater(z, cy, cx, float(d_m), spec.pixel_m, freshness)
        craters.append({"cy": float(cy), "cx": float(cx), "d_m": float(d_m), "freshness": freshness})

    n_boulders = 0
    for _ in range(spec.n_background_boulders):
        _add_boulder(z, *rng.uniform(0, n, 2), rng.uniform(0.3, 1.2), rng.uniform(0.6, 1.2))
        n_boulders += 1
    for c in craters:
        if c["freshness"] > 0.55 and c["d_m"] > 20:
            r_px = c["d_m"] / 2 / spec.pixel_m
            for _ in range(spec.boulders_per_fresh_crater):
                ang = rng.uniform(0, 2 * np.pi)
                dist = r_px * rng.uniform(0.6, 1.8)
                _add_boulder(
                    z,
                    c["cy"] + dist * np.sin(ang),
                    c["cx"] + dist * np.cos(ang),
                    rng.uniform(0.5, 2.5),
                    rng.uniform(0.6, 1.5),
                )
                n_boulders += 1

    return Terrain(terrain_id=terrain_id, dem=z, pixel_m=spec.pixel_m, craters=craters, n_boulders=n_boulders)
