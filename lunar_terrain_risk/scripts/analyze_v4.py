"""Pre-declared v4 readings (PREREGISTRATION.md, Addendum v4).

  python scripts/analyze_v4.py --base results/v4_base --mismatch results/v4_mismatch --old results/synthetic_v3

Writes results/v4_analysis.md with:
  * regression check: v4_base reproduces v3 pooled_fs / pooled_yield / AUROC per repeat
  * low-sun headline (5+10 pooled) for both runs, terrain-bootstrap CI
  * M1: rendered calibration + terrain CRC, mean terrain FS <= alpha + 0.02 at low sun
  * M2: renderer-gap sign vs violation, 2 x 2 table
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ALPHA, SLACK = 0.05, 0.02
LIMIT = ALPHA + SLACK
CRC = ["rendered_crc", "rendered_ll_crc", "oracle_crc"]
KEYS = ["regime", "model", "calibration"]


def regression(base: pd.DataFrame, old: pd.DataFrame) -> str:
    old = old[old.model != "unet"]
    k = ["repeat", "regime", "model", "calibration", "sun_el"]
    m = base.merge(old, on=k, suffixes=("", "_old"))
    lines = [f"rows matched: {len(m)} of {len(base)} (v4) / {len(old)} (v3 feature models)"]
    for c in ("pooled_fs", "pooled_yield", "auroc"):
        d = (m[c] - m[f"{c}_old"]).abs()
        lines.append(f"max |delta| {c}: {np.nanmax(d.to_numpy()):.2e}")
    return "\n".join(f"- {x}" for x in lines)


def headline(boot: pd.DataFrame) -> pd.DataFrame:
    low = boot[(boot.sun_el == "5+10") & boot.calibration.isin(CRC)]
    return low[KEYS + ["n_terrains", "fs_mean", "fs_lo", "fs_hi", "yield_mean", "yield_lo", "yield_hi"]]


def m1(low: pd.DataFrame) -> pd.DataFrame:
    t = low.copy()
    t["holds"] = t.fs_mean <= LIMIT
    return t.groupby("calibration").agg(cells=("holds", "size"), cells_holding=("holds", "sum"),
                                        worst_fs=("fs_mean", "max")).reset_index()


def m2(summary: pd.DataFrame, gap: pd.DataFrame) -> pd.DataFrame:
    s = summary.reset_index()
    s = s[s.calibration.isin(["rendered_crc", "rendered_ll_crc"])].copy()
    s["renderer"] = s.calibration.str.replace("_crc", "", regex=False)
    g = gap.groupby(["regime", "model", "renderer", "sun_el"])["median_shift"].mean().reset_index()
    j = s.merge(g, on=["regime", "model", "renderer", "sun_el"])
    j["gap_positive"] = j.median_shift > 0
    j["violation"] = j.terrain_fs_mean_mean > LIMIT
    return pd.crosstab(j.gap_positive, j.violation, rownames=["gap > 0"], colnames=["FS > 0.07"])


def section(name: str, run: Path) -> str:
    boot = pd.read_csv(run / "terrain_bootstrap.csv")
    summ = pd.read_csv(run / "summary.csv")
    gap = pd.read_csv(run / "renderer_gap.csv")
    low = headline(boot)
    vac = summ[summ.calibration.isin(CRC)]["frac_certifies_nothing"].max()
    out = [f"## {name}", "",
           f"Low sun (5°+10° pooled), terrain CRC, mean terrain false-safe with terrain-bootstrap 95% CI "
           f"(target ≤ {ALPHA}; M1 limit {LIMIT}).", "",
           low.round(3).to_markdown(index=False), "",
           "**M1**", "", m1(low).to_markdown(index=False), "",
           "**M2** (all elevations, rendered calibration, CRC)", "", m2(summ, gap).to_markdown(), "",
           f"Largest share of repeats where a CRC threshold certified nothing: {vac:.2f}", ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", type=Path, required=True)
    ap.add_argument("--mismatch", type=Path, required=True)
    ap.add_argument("--old", type=Path)
    ap.add_argument("--out", type=Path, default=Path("results/v4_analysis.md"))
    a = ap.parse_args()
    parts = ["# v4 analysis (SYNTHETIC, pre-declared readings)", ""]
    if a.old:
        parts += ["## Regression check: v4_base vs v3", "",
                  regression(pd.read_csv(a.base / "metrics_by_repeat.csv"),
                             pd.read_csv(a.old / "metrics_by_repeat.csv")), ""]
    parts += [section("v4_base (observed = lunar-Lambert l 0.6)", a.base),
              section("v4_mismatch (observed l 0.35, albedo 0.20, noise 0.04)", a.mismatch)]
    a.out.write_text("\n".join(parts), encoding="utf-8")
    print(a.out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
