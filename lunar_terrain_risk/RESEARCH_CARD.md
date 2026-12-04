# Research card: lunar_terrain_risk

| Field | Value |
|---|---|
| Purpose | Research benchmark: can image-based lunar hazard maps carry a *verified* false-safe bound that survives a sun-angle shift? |
| Maturity | TRL 2–3 research prototype. Not flight-qualified. |
| **Not for** | Landing-site certification, mission planning decisions, or any flight or command system. It does not replace official hazard assessment or flight rules. |
| Inputs | One orthoimage plus known sun azimuth/elevation (metadata). The model never sees the DEM. |
| Labels | From the DEM only: slope over an 8 m baseline > 10°, or relief > 0.5 m. These **cannot see sub-metre rocks**, which are below DTM resolution. |
| Guarantees offered | Patch-level label-conditional conformal (optimistic under spatial correlation); terrain-level conformal risk control, E[terrain false-safe] ≤ α; terrain-level tolerance, P(terrain false-safe ≤ ε) ≥ 1 − δ. All of them assume calibration and test **terrains are exchangeable**, and a sun-angle shift breaks that assumption unless calibration is matched to the test sun angle. |
| Current evidence | **Synthetic only** (procedural terrain, toy renderers). See `RESULTS_SYNTHETIC.md`. |
| Data policy | Public PDS data only (rule S1). Every download needs approval and is recorded in `data/DATASET_MANIFEST.md`. |
| Known failure modes | Renderer mismatch (rendered calibration can be anti-conservative); too few calibration terrains (terrain-level control at α = 0.05 needs ≥ 19); models that extrapolate poorly to unseen sun angles. |
| Reproducibility | `configs/*.json` → `results/<run_id>/` with the config, environment and per-repeat metrics; `pytest` covers the guarantees and leakage. |
| AI-use disclosure (S10) | Code, literature search and drafts were produced with LLM assistance (Claude). Every citation and number needs human verification before publication. |
