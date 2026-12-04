# P2: Closest-work and gap table (project 4B)

Searched 2026-12-02 with `hyperresearch scholar search` (OpenAlex + Crossref). The searches included adversarial queries: "passive optical hazard detection ... limitations" and "machine learning hazard map lunar DTM optical image". Abstracts were read via OpenAlex; Sensors 2023 was read in full (CC BY open-access copy).

| Work | Input → output | Uncertainty / guarantee | Illumination shift studied? | Relation to us |
|---|---|---|---|---|
| Moghe & Zanetti 2020, AIAA SciTech, 10.2514/6.2020-0462 | LRO **DEM** → safe/hazard segmentation (CNN); labels from slope and roughness | None reported | No (DEM input is unaffected by sun angle) | Same labelling idea (DEM-derived slope/roughness). We use **images** as input. |
| Claudet, Tomita & Ho 2022, IEEE Access, 10.1109/access.2022.3167763 | HiRISE-derived safety maps → benchmark of segmentation networks on Raspberry Pi 4B | None (accuracy and compute only) | No | Reference for the compute-budget reporting. Mars, not Moon. |
| Tomita, Skinner & Ho 2022, J. Spacecraft & Rockets, 10.2514/1.a35104 | Noisy **DEM** → safety map + Bayesian uncertainty map; uncertain pixels filtered out | Bayesian (MC-style); threshold chosen empirically; **no finite-sample guarantee** | No (varies sensor noise, not sun) | Closest on "certain-safe only" logic. We replace the heuristic threshold with a distribution-free bound on false-safe. |
| Ghilardi & Furfaro, Sensors 2023, 10.3390/s23187844 | Simulated low-light RGB **images** → hazard segmentation (ViT beats U-Net) | None | **Yes**, low-sun south-pole conditions (simulated) | Closest on input and shift. Reports accuracy only, with no calibration or guarantee. Its public dataset is a possible extra source (verify license). |
| Sheppard, Reale & Skinner 2026, IEEE Aerospace, 10.1109/aero66936.2026.11519921 | LRO DEM + DEM confidence maps → stochastic elevation map (two-stage GP) | Bayesian GP uncertainty on **elevation** | Motivated by shadowed south pole; works on DEMs | Complementary: uncertain elevation as a prior. We certify hazard from images. |
| SfS refinement of LOLA/NAC DEMs, PSJ 2024, 10.3847/psj/ad41b4 | Images + DEM → refined DEM | Validation errors, no ML guarantee | Uses multiple illuminations | Source of better labels; candidate renderer/validation tool. |
| Conformal under covariate shift, Tibshirani et al. 2019, arXiv:1904.06019 | General method (weighted conformal) | Coverage under known likelihood ratio | Generic | Alternative to rendered calibration. Use as a baseline/ablation. |
| Conformal semantic segmentation, CVPRW 2024, 10.1109/cvprw63382.2024.00361; arXiv:2511.15406 | Generic segmentation → conformal sets / FP control | Marginal or risk-control guarantees | No | Method family. We specialise it to **label-conditional false-safe** control under sun-angle shift. |

## What is new and what is not (rule C6)

**Not new:**
- Learned hazard segmentation for lunar and planetary landing.
- Deriving labels from DEM slope and roughness.
- Hazard detection on low-light simulated images.
- Bayesian uncertainty maps for hazard detection.
- Conformal prediction for segmentation in general.

**New (claimed; to be re-verified at P8):**
1. A **distribution-free bound on the false-safe rate**, P(certified safe | hazardous) ≤ α, for **image-based** lunar hazard maps.
2. An **audit of whether that bound survives a sun-elevation shift**, with uncertainty computed over sites rather than patches.
3. **DEM-rendered calibration** at the planned sun geometry as a practical fix, plus a measurement of its sim-to-real gap against real repeat-coverage NAC images.

**Gap status after the adversarial search:** the gap still exists, but it is narrower than stated in the prompt document. Novelty rests on the guarantee, the shift audit and the rendered calibration, not on detecting hazards in low light.
