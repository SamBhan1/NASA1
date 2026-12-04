---
title: Interim report — evaluation-controls-before-architecture
id: interim-report-evaluation-controls-before-architecture
tags:
- spacecraft-warning-improvement-1136e5
- locus-evaluation-controls-before-architecture
created: '2026-11-16T06:59:04.539599Z'
updated: '2026-11-16T07:11:58.528979Z'
status: evergreen
type: interim
deprecated: false
summary: 'Sequence models remain a late-stage challenger: freeze leakage-resistant
  evaluation and strong simple baselines first; current evidence does not establish
  transferable architecture gains.'
---

# Interim report: evaluation-controls-before-architecture

**Locus question:** Does a compact sequence model add transferable value after leakage-resistant evaluation and strong persistence, statistical, residual, and calibrated tree/logistic baselines are frozen?
**Flavor:** dialectical

## What the corpus already said

The width corpus presents a real disagreement rather than a settled architecture choice. Telemanom is a practical JPL-origin LSTM system using prior telemetry and encoded command information, and its repository reports 87.5% precision and 80.0% recall overall (85.5/85.5 for SMAP; 92.6/69.4 for MSL) on 105 labeled anomaly sequences [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]. The NASA software-catalog entry independently establishes that an LSTM telemetry anomaly detector was released as open source, but supplies no evaluation protocol or flight-performance evidence [[lstm-based-anomaly-detection-system-for-spacecraft-telemetrynpo-50838-1-nasa-sof]]. Against this feasibility case, the independent re-evaluation argues that deep-anomaly results are often overestimated, that simpler methods can outperform complex ones, and that evaluation should use high-quality pre-split data and less accuracy-inflating metrics [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]. OPS-SAT demonstrates that high segment-level precision/recall is achievable in a curated real-flight benchmark—its fully connected network is reported at 0.963 precision and 0.929 recall—but its 2,123 fragments are stratified-randomly split and selected as “interesting,” so that result does not establish chronological or cross-mission transfer [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]].

## What the new sources say

No new source was successfully fetched within the hard source budget. I attempted one canonical AAAI methodology URL for rigorous time-series anomaly evaluation, but the hyperresearch headless provider failed with a Windows access-denied error while launching its browser subprocess. I therefore add no unverified claim or new citation and treat the existing corpus as the evidence base for this locus.

## Evidence synthesis

### Position A: sequence models can add value

The strongest case for a compact sequence model is mechanistic and task-specific: telemetry is sequential, commands can condition normal behavior, and a recurrent predictor can turn multi-step temporal context into a residual score. Telemanom’s repository states that its vanilla LSTMs learn normal behavior from “encoded command information and prior telemetry values,” predict each time step, and threshold prediction errors into anomalous sequences [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]. This is more relevant to anomaly onset than a static classifier when the failure signature is a temporal deviation from a channel’s learned dynamics. The same repository’s pre-split SMAP/MSL data and reported 105 anomaly sequences make it a reproducible engineering artifact, not merely a synthetic demo.

The 2024 re-evaluation does not reject LSTMs outright. It says the LSTM showed “considerable promise” and reports that, among the tested methods, LSTM could perform strongly, especially where a single channel provides a clear predictive failure signal [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]. Thus a compact sequence model is a legitimate challenger after the benchmark is frozen, especially for channels with stable cadence, enough nominal history, and a physically interpretable lead-lag relationship.

### Position B: architecture-first gains are not yet transferable evidence

The opposing case is stronger for this project’s claim. Telemanom’s own aggregate result is not 90–95% on both precision and recall: the overall precision/recall pair is 87.5%/80.0%, and the spacecraft-specific trade-off is visible in SMAP versus MSL [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]. Its data are anonymized, time-anonymized, min/max-scaled using the test set, and include channel-specific command encodings; these properties make the artifact useful for replication but insufficient for a held-out mission or operational probability-calibration claim. The repository also evaluates labeled anomaly sequences in a pre-split benchmark, not a forecast-interval task with an untouched mission domain, event-separated purge, alert cooldown, and false alarms per mission-day.

The independent re-evaluation is the load-bearing warning. It reports that many deep anomaly studies leak information or use test data to set thresholds, that point-adjusted scoring can “artificially inflate” performance, and that classical methods—and even raw signals in some cases—can outperform more elaborate detectors [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]. Its conclusion is specifically conditional: LSTM looks excellent on a real-life dataset with few anomalies and a relatively simple subsystem with a clear predictive channel, but may not be robust in complex systems lacking one clear failure channel. OPS-SAT reinforces the evaluation problem: its reported 0.963/0.929 segment precision/recall comes from a 20%-anomaly, stratified-random fragment benchmark selected by operators as interesting, not from the low-base-rate, chronology-preserving alert stream that the warning project needs [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]].

The evidence therefore supports an incremental model comparison, not a sequence-model promotion. Freeze preprocessing, event definitions, forecast horizons, purging gap, alert cooldown, and threshold-selection rules using training/calibration data only. Then compare persistence, seasonal/statistical forecasts, residual rules, calibrated logistic/tree models, and a compact sequence challenger on exactly the same chronological event blocks. Report event recall at each lead interval, precision, false alarms per mission-day, calibration error/Brier score, interval coverage and width, and bootstrap confidence intervals. A sequence model should be considered a real improvement only if its lower confidence bound beats the strongest non-sequence baseline on an untouched spacecraft or mission while not worsening the predeclared alert-budget and calibration constraints.

## Committed position

The compact sequence model should not be the next architectural bet; it should be a preregistered challenger whose value must be demonstrated after the evaluation controls and simple baselines are frozen. The load-bearing reason is that the strongest positive evidence is task-scoped and often segment-random or curated, whereas the strongest negative evidence directly identifies leakage, point-adjust inflation, test-set thresholding, and simpler-method wins—exactly the failure modes that can manufacture a 90–95% result without transferable warning skill. Proceed with one compact sequence model only if it is added after the baseline ladder and beats the best baseline on a frozen held-out domain with paired event-level confidence intervals, honest probability calibration, and no increase in false alarms per mission-day; otherwise narrow the claim to benchmark reproducibility and stop architecture expansion.

- **Position:** Sequence models are justified only as late-stage challengers; no transferable architecture gain is established before a frozen, leakage-resistant baseline comparison.
- **Confidence:** high (>80% certain given available evidence)
- **Boundary conditions:** This applies to public spacecraft anomaly-warning evidence and the current project’s 90–95% multi-metric goal; an architecture may deserve priority for a subsystem with a stable single-channel failure precursor, abundant chronological events, and a genuinely untouched mission test.
- **What would change this position:** A preregistered held-out-spacecraft or held-out-mission evaluation showing a compact sequence model’s lower confidence bound exceeds the strongest persistence/statistical/logistic/tree/residual baseline on event recall and precision while preserving calibration, forecast coverage, and the predeclared false-alarm budget would reverse the recommendation.
- **Evidence weight:** One practical sequence-model artifact supports feasibility; one independent re-evaluation strongly supports controls and simpler baselines; one real-flight OPS-SAT benchmark supports reproducibility but not transfer; the NASA catalog entry confirms software availability but adds no performance evidence; no new source was successfully fetched because the single fetch attempt failed locally.

## Open questions

- What are the project’s actual anomaly base rates, event counts, lead-time labels, and alert-budget limits on a real mission stream?
- Can the implementation obtain prediction-time command/mode fields without post-event operator-action leakage, and can it test mode/missingness strata separately?
- Is there an untouched spacecraft or mission with enough labeled events to estimate paired differences and calibration confidence intervals rather than only point estimates?
- Does the project’s current preprocessing avoid test-set scaling leakage, especially the min/max convention documented in the Telemanom artifact?

## Sources

1. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]] — Herrmann et al., “Unmasking overestimation: a re-evaluation of deep anomaly detection in spacecraft telemetry” (CEAS Space Journal, 2024).
2. [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] — JPL Telemanom repository and dataset documentation.
3. [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]] — Ruszczak et al., “The OPS-SAT benchmark for detecting anomalies in satellite telemetry” (Scientific Data, 2025).
4. [[lstm-based-anomaly-detection-system-for-spacecraft-telemetrynpo-50838-1-nasa-sof]] — NASA Software Catalog entry for an LSTM-based spacecraft telemetry anomaly detector.
