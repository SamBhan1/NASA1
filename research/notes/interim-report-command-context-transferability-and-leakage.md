---
title: Interim report — command context transferability and leakage
id: interim-report-command-context-transferability-and-leakage
tags:
- spacecraft-warning-improvement-1136e5
- locus-command-context-transferability-and-leakage
created: '2026-11-16T06:59:43.275745Z'
updated: '2026-11-16T07:11:58.572497Z'
status: evergreen
type: interim
deprecated: false
summary: Pre-warning command, mode, and phase context is admissible but only becomes
  transferable after timing, permutation, purged-split, and held-out-mode or spacecraft
  tests; post-event context is leakage.
---

# Interim report: command-context-transferability-and-leakage

**Locus question:** When does command, mode, or mission-phase context reduce false alarms, and when does it proxy policy or post-event action and create leakage or non-transferable gains?
**Flavor:** dialectical

## What the corpus already said

The corpus establishes a real engineering benefit but a weak transfer claim. NASA's FDIR handbook says expected ranges depend on the “current state” and explicitly describes checking an indicator against “commanded state”; it also says detection changes with mission phase and system state [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]. Telemanom trains LSTMs on prior telemetry plus encoded commands, but its public data are anonymized in time and channel identity, and commands are only “sent or received” within a window [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]. OPS-SAT is real expert-annotated telemetry, but its 2,123 fragments are selected “interesting” segments from one CubeSat and are evaluated with a stratified random 1,494/529 split, not a chronological or mission-held-out warning protocol [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]]. The independent re-evaluation finds threshold leakage and inflated anomaly scores, and notes that command information is coarse in the common benchmarks [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]].

## What the new sources say

No additional source was successfully fetched in this pass. Two primary-source fetches were attempted (the current NASA FDIR page and the OPS-SAT DOI) but the CLI provider failed before retrieval because its crawl database could not be created under `C:\Users\sara\.crawl4ai` (WinError 5). I therefore do not count either attempt as evidence or as a new source, and retain the full-text vault notes above as the evidentiary base.

The NASA guidance is nevertheless load-bearing: it recommends comparing telemetry with expected ranges conditioned on the current system state, comparing an indicator with the expected state after a command, and changing detection according to mission phase/state. It also describes ground-modifiable enable/disable and persistence values and cautions against “hair triggered” fault indications [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]. This supports context as an operationally meaningful covariate, but not arbitrary future context: the document is describing a designed fault-management state machine whose inputs and timing are known.

The public ML evidence gives the opposing warning. Telemanom's commands are anonymized and the repository says its released times are anonymized; OPS-SAT labels are operator-reviewed segments selected for operational interest and include gaps, changing sampling rates, and nominal commanded events. The benchmark's own random split keeps feature distributions similar by construction, but cannot show that a command token or mode transition transfers to another spacecraft. The re-evaluation reports that many methods use thresholding that “suffer[s] from data leakage,” and that even a random-signal baseline can beat point-adjusted F1 variants; its conclusion recommends leak avoidance and proper splits [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]], [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]], [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]].

## Evidence synthesis

### Position A: commands and modes are legitimate state information

The pro-context case is stronger than “metadata helps.” A command establishes an expected transition, and a mode/phase establishes the regime in which a telemetry value is normal. NASA explicitly treats commanded state and current state as references for detection, and Telemanom operationalizes command-conditioned sequence prediction. In a warning system, this can reduce false alarms around planned resets, maneuvers, calibrations, or safe-mode transitions. The appropriate claim is conditional: context can improve precision or alert burden at fixed warning policy when its receipt/availability precedes the forecast origin and when its semantics are stable enough to define expected behavior.

### Position B: context can be a policy proxy or a post-event leak

The anti-context case is stronger for portability. A command issued after an operator sees a symptom, an acknowledgement, a response command, or a mode reconstructed from later telemetry is an outcome proxy. Even a genuinely pre-event command may encode mission-specific policy or a channel identifier rather than a physical precursor. OPS-SAT's anonymized single-mission benchmark and Telemanom's anonymized command semantics cannot distinguish causal state information from memorized mission policy. Random fragment splits allow a model to see the same command/event regime in train and test; they do not test held-out-mode or held-out-spacecraft performance. At fixed alert budget, a context gain that disappears after time shifting is not a gain—it is leakage.

The correct synthesis is a provenance-and-clock split, not unconditional inclusion or exclusion. Define a prediction origin (t) and a lead buffer Δ at least one telemetry cadence (and separately a realistic ground/downlink latency). Permit only command receipt/acceptance, current mode, and mission phase known by (t-Δ). Exclude acknowledgements, alarm acknowledgements, fault-response commands, labels, post-event state, and any feature reconstructed with future samples. Freeze this table before model fitting. Compare telemetry-only; telemetry plus mode/phase; telemetry plus pre-event commands; a one-cadence time-shifted command control; and shuffled/omitted context. Fit encoders, scaling, imputation, and missingness summaries on training data only.

The next experiment should use chronological, event-separated, purged splits and a frozen confirmation stream. Select thresholds only on a calibration split under a fixed false-alarms-per-mission-day budget; report event recall within each warning interval, precision, Brier/ECE, alert burden, and subgroup results by mode, missingness, and spacecraft. A context feature earns primary status only if its incremental benefit has a confidence interval excluding zero at the same alert budget and survives held-out mode or spacecraft testing. Otherwise retain it as an exploratory diagnostic, with telemetry-only as the defensible headline.

## Committed position

Retain command, mode, and mission-phase context only as timestamped pre-warning covariates, because NASA's state-conditioned FDIR rationale establishes real operational value while the anonymized, random-split benchmark evidence and the re-evaluation make transfer and leakage the dominant threat; a context-conditioned result is not scientifically credible until it survives a feature-clock audit, latency shift, omission/permutation controls, purged event splits, and a held-out-mode or held-out-spacecraft test. **Position:** pre-event context is admissible and potentially precision-improving; post-event or semantically opaque context must be excluded from the primary claim. **Confidence:** medium (50-80%). **Boundary conditions:** this applies only when receipt time, latency, mode semantics, and anomaly susceptibility are documented; otherwise use telemetry-only as primary. **What would change this position:** a preregistered held-out-spacecraft evaluation showing a statistically significant reduction in false alarms at fixed recall and alert budget after a one-cadence or operational-latency shift would justify elevating context; disappearance of the gain under that shift would confirm leakage/non-transferability. **Evidence weight:** NASA FDIR and Telemanom support the state-conditioning mechanism; OPS-SAT and the independent re-evaluation support the leakage/transfer caution; no new source was successfully fetched in this pass.

## Open questions

- Do any public multi-mission datasets expose synchronized command receipt, acknowledgement, mode-transition, and anomaly-onset timestamps with enough semantics for a genuine held-out transfer test?
- What lead buffer represents actual ground versus onboard availability, and does a fixed one-cadence buffer understate command latency?
- Can context reduce false alarms on an untouched mission-day stream at fixed recall, rather than on selected fragments?
- How should a commanded nominal transition be separated from an anomaly caused by an incorrect or mistimed command?

## Sources

1. [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]] — NASA Software Engineering Handbook, Fault Detection and Response.
2. [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] — Telemanom repository and released data documentation.
3. [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]] — ESA OPS-SAT benchmark paper.
4. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]] — Herrmann et al., independent re-evaluation.
