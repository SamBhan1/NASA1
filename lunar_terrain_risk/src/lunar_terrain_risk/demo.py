"""Run the synthetic benchmark (v2) and write results/<run_id>/."""

from __future__ import annotations

import argparse
import json
import os
import platform
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import sklearn

from .benchmark import run, write_reports
from .dataset import DatasetConfig, build_table
from .provenance import code_version


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default=None, help="JSON with DatasetConfig fields + alpha/eps/delta/n_repeats")
    ap.add_argument("--out", default="results")
    ap.add_argument("--quick", action="store_true", help="small run for smoke tests")
    args = ap.parse_args(argv)

    raw = json.loads(Path(args.config).read_text()) if args.config else {}
    proto = {k: raw.pop(k) for k in ("alpha", "eps", "delta", "n_repeats") if k in raw}
    if "sun_elevations" in raw:
        raw["sun_elevations"] = tuple(raw["sun_elevations"])
    cfg = DatasetConfig(**raw)
    if args.quick:
        cfg.n_terrains, cfg.terrain_size = 24, 128
        proto["n_repeats"] = 2

    t0 = time.time()
    table = build_table(cfg)
    t_build = time.time() - t0
    res, diag, terr = run(table, **proto)

    run_id = time.strftime("synthetic_v2_%Y%m%d_%H%M%S") + f"_{os.getpid()}"  # pid: no same-second overwrite
    out = Path(args.out) / run_id
    out.mkdir(parents=True, exist_ok=False)
    write_reports(out, res, diag, terr)
    (out / "run.json").write_text(json.dumps({
        "label": "SYNTHETIC pipeline validation - not a scientific result",
        "config": asdict(cfg), "protocol": proto,
        "patch_positive_rate": float(table[table.renderer == "observed"].label.mean()),
        "seconds_build": round(t_build, 1), "seconds_total": round(time.time() - t0, 1),
        "code": code_version(),
        "env": {"python": platform.python_version(), "numpy": np.__version__,
                "scipy": scipy.__version__, "sklearn": sklearn.__version__},
    }, indent=2, default=str))
    print(f"SYNTHETIC v2 results -> {out}  ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
