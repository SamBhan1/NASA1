# P1: STORM perspective research and outline (project 4B)

Status: draft 2026-12-02. Sources were found with `hyperresearch scholar search` (OpenAlex/Crossref) and read at abstract level. Only Sensors 2023 was read in full text, from its open-access copy. DOIs were taken from Crossref/OpenAlex metadata. Before P8, every row in `claims.csv` must be re-verified against the full text (rule C1/C4).

Tier key (C2): T1 = NASA/mission docs, T2 = peer-reviewed, T3 = technical report, T4 = preprint, T5 = news.

## Perspectives and their driving questions

| # | Perspective | Driving questions | Anchor sources |
|---|---|---|---|
| 1 | Landing-site analyst (Artemis/CLPS) | What slope, rock and illumination limits define "safe"? How are south-polar sites characterised today? | Chang'e-3 hazard limits as summarised by Ghilardi & Furfaro (Sensors 2023, 10.3390/s23187844, T2); LROC NAC south-polar DTMs (PSJ 2025, 10.3847/psj/ae10a4, T2); ESA lunar-lander site characterisation (PSS 2012, 10.1016/j.pss.2012.08.002, T2) |
| 2 | Photogrammetrist | How accurate are NAC DTMs at metre scale? What can't they resolve (rocks < 1–2 m)? | NAC stereo DTM accuracy (Icarus 2016, 10.1016/j.icarus.2016.05.012, T2); NAC DEM production (ISPRS 2012, 10.5194/isprsarchives-xxxix-b4-483-2012, T2); SfS refinement of LOLA/NAC (PSJ 2024, 10.3847/psj/ad41b4, T2) |
| 3 | Illumination/photometry modeler | Which photometric function is realistic for the lunar regolith? How do low sun angles change appearance and shadows? | M3-based lunar photometric function (JGR 2011, 10.1029/2010je003733, T2); illumination effects on photometric stereo SfS (ISPRS J 2017, 10.1016/j.isprsjprs.2017.12.010, T2); LOLA south-pole illumination and its errors (PSS 2020, 10.1016/j.pss.2020.105119, T2) |
| 4 | ML / hazard-detection engineer | What do current learning-based hazard detectors use as inputs and labels? How are they evaluated? | Moghe & Zanetti (AIAA SciTech 2020, 10.2514/6.2020-0462, T2); Claudet et al. (IEEE Access 2022, 10.1109/access.2022.3167763, T2); Sensors 2023 ViT low-light (10.3390/s23187844, T2) |
| 5 | Conformal statistician | Which guarantee is right for "never call a hazard safe"? What happens under covariate shift and spatial dependence? | Tibshirani et al., conformal under covariate shift (NeurIPS 2019, arXiv:1904.06019, T2); Barber et al., beyond exchangeability (Ann. Stat. 2023, 10.1214/23-aos2276, T2); conformal risk control (ICLR 2024, arXiv:2208.02814, T2); Angelopoulos & Bates (FnTML 2023, 10.1561/2200000101, T2) |
| 6 | Skeptic | Is a passive image reliable at low sun at all? Do DTM-derived labels miss the hazards that matter (small rocks)? Does rendered calibration simply inherit renderer error? | Passive vs active HDA (CEAS 2015, 10.1007/s12567-015-0074-4, T2); Chang'e-3 vision-only HDA failed validation (reported in Sensors 2023, T2, secondary); rock-abundance from orbital vs descent images (JGR 2018, 10.1029/2017je005496, T2) |

## Outline (each node has at least one T1 or T2 source, which is the P1 gate)

1. **Introduction**
   - Why safe landing matters at the south pole: low sun, long shadows [PSS 2020 illumination; PSJ 2025 NAC DTMs].
   - Passive optical HDA is known to struggle in shadow; active lidar is heavy [CEAS 2015; Sensors 2023].
   - Gap: learned detectors report accuracy, not a guarantee that holds under a sun-angle shift [§P2 table].
2. **Background**
   - 2.1 Hazard definitions (slope over baseline, rock/relief). The 8–10° / ~20 cm–0.5 m limits come from mission practice [Sensors 2023 summary of Chang'e-3; Moghe & Zanetti 2020].
   - 2.2 NAC DTM accuracy and resolution limits [Icarus 2016; ISPRS 2012; PSJ 2024].
   - 2.3 Lunar photometry and illumination [JGR 2011; ISPRS J 2017].
   - 2.4 Conformal prediction: label-conditional sets, covariate shift, non-exchangeability [NeurIPS 2019; Ann. Stat. 2023; FnTML 2023].
3. **Method**
   - DEM-derived labels.
   - Image features / model.
   - Label-conditional conformal certificate.
   - Mondrian by sun-elevation bin.
   - DEM-rendered calibration at the target sun angle.
4. **Experiments**
   - Synthetic validation.
   - Real NAC DTM + ortho tiles, with repeat coverage at different sun angles.
   - Splits by site.
5. **Results**
   - False-safe rate vs α by sun elevation.
   - Safe yield.
   - Calibration (ECE).
   - Sim-to-real gap of the rendered calibration.
6. **Limitations**
   - DTM resolution hides sub-metre rocks [JGR 2018 rock abundance].
   - Spatial dependence weakens the exchangeability assumption [Ann. Stat. 2023].
   - Renderer fidelity.
   - Not a certification tool (S8).
7. **Conclusion and release**: STAR Methods KRT, data rebuild scripts.
