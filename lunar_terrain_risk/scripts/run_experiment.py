"""Staged runner for the v3 synthetic experiment (feature models + U-Net).

  python scripts/run_experiment.py build    --config configs/v2_full.json --run RUN
  python scripts/run_experiment.py features --config configs/v2_full.json --run RUN
  python scripts/run_experiment.py unet     --config configs/v2_full.json --run RUN --repeats 0 5 --threads 6
  python scripts/run_experiment.py merge    --run RUN

The U-Net stage is optional: merge reports the feature models alone when no
U-Net outputs exist. Every stage stamps its outputs with the pool's SHA-256, and
merge refuses inputs from a different pool or an incomplete set of repeats.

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

from lunar_terrain_risk.benchmark import run, run_unet_repeat, to_arrays, write_reports  # noqa: E402
from lunar_terrain_risk.dataset import DatasetConfig, build_table  # noqa: E402
from lunar_terrain_risk.provenance import check_repeat_set, code_version, file_sha256  # noqa: E402

UNET_BUDGET = {"steps": 300, "eval_every": 25, "crop": 128, "batch": 16, "lr": 2e-3}


def load_cfg(path):
    raw = json.loads(Path(path).read_text())
    proto = {k: raw.pop(k) for k in ("alpha", "eps", "delta", "n_repeats") if k in raw}
    raw["sun_elevations"] = tuple(raw["sun_elevations"])
    return DatasetConfig(**raw), proto


def _stamp(out, name, pool_sha, **extra):
    """Record which pool and code produced a stage output."""
    (out / name).write_text(json.dumps({"pool_sha256": pool_sha, "code": code_version(), **extra}, indent=2))


def _check_stamps(out, pattern, pool_sha):
    for p in sorted(out.glob(pattern)):
        got = json.loads(p.read_text()).get("pool_sha256")
        if got != pool_sha:
            raise SystemExit(f"{p.name} was produced from a different pool ({got}); rerun that stage")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["build", "features", "unet", "merge"])
    ap.add_argument("--config")
    ap.add_argument("--run", required=True)
    ap.add_argument("--repeats", nargs=2, type=int, default=[0, 10])
    ap.add_argument("--threads", type=int, default=6)
    ap.add_argument("--force", action="store_true", help="build: overwrite an existing pool")
    a = ap.parse_args()
    out = Path("results") / a.run
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    if a.stage == "build":
        if (out / "pool.pkl").exists() and not a.force:
            raise SystemExit(f"{out / 'pool.pkl'} exists; results in {out} would no longer match it. "
                             "Use a new --run name, or --force.")
        cfg, proto = load_cfg(a.config)
        table, images, grids = build_table(cfg, keep_images=True)
        with open(out / "pool.pkl", "wb") as f:
            pickle.dump({"table": table, "images": images, "grids": grids, "cfg": asdict(cfg), "proto": proto}, f)
        print(f"built pool: {len(table)} rows, {len(images)} images, {time.time() - t0:.0f}s")
        return

    pool_sha = file_sha256(out / "pool.pkl")
    with open(out / "pool.pkl", "rb") as f:  # our own generated cache, never a downloaded file
        pool = pickle.load(f)
    proto = {k: v for k, v in pool["proto"].items() if k != "n_repeats"}
    n_repeats = pool["proto"].get("n_repeats", 10)

    if a.stage == "features":
        res, diag, terr = run(pool["table"], n_repeats=n_repeats, **proto)
        res.to_csv(out / "features_metrics.csv", index=False)
        diag.to_csv(out / "features_gap.csv", index=False)
        terr.to_csv(out / "features_terrain.csv.gz", index=False)
        _stamp(out, "features_meta.json", pool_sha, n_repeats=n_repeats)
        print(f"features done {time.time() - t0:.0f}s")

    elif a.stage == "unet":
        import torch
        torch.set_num_threads(a.threads)
        arr = to_arrays(pool["table"])
        for r in range(*a.repeats):
            t1 = time.time()
            rows, diag, logs, terr = run_unet_repeat(arr, pool["images"], pool["grids"], r,
                                                     patch=pool["cfg"]["patch"], source_min_el=20.0,
                                                     unet_kw=UNET_BUDGET, **proto)
            pd.DataFrame(rows).to_csv(out / f"unet_metrics_r{r}.csv", index=False)
            pd.DataFrame(diag).to_csv(out / f"unet_gap_r{r}.csv", index=False)
            pd.DataFrame(terr).to_csv(out / f"unet_terrain_r{r}.csv.gz", index=False)
            pd.DataFrame(logs).to_json(out / f"unet_log_r{r}.json", orient="records")
            _stamp(out, f"unet_meta_r{r}.json", pool_sha, repeat=r)
            print(f"unet repeat {r} done in {time.time() - t1:.0f}s", flush=True)

    elif a.stage == "merge":
        # Every input must come from this pool, and repeats must be complete with no duplicates.
        _check_stamps(out, "features_meta.json", pool_sha)
        _check_stamps(out, "unet_meta_r*.json", pool_sha)
        feats = pd.read_csv(out / "features_metrics.csv")
        check_repeat_set(sorted(feats.repeat.unique()), n_repeats)
        unet_files = sorted(out.glob("unet_metrics_r*.csv"))
        unet = pd.concat([pd.read_csv(p) for p in unet_files], ignore_index=True) if unet_files else None
        unet_repeats = []
        if unet is not None:
            unet_repeats = [int(p.stem.split("_r")[-1]) for p in unet_files]
            if not all((out / f"unet_meta_r{r}.json").exists() for r in unet_repeats):
                raise SystemExit("some U-Net outputs have no provenance stamp; rerun the unet stage")
            check_repeat_set(unet_repeats, n_repeats)
        res = pd.concat([feats] + ([unet] if unet is not None else []), ignore_index=True)
        gap = pd.concat([pd.read_csv(out / "features_gap.csv")] +
                        [pd.read_csv(out / f"unet_gap_r{r}.csv") for r in unet_repeats], ignore_index=True)
        terr = pd.concat([pd.read_csv(out / "features_terrain.csv.gz")] +
                         [pd.read_csv(out / f"unet_terrain_r{r}.csv.gz") for r in unet_repeats], ignore_index=True)
        write_reports(out, res, gap, terr)
        import scipy
        import sklearn
        env = {"python": platform.python_version(), "os": platform.platform(), "numpy": np.__version__,
               "scipy": scipy.__version__, "sklearn": sklearn.__version__}
        try:
            import torch
            env["torch"] = torch.__version__
        except ImportError:
            pass
        (out / "run.json").write_text(json.dumps({
            "label": "SYNTHETIC pipeline validation - not a scientific result",
            "config": pool["cfg"], "protocol": pool["proto"], "unet_budget": UNET_BUDGET,
            "pool_sha256": pool_sha, "code": code_version(),
            "split_seeds": [1000 + r for r in range(n_repeats)], "model_seeds": list(range(n_repeats)),
            "n_feature_repeats": int(feats.repeat.nunique()), "n_unet_repeats": len(unet_repeats),
            "env": env,
        }, indent=2, default=str))
        print(f"merged: {len(res)} rows, unet repeats {unet_repeats}")


if __name__ == "__main__":
    main()
