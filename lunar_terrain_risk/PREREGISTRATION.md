# Preregistration (lite): Lunar landing-hazard certification under illumination shift

Status: **P0 scope approved by the project owner on 2026-12-02.** Sections marked *TBD before P6* must be frozen and committed before any test-set experiment (rule S11).

## Question
Can a compact model predict lander-scale terrain hazard from a single orbital image, with a certified false-safe rate that still holds when the test sun elevation (≤10°) differs from training? Can physics-rendered calibration images (from a DEM at the planned sun geometry) restore that certificate?

## Definitions
- **Hazard (per pixel):** slope over an 8 m lander baseline > 10°, OR local relief within the baseline > 0.5 m. Computed from the DEM only, so labels do not change with illumination.
- **Patch:** 16 × 16 px tile. A patch is hazardous if more than 5% of its pixels are hazardous.
- **Certified safe:** the label-conditional conformal prediction set equals {safe}. The guarantee targeted is P(certified safe | hazardous) ≤ α, with α = 0.05.
- **Source domain:** sun elevation ≥ 20°. **Target domain:** sun elevation ≤ 10°.

## Falsification (from prompt 4B)
At sun elevation ≤ 10° on held-out sites, the method fails if either:
1. Rendered-calibration conformal does not bring the false-safe rate back to within α + 2 points, or
2. Safe-site yield falls below the "shadow-free and low-gradient" rule at the same false-safe rate.

## Stop conditions
- If even oracle calibration (real low-sun images) cannot reach a false-safe rate ≤ α + 2 points with nonzero safe yield, the image signal is insufficient. Stop and report a negative result.
- If fewer than 5 held-out sites have usable low-sun coverage in the real data, report on synthetic data plus a real-data case study only. Do not make a general claim.

## Splits (leakage rules)
- Split by **site/terrain**: train / calibration / test sites are disjoint.
- No terrain appears in both train and test under any illumination.
- Real tiles that are spatially adjacent to each other get a buffer of at least one patch.
- The test set is frozen before modeling.

## Unit of uncertainty
CIs and variability are computed over **sites**, not patches, because patches are spatially correlated.

## TBD before P6
Final model list, the exact sun-elevation bins for the Mondrian calibration, the number of sites, and the real-data product IDs.

## Method freeze v2 (2026-12-02, before any real-data download)
Synthetic v1 showed that patch-level calibration is optimistic when terrains differ. The real-data phase will therefore report:
- **Primary guarantee:** terrain-level conformal risk control, E[false-safe rate on a new site] ≤ α with α = 0.05, Mondrian by sun-elevation bin. This needs ≥ 19 calibration sites per bin. With fewer sites, use the secondary guarantee as primary and state this.
- **Secondary guarantee:** terrain-level tolerance, P(site false-safe rate ≤ ε) ≥ 1 − δ, with ε = 0.10 and δ = 0.10 (needs ≥ 9 calibration sites per bin).
- **Reported but not claimed as valid:** patch-level label-conditional conformal; weighted conformal (Tibshirani et al. 2019).
- **Calibration sources:** Lambert render, lunar-Lambert render (ASP / own renderer), oracle real low-sun images.
- **Models:** shadow+gradient rule, logistic regression, gradient-boosted trees with context features, MLP with context features. The choice of model **will not** be tuned on test sites.
- **Falsification criteria:** unchanged from P0, evaluated on the primary guarantee.

## Addendum: U-Net (2026-12-02, fixed before its first full run)
- Added as **one more model** under the identical protocol: same pool, splits, training regimes, calibration methods, guarantees and metrics. Nothing else changes because PyTorch is available.
- **Architecture:** 3-level U-Net (16/32/64 channels, BatchNorm). Inputs are the image plus sin(elevation), sin(azimuth) and cos(azimuth) maps; it has no DEM input. Per-pixel logits are average-pooled to the 16 px patch grid and trained with BCE on patch labels.
- **Fixed budget:** 300 Adam steps, batch 16, 128 px patch-aligned random crops, learning rate 2e-3 with cosine decay.
- **Checkpoint selection:** validation BCE every 25 steps on 8 terrains held out of the *train* split (observed images, source sun angles only).
- **Not tuned:** no test, calibration or low-sun observed data is used to choose any setting. The U-Net is reported as it comes out, including if it is worse than the feature models.
