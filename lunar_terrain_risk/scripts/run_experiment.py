"""Staged runner for the v3 synthetic experiment (feature models + U-Net).

  python scripts/run_experiment.py build    --config configs/v2_full.json --run RUN
  python scripts/run_experiment.py features --config configs/v2_full.json --run RUN
  python scripts/run_experiment.py unet     --config configs/v2_full.json --run RUN --repeats 0 5 --threads 6
  python scripts/run_experiment.py merge    --run RUN

All stages read/write results/RUN/. The pool cache is our own generated data.
"""

from __future__ import annotations

import argparse
import json
import pickle
import platform
import sys
import time
from dataclasses import asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from lunar_terrain_risk.benchmark import run, run_unet_repeat, summarize, to_arrays  # noqa: E402
from lunar_terrain_risk.dataset import DatasetConfig, build_table  # noqa: E402

UNET_BUDGET = {"steps": 300, "eval_every": 25, "crop": 128, "batch": 16, "lr": 2e-3}


def load_cfg(path):
    raw = json.loads(Path(path).read_text())
    proto = {k: raw.pop(k) for k in ("alpha", "eps", "delta", "n_repeats") if k in raw}
    raw["sun_elevations"] = tuple(raw["sun_elevations"])
    return DatasetConfig(**raw), proto


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["build", "features", "unet", "merge"])
    ap.add_argument("--config")
    ap.add_argument("--run", required=True)
    ap.add_argument("--repeats", nargs=2, type=int, default=[0, 10])
    ap.add_argument("--threads", type=int, default=6)
    a = ap.parse_args()
    out = Path("results") / a.run
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    if a.stage == "build":
        cfg, proto = load_cfg(a.config)
        table, images, grids = build_table(cfg, keep_images=True)
        with open(out / "pool.pkl", "wb") as f:
            pickle.dump({"table": table, "images": images, "grids": grids, "cfg": asdict(cfg), "proto": proto}, f)
        print(f"built pool: {len(table)} rows, {len(images)} images, {time.time() - t0:.0f}s")
        return

    with open(out / "pool.pkl", "rb") as f:
        pool = pickle.load(f)
    proto = {k: v for k, v in pool["proto"].items() if k != "n_repeats"}

    if a.stage == "features":
        res, diag = run(pool["table"], n_repeats=pool["proto"].get("n_repeats", 10), **proto)
        res.to_csv(out / "features_metrics.csv", index=False)
        diag.to_csv(out / "features_gap.csv", index=False)
        print(f"features done {time.time() - t0:.0f}s")

    elif a.stage == "unet":
        import torch
        torch.set_num_threads(a.threads)
        arr = to_arrays(pool["table"])
        for r in range(*a.repeats):
            t1 = time.time()
            rows, diag, logs = run_unet_repeat(arr, pool["images"], pool["grids"], r, patch=pool["cfg"]["patch"],
                                               source_min_el=20.0, unet_kw=UNET_BUDGET, **proto)
            pd.DataFrame(rows).to_csv(out / f"unet_metrics_r{r}.csv", index=False)
            pd.DataFrame(diag).to_csv(out / f"unet_gap_r{r}.csv", index=False)
            pd.DataFrame(logs).to_json(out / f"unet_log_r{r}.json", orient="records")
            print(f"unet repeat {r} done in {time.time() - t1:.0f}s", flush=True)

    elif a.stage == "merge":
        feats = pd.read_csv(out / "features_metrics.csv")
        unet = pd.concat([pd.read_csv(p) for p in sorted(out.glob("unet_metrics_r*.csv"))], ignore_index=True)
        res = pd.concat([feats, unet], ignore_index=True)
        res.to_csv(out / "metrics_by_repeat.csv", index=False)
        gap = pd.concat([pd.read_csv(out / "features_gap.csv")] +
                        [pd.read_csv(p) for p in sorted(out.glob("unet_gap_r*.csv"))], ignore_index=True)
        gap.to_csv(out / "renderer_gap.csv", index=False)
        summarize(res).to_csv(out / "summary.csv")
        import sklearn, scipy, torch
        (out / "run.json").write_text(json.dumps({
            "label": "SYNTHETIC pipeline validation - not a scientific result",
            "config": pool["cfg"], "protocol": pool["proto"], "unet_budget": UNET_BUDGET,
            "n_unet_repeats": int(unet.repeat.nunique()),
            "env": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
                    "sklearn": sklearn.__version__, "torch": torch.__version__},
        }, indent=2, default=str))
        print(f"merged: {len(res)} rows, unet repeats {sorted(unet.repeat.unique())}")


if __name__ == "__main__":
    main()
