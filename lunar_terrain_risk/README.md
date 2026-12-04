# Lunar Terrain Risk: certified false-safe hazard maps under illumination shift

Research prototype for prompt **4B** in [`../prompts/END_TO_END_RESEARCH_PROMPTS.md`](../prompts/END_TO_END_RESEARCH_PROMPTS.md).

> Can a compact model predict lander-scale hazard from a single orbital image, with a bound on the false-safe rate, P(certified safe | hazardous) ≤ α, that still holds at low sun (≤ 10°)? Can DEM-rendered calibration images restore that bound?

## Claim boundary
- TRL 2–3 research prototype.
- **Not** a landing-site certification tool. It does not replace official hazard assessment or flight rules.
- Not connected to any flight or command system.
- All current results are **synthetic** (see [RESULTS_SYNTHETIC.md](RESULTS_SYNTHETIC.md)).

## Layout
| Path | What |
|---|---|
| `src/lunar_terrain_risk/terrain.py` | Procedural DEMs: fractal background, craters, boulders |
| `render.py` | Observed-image stand-in (lunar-Lambert, albedo, shadows, noise) and the cheap Lambert renderer used for calibration |
| `hazards.py` | DEM-only labels: slope over an 8 m baseline > 10°, relief > 0.5 m |
| `features.py` | Per-patch image features and known sun geometry (no DEM access) |
| `conformal.py` | Patch-level, terrain-level risk control (CRC), terrain-level tolerance, and weighted conformal certificates; Mondrian by sun elevation |
| `benchmark.py`, `demo.py` | 4 models × 2 training regimes × 11 calibration methods × 10 repeated terrain splits |
| `tests/` | Hazard, rendering, conformal-guarantee and leakage tests |
| `PREREGISTRATION.md` | Approved P0 scope, falsification criteria, splits |
| `paper/outline.md`, `paper/closest_work.md`, `paper/claims.csv` | P1 STORM outline, P2 gap table, claim ledger |
| `data/DATASET_MANIFEST.md` | Real-data downloads, all awaiting approval |

## Quick start
```powershell
cd C:\Users\sara\NASA1\lunar_terrain_risk
$env:PYTHONPATH = "src"; python -m pytest -q
$env:PYTHONPATH = "src"; python -m lunar_terrain_risk.demo --config configs/v2_full.json
```
Results are written to `results/<run_id>/`: `metrics_by_repeat.csv`, `summary.csv`, `renderer_gap.csv`, and `run.json` with the config and environment. The full run takes about 5 minutes on 12 cores.
