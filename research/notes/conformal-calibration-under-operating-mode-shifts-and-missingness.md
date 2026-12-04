---
title: Conformal calibration under operating-mode shifts and missingness
id: conformal-calibration-under-operating-mode-shifts-and-missingness
tags:
- nasa-telemetry-ml-6cb84e
- locus-conformal-calibration
created: '2026-11-16T04:21:09.699284Z'
updated: '2026-11-16T04:31:04.170739Z'
source: research/runs/nasa-telemetry-ml-6cb84e/query.md
status: evergreen
type: interim
tier: institutional
content_type: paper
deprecated: false
summary: Conditional calibration is plausible only with shift-aware, missingness-aware
  conformal evaluation; ordinary exchangeability claims do not transfer.
---

# Depth investigation: conformal calibration under spacecraft operating-mode shifts and missingness

## Scope and question

Locus: Can conformalized telemetry forecasting retain useful calibration under operating-mode shifts and missingness? “Useful calibration” means more than nominal marginal interval coverage: intervals should retain coverage or controlled risk on future, mode-stratified telemetry while remaining narrow enough to support an alert policy. A forecast interval is not itself an anomaly/fault probability; translating interval exceedance into early-warning probability requires an event definition, horizon, base rate, and alert-budget analysis.

## Evidence

1. **The standard guarantee has a sharp assumption boundary.** The CF-RNN paper gives finite-sample joint multi-horizon coverage for exchangeable forecast examples and uses Bonferroni correction across horizons. It explicitly notes that time steps within one series are non-exchangeable, and its experiments are on MIMIC, EEG, and COVID-19 sequences rather than spacecraft telemetry. Its reported target coverage is achieved at the cost of wider intervals, especially on difficult data; without Bonferroni correction, joint coverage drops substantially. This supports conformalization as a lightweight calibration layer, but not a flight-telemetry guarantee. [conformal-time-series-forecasting](https://papers.nips.cc/paper_files/paper/2021/file/312f1ba2a72318edaaa995a67835fad5-Paper.pdf)

2. **Nonexchangeable conformal methods provide a credible bridge, not a free guarantee.** Barber, Candès, Ramdas, and Tibshirani formalize that drift, temporal dependence, and recency-weighted fitting violate the usual exchangeability/symmetry conditions. Their weighted procedures bound coverage degradation through total-variation discrepancies between the calibration/test sequence and swapped sequences; the bound is useful only when weights and the resulting distributional discrepancy are controlled. Their experiments show ordinary conformal coverage falling well below a 90% target during an electricity-data drift episode, while a weighted method is approximately closer to target. This is directly analogous to operating-mode shift, but it is not evidence that an unmodeled spacecraft shift will be covered. [conformal-prediction-beyond-exchangeability](https://arxiv.org/abs/2202.13415)

3. **Dependent-series methods exist but assume a restricted dependence structure.** Xu and Xie’s EnbPI wraps bootstrap ensembles to produce sequential intervals without exchangeability, with approximate finite-sample marginal coverage for broad regression functions when errors are strongly mixing. It is therefore a better baseline than naïve split conformal for telemetry streams, but “strongly mixing” is not automatically true across command transitions, safe-mode entry, maintenance-like interventions, sensor outages, or abrupt faults. Approximate marginal coverage also does not establish conditional coverage by operating mode or event-conditioned early-warning performance. [conformal-prediction-interval-for-dynamic-time-series](https://proceedings.mlr.press/v139/xu21h.html)

4. **The relevant spacecraft data regime visibly contains irregularity and missingness.** A recent Sentinel-1 spacecraft anomaly re-evaluation reports irregular telemetry, usually multiple samples per minute, resampled to one-minute bins, with two missing stretches of 18 and 30 minutes interpolated before modeling. The study uses seven operationally identified reaction-wheel anomalies, with preceding seven-day training and seven-day test windows. This demonstrates that interpolation and resampling can silently become part of the calibration problem: a method calibrated on imputed nominal data may be miscalibrated precisely when telemetry is absent or the system changes regime. [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft](https://link.springer.com/article/10.1007/s12567-023-00529-5)

5. **Public benchmark practice is not yet a calibration validation.** Telemanom’s public SMAP/MSL data are anonymized, pre-scaled using test-set min/max, and supplied with pre-split data, 105 labeled anomaly sequences across 82 channels, and command encodings; its headline precision/recall is anomaly-detection performance, not calibrated forecasting uncertainty. The OPS-SAT benchmark contains 1,494 training and 529 test telemetry segments, explicitly includes real-world issues such as missing readouts and different sampling frequencies, and reports strong supervised/unsupervised discrimination metrics. However, its supplied train/test split and feature-distribution checks are not equivalent to a chronological, mode-held-out, mission-held-out calibration test. [github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult](https://github.com/khundman/telemanom), [the-ops-sat-benchmark-for-detecting-anomalies-in](https://doi.org/10.1038/s41598-025-27754-4)

6. **The newer ESA corpus improves scale and annotation, but not automatically the target claim.** ESA’s dataset is described as real telemetry from three missions with curated anomaly annotations and a 11.6 GB Zenodo release. That is useful for cross-mission stress testing, but the published description is an anomaly-detection benchmark. Curated anomaly intervals do not by themselves identify a precursor, a censoring rule, a mode transition, or a probability of failure within a forecast horizon. [github-esaanomaly-dataset-esas-anomaly-dataset-of-real-satellite-telemetry-from](https://github.com/esa/anomaly-dataset), [esa-anomaly-dataset-zenodo](https://zenodo.org/records/12528696)

7. **Evaluation leakage is a material confounder.** The spacecraft re-evaluation warns that ordinary random cross-validation is inappropriate for dependent, drifting engineering series and that point-adjusted anomaly metrics can inflate apparent performance. It also highlights concatenation/transition effects and threshold selection using labels. A calibration experiment that tunes conformal scores, imputation, mode labels, or alert thresholds on the same anomaly episodes can produce apparently calibrated intervals without prospective validity.

## Counterevidence and competing interpretation

- Conformal methods are attractive precisely because they are model-agnostic and can wrap a compact forecaster, so a mode-conditional or recency-weighted calibration layer may preserve useful coverage even when a point model is imperfect. The nonexchangeable and mixing-based papers show that the research problem is not mathematically empty.
- Spacecraft modes may be sufficiently persistent and separable that calibration can be performed within mode, with a guarded fallback to wider global intervals when mode support is sparse. If the mode is observable before prediction and missingness is treated as a feature rather than erased by interpolation, conditional calibration may be practical.
- Marginal coverage can still be operationally valuable for bounded residuals or safe-limit screening, even if conditional coverage is impossible in full generality. But such value must be demonstrated with interval width, false alarms per mission-day, warning time, and worst-mode coverage—not inferred from a single aggregate coverage number.
- Strong mixing is a plausible approximation for some nominal thermal/power streams, and EnbPI-like methods may work there. It is least plausible exactly at abrupt command transitions and anomaly onset, which are the high-value cases.

## Limitations of the evidence

- I found no source here demonstrating conformalized spacecraft telemetry forecasting with pre-registered mode-held-out calibration, explicit missingness mechanisms, and a mission-held-out test. Most direct evidence is generic time-series methodology or anomaly detection rather than fault/degradation forecasting.
- Available public benchmarks differ in cadence, labels, interpolation, scaling, and split design. Their anomaly annotations are not equivalent to degradation labels or failure-time outcomes. ESA’s large files and mission provenance improve feasibility but do not prove that all raw metadata, commands, or operating-mode definitions are available and license-compatible for the proposed study.
- The relevant conformal guarantees are marginal, approximate, or discrepancy-bound guarantees. They do not promise conditional coverage for every operating mode, every missingness pattern, or the rare event “failure within H.” Distribution-free conditional guarantees are generally unattainable without sacrificing informativeness; any operational claim must therefore specify the conditioning groups and accept abstention/widening when support is insufficient.
- A missing telemetry block may be a sensor fault, a communications outage, a commanded mode transition, or a data-processing artifact. Treating all missingness as random, or interpolating before calibration, can create optimistic residual scores. Conversely, treating all missingness as an anomaly can inflate alerts.

## Recommended falsifiable protocol

Use a fixed compact forecaster and compare: persistence/statistical baseline; Telemanom-style residual thresholding; quantile forecasting; ordinary split conformal; EnbPI or another dependence-aware method; and a recency/mode-weighted conformal variant. Define the target as a multivariate or channel-wise forecast interval at a fixed horizon and separately define anomaly/degradation events; never call interval noncoverage a fault probability.

Fit preprocessing, imputation, normalization, mode mapping, model, and calibration only on the training/calibration period. Evaluate chronologically with event-level separation and four settings where data permit: within-channel, held-out channel, held-out spacecraft, and external-mission transfer. Stratify coverage and interval width by operating mode, missingness burden, forecast horizon, and anomaly proximity. Report marginal and group coverage, coverage error with confidence intervals, interval width, precision-recall for a separately defined alert rule, false alarms per mission-day, missed-event rate, time-to-warning, and worst-group performance. Add missingness ablations, mode-label removal, label-shuffle, time-shift, leakage-canary, and frozen confirmation tests.

The project should be considered a useful calibration result only if the conformal method preserves pre-specified coverage within a practically tolerable error on unseen modes or missions, has finite and competitive width, and does not exceed the alert budget. Failure to meet the target should be reported as a scientifically useful result and should trigger a narrower claim (e.g., nominal-mode interval calibration only), not a new architecture.

## Committed position

**Verdict: NARROW / conditional yes.** Conformalized telemetry forecasting can retain useful calibration under operating-mode shifts and missingness only with an explicitly shift-aware design (mode-conditional or recency/weighted calibration, missingness-aware inputs, abstention/widening, and prospective chronological evaluation). Ordinary split conformal or CF-RNN-style exchangeability claims should be treated as invalid for the target spacecraft setting; dependence-aware methods such as EnbPI provide a principled baseline but only approximate guarantees under assumptions that may fail at mode transitions and anomaly onset. Confidence: **moderately high (0.78)** for the methodological verdict, **low-to-moderate (0.45)** that public datasets will support a strong cross-mission operational claim. I would change my mind toward GO if a frozen, mission-held-out study showed near-target groupwise coverage and useful interval width across modes and missingness regimes; toward NO-GO if coverage collapses on the first unseen mode/mission, intervals become operationally vacuous, or public labels cannot separate nominal regime changes from true degradation events.
