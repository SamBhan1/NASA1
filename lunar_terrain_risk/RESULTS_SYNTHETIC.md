# Synthetic results: NOT scientific claims

> **SYNTHETIC.** Procedural terrains and a renderer we wrote ourselves. These results validate the method and the pipeline. They say nothing about real lunar data (rule S8). Real NAC data is the next gate.

## v2 (current): `results/synthetic_v2_20261202_114003`, config `configs/v2_full.json`

**Design**
- Pool of 120 procedural terrains (256 × 256 px at 2 m/px). Patch positive rate ≈ 0.41.
- **10 repeated random terrain splits:** 48 train / 36 calibration / 36 test terrains each time. Intervals are the 2.5–97.5 percentiles across repeats.
- Sun elevations 5, 10, 20, 35 and 50°. Source domain is ≥ 20°.
- **Models:**
  - shadow+gradient rule
  - logistic regression
  - gradient-boosted trees with 3 × 3 neighbourhood context (`gbt_ctx`)
  - MLP with context (`mlp_ctx`)
- **Training regimes:** `source_only` (high-sun observed images), and `augmented` (plus Lambert-rendered low-sun images of the train terrains).
- **Targets:** α = 0.05 (expected false-safe rate per terrain); ε = δ = 0.10 (tolerance guarantee).

### Key numbers: low sun (5° and 10° pooled), mean over 10 repeats

| Model / regime | Calibration | Terrain false-safe (target ≤ 0.05) | Terrains with FS > 0.10 | Safe yield (95% range lower end) |
|---|---|---|---|---|
| logistic, source_only | source images, patch-level | **0.985** | 100% | 0.999 (meaningless) |
| any | weighted conformal (Tibshirani 2019) | 0.000 | 0% | **0.000** (certifies nothing) |
| any | oracle real low-sun, patch-level | 0.054–0.057 | 17–20% | — |
| any | **oracle real low-sun, terrain CRC** | **0.025–0.028** | 2–7% | — |
| mlp_ctx, augmented | Lambert render, terrain CRC | 0.033 | 4.7% | 0.274 (0.152) |
| **mlp_ctx, augmented** | **lunar-Lambert render, terrain CRC** | **0.037** | 5.7% | **0.286 (0.190)** |
| gbt_ctx, augmented | lunar-Lambert render, terrain CRC | 0.030 | 3.5% | 0.239 (0.139) |
| shadow+gradient rule | lunar-Lambert render, terrain CRC | 0.039 | 10.6% | 0.084 (0.026) |

### High sun (≥ 20°): the renderer matters

| Calibration (terrain CRC) | Terrain false-safe, range over the 8 model × regime cells |
|---|---|
| Lambert render | **0.050–0.136** (fails in 6 of 8 cells) |
| Lunar-Lambert render | **0.006–0.037** (holds in 8 of 8) |
| Oracle real images | 0.026–0.028 |

## Findings

**F1. The guarantee must be computed per terrain.**
- Patch-level calibration with *real* low-sun images still overshoots: terrain false-safe 0.054–0.066, and 17–27% of terrains exceed 0.10.
- Terrain-level conformal risk control (CRC) holds in every cell with oracle calibration: 0.025–0.028.
- The unit tests reproduce this effect analytically (`test_patch_level_threshold_is_optimistic_under_clustering`).

**F2. Ignoring the shift is unsafe, or else useless.**
- Source-sun calibration gave logistic a **0.985** false-safe rate at low sun.
- The other models went the opposite way and certified almost nothing.
- AUROC at 5° fell to 0.41–0.70 (logistic is worse than chance).

**F3. Weighted conformal can't fix this shift.**
- Low-sun images have no overlap with high-sun images in feature space.
- The likelihood-ratio weights blow up, so the method certifies nothing at 5–10°.
- This is the expected failure when the two domains don't overlap. It motivates calibration from rendered images.

**F4. DEM-rendered calibration plus terrain CRC restores the bound at low sun.**
- This holds for every model and regime: 0.016–0.050 with Lambert, 0.018–0.041 with lunar-Lambert.
- **Both preregistered falsification criteria pass on synthetic data.**
  - Criterion 1: the false-safe rate is within α + 2 points.
  - Criterion 2: augmented MLP yield is 0.286, compared with 0.084 for the rule at a similar false-safe rate (3.4×).

**F5. The photometric model is the main failure mode.**
- The Lambert renderer is anti-conservative at high sun, reaching up to 0.136.
- The renderer-gap diagnostic explains this. For hazardous calibration patches, we compare the median score on rendered images with the median on real images.
  - Lambert: rendered hazards score **higher** than real ones (+0.10 to +0.26) at ≥ 20°. The threshold is set too high, so too much gets certified safe.
  - Lunar-Lambert: the gap is near zero or negative, which is conservative.
- **The sign of the gap predicts whether the method fails.**
- This can be checked on real data at the sun angles where real repeat imagery exists, before trusting the renderer at low sun.

**F6. Augmentation is what makes the certificate useful.**
- Without rendered low-sun training images, low-sun yield is 0.3–21%, and its lower interval reaches about 0.
- With them, yield is 24–29%, with a lower interval of 0.14–0.19.

**F7. The honest guarantee costs yield.**
- Terrain-level CRC certifies about 30% less ground as safe than patch-level calibration: 0.286 vs 0.430 for the augmented MLP with lunar-Lambert rendering.
- That is the price of a guarantee that holds at the level that matters, a new landing site.

**F8. The v1 puzzle ("works for logistic, fails for GBT") was small-sample noise.**
- It came from patch-level calibration on 4–12 calibration terrains.
- With 36 calibration terrains and terrain-level CRC, all models behave consistently.

## v3 addendum: U-Net under the identical protocol (`results/synthetic_v3`)

**Regression check:** all 4,400 feature-model rows reproduce v2 exactly (max |Δ| terrain false-safe = 0; AUROC within 1e-7). The U-Net was added without changing anything else.

**Budget:** preregistered at 300 steps, with checkpoints selected on held-out train terrains. The selected checkpoint was at step 268 on average (source_only) and 290 (augmented), out of 300. **The U-Net is probably under-trained at this budget.** Per the preregistration it is reported as it came out and was not retuned.

| Low sun (5–10°), mean of 10 repeats | Terrain false-safe (≤ 0.05) | Safe yield (lower end of 95% range) | AUROC at 5° / 10° |
|---|---|---|---|
| U-Net, augmented, lunar-Lambert CRC | 0.029 | 0.154 (0.068) | 0.753 / 0.829 |
| MLP + context, augmented, lunar-Lambert CRC | 0.037 | **0.286 (0.190)** | 0.803 / 0.885 |
| GBT + context, augmented, lunar-Lambert CRC | 0.030 | 0.239 (0.139) | 0.802 / 0.877 |
| Shadow+gradient rule, lunar-Lambert CRC | 0.039 | 0.084 (0.026) | 0.684 / 0.811 |

At high sun the U-Net's AUROC is 0.80–0.86. The feature models with context reach 0.87–0.90.

**Readings**
- **U1. The guarantee holds for the U-Net as well.** Lunar-Lambert calibration with terrain-level CRC gives 0.026–0.029 at low sun and 0.019 at high sun.
- **U2. The renderer failure mode carries over to the U-Net.** Lambert calibration is anti-conservative at high sun (0.093–0.112), while lunar-Lambert is not. The renderer-gap sign diagnostic predicts this again: Lambert gives +0.09 to +0.28 at ≥ 20°, lunar-Lambert gives −0.001 to −0.055. **F5 is therefore not specific to hand-crafted features.**
- **U3. At this budget the U-Net is not the best model.** It is about 45% below the MLP in certified-safe yield at low sun, and lower in AUROC at every sun angle. That is a measured result. Two causes are likely: under-training (the best checkpoint is near the last step), and too little training data (40 terrains × 3–5 images). A larger preregistered budget is a separate experiment that has not been run.
- **Runtime:** the feature-model stage took 63 min this time, against 5 min in v2, with identical outputs. The cause has not been diagnosed; it is likely CPU contention or memory pressure from loading the 240 MB image pool. It does not affect any result.

## Threats to validity (carry into the paper)
- The "observed" images come from our own renderer: lunar-Lambert with albedo texture and noise. The sim-to-real gap is designed by us, so F4 and F5 **must** be re-tested on real NAC images.
- All 10 repeats resplit one terrain pool. The intervals reflect split variability, not variability of the terrain generator.
- Hazard labels come from the DEM at 2 m/px and miss sub-metre rocks.
- The U-Net was trained with a small fixed CPU budget on only 40 training terrains, so its numbers are a lower bound on what a deep model can do.

## v1 (superseded)
Single seed, 16–48 terrains, patch-level calibration only. Its conclusions F1 and F8 above replace v1's model-dependence reading.
