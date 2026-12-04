# Underexplored NASA ML Research Opportunity: A Narrow Spacecraft Telemetry Warning Benchmark

## Executive Recommendation

**NARROW — proceed only after changing the project from degradation/failure prediction to calibrated warning of a pre-specified anomaly onset.** The public evidence supports a technically serious, reproducible study of whether telemetry forecasting can warn before an annotated anomaly interval under chronological, event-separated, mode-shift, missingness-shift, and mission-held-out evaluation. It does not support claiming that a model predicts physical subsystem degradation, failure probability, or remaining useful life. Public benchmarks generally contain anomaly intervals or curated fragments, not validated degradation trajectories, failure endpoints, intervention histories, censoring rules, or time-to-failure labels [[interim-prognostic-labels-and-public-spacecraft-telemetry]].

The central question should be: *Given only information available by time t, can a compact forecaster produce a calibrated warning that a defined anomaly event will begin within horizon h, while keeping false alarms within a pre-specified operational budget under unseen modes, spacecraft, and missions?* Command and mode context should be tested as a falsifiable ablation, not assumed to transfer. Conformal methods should quantify forecast uncertainty and support abstention or widened intervals; they must not be described as converting residuals into failure probabilities [[conformal-calibration-under-operating-mode-shifts-and-missingness]].

This is valuable because NASA’s diagnostics and prognostics work identifies uncertainty representation, resource-constrained methods, autonomous self-monitoring, human-machine interaction, and verification and validation as active needs [[diagnostics-prognostics-group-nasa]]. NASA fault-management guidance also makes state, command, persistence, enable/disable logic, and mission phase part of credible detection, so a detector that ignores operating context is not an adequate operational baseline [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]. The contribution should therefore be an evaluation protocol, split manifests, calibration analysis, and negative-result map before it is a new architecture.

## NASA Need and Operational Value

Spacecraft monitoring is a genuine mission need, but need and public-data feasibility are separate claims. Engineering systems commonly use out-of-limits surveillance and expected-state checks. These are transparent and cheap, but their thresholds may be inadequate when normal behavior changes with commands, mission phase, subsystem mode, sensor availability, or interacting channels [[open-archive-toulouse-archive-ouverte-oatao]] [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]. NASA’s diagnostics/prognostics program frames the broader problem as detection, diagnosis, prognosis, uncertainty, autonomy, constrained computation, and V&V rather than generic pattern recognition [[diagnostics-prognostics-group-nasa]].

The operational unit of value is an investigated event, not a correctly classified telemetry point. The Telemanom work is instructive: a large pilot exposed false positives as a major barrier because every alert can consume scarce engineering attention [[detecting-spacecraft-anomalies-using-lstms-and]]. A credible study must therefore report false alarms per mission-day or monitored channel-day, lead time, missed events, precision-recall, calibration, and worst-mode behavior. Aggregate accuracy is not a sufficient operational criterion.

Anomaly-onset warning is the defensible middle ground. It can ask whether a defined event begins within a fixed future horizon without pretending that the event is a component failure. The study must separate nominal regime change, abrupt anomaly, gradual precursor, and sensor or communications fault. A rising forecast residual may be an early physical signal, a command transition, an unmodeled nominal state, or a data artifact. The label and claim should say which interpretation is actually supported.

## Candidate Problem Comparison

Scores are judgment scores from 1 to 5: 5 is strongest. They summarize mission value, neglectedness, public-data access, feasibility, technical depth, and publication potential; they are not NASA endorsements.

| Candidate | Value | Neglectedness | Data | Feasibility | Depth | Publication | Decision |
|---|---:|---:|---:|---:|---:|---:|---|
| Telemetry anomaly-onset warning under shift | 5 | 4 | 4 | 4 | 5 | 5 | Best balanced opportunity after narrowing |
| Degradation/failure or RUL prediction | 5 | 4 | 1–2 | 2 | 5 | 4 | Important, but labels do not support it |
| Onboard science-data triage | 4 | 4 | 2–3 | 3 | 4 | 4 | Strong but lacks public decision-utility labels |
| Radiation-resilient/onboard ML | 5 | 4 | 2–3 | 2–3 | 5 | 4 | Needs hardware/radiation evidence |
| Lunar/planetary terrain risk | 5 | 4 | 4 | 3 | 5 | 5 | Strong alternative with different ground-truth risks |
| Space-weather operations impact | 4 | 3 | 4 | 4 | 4 | 4 | Feasible but less directly health-labeled |
| Human-spaceflight health modeling | 5 | 4 | 1–2 | 2 | 5 | 4 | Privacy and cohort access dominate |
| Planetary-protection detection | 5 | 4 | 2 | 2–3 | 5 | 4 | Specialized data limit reproduction |
| Telemetry metadata/data quality | 4 | 5 | 4 | 4 | 4 | 4 | Strong complement or fallback |

The narrowed telemetry problem wins because it combines real operational value, accessible corpora, and a clear methodological fault line. The original prognostic version loses on data: anomaly intervals do not encode health state, failure time, intervention, or censoring. A more complex survival model cannot recover information the archive never recorded [[interim-prognostic-labels-and-public-spacecraft-telemetry]]. Metadata and data-quality interpretation is a close alternative because PDS labels can preserve time order, formats, status flags, calibration, and distinctions between raw bits, physical units, and derived products [[pds-data-set-information]] [[pds-standards-reference-120-2014-03-27]].

## Current Practice and State of the Art

The field has three layers: engineering thresholds and expected-state logic; data-driven anomaly detection using statistical, recurrent, reconstruction, and hybrid methods; and newer work on uncertainty, transfer, and robustness. The research gap is not the absence of another architecture. It is the failure to connect these layers in a leakage-resistant operational evaluation.

Telemanom is a necessary reconstruction baseline. It forecasts telemetry with LSTMs and uses dynamic residual thresholds. Its public release makes SMAP/MSL experiments reproducible and includes command encodings, but anonymization and preprocessing constrain semantic and transfer claims [[github-khundman-telemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]. Its paper shows the practical tradeoff between precision and recall and reports a false-positive burden in operations [[detecting-spacecraft-anomalies-using-lstms-and]]. It is evidence that forecasting residuals can support anomaly detection, not evidence of failure prediction.

OPS-SAT-AD improves realism by including missing readouts, gaps, changing sampling frequency, amplitude variation, and expert annotation. Yet it contains short fragments rather than a continuous mission timeline, and its published 1,494/529 split is stratified random [[the-ops-sat-benchmark-for-detecting-anomalies-in]]. It therefore supports reproducible anomaly classification and missingness stress tests, but not chronological alert burden, mission-held-out calibration, or time-to-failure.

ESA-AD/ESA-ADB is a stronger stress-test resource: real telemetry from three missions, many points, annotated events, irregular timestamps, mission-phase changes, telecommands, and cross-channel structure [[research-article]]. It is also anonymized: channel names, timelines, measurement types, and mission semantics are removed. Its published results do not establish leave-one-mission-out early-warning calibration, and some difficult settings contain very few anomalies. The benchmark is valuable precisely as a test of what survives when identity and domain are withheld, not as proof of operational transfer.

Independent re-evaluation is central evidence. It finds that spacecraft deep-anomaly results can be overestimated, that point-adjusted or accuracy-heavy metrics are misleading, and that simpler methods can beat deeper ones [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]. The proposed study should treat such negative findings as a target outcome. A new Transformer, SHAP plot, or synthetic anomaly generator is not novelty by itself.

## Dataset and Feasibility Assessment

SMAP/MSL and Telemanom are reproducible reconstruction data, but their release contains anonymized timestamps and channels, pre-scaling choices, and anomaly sequences rather than physical failure labels. They are suitable for within-channel chronological tests and code verification. They are weak evidence for cross-spacecraft semantics or failure prognosis.

OPS-SAT-AD is MIT-licensed and operationally messy. It is useful for missingness, irregular cadence, and annotation robustness. Its fragments and stratified random split require reconstruction of chronology, if possible, before any warning claim. If chronology cannot be recovered, it must be used only for classification or controlled robustness, not as the confirmation test.

ESA-AD/ESA-ADB offers the most credible multi-mission stress test. The study should verify the exact release, license, channel and command availability, timestamp integrity, event definitions, and whether mission identity can be held out without using hidden identifiers. Its anonymization is a scientific limitation: command context may carry signal, but it may also encode mission-specific shortcuts or be unavailable before the alert.

NASA PDS engineering archives may provide richer semantics and provenance. PDS labels describe bit-level content and format, and standards distinguish primitive streams, physical-unit values, and derived products [[pds-data-set-information]] [[pds-standards-reference-120-2014-03-27]]. They are promising for a future curated benchmark, but archive availability alone does not guarantee linked anomaly, intervention, or failure labels. The queue of targeted searches found no public corpus with auditable precursor, loss-of-function, intervention, recovery, and censoring timelines. That absence is a limitation of the recommendation, not proof that mission teams lack such records.

The data ladder should be explicit: SMAP/MSL for reconstruction; OPS-SAT-AD for real missingness and irregularity; ESA for multi-mission stress testing; PDS for semantic and provenance enrichment if a compatible series is found. None is, by itself, a flight-readiness dataset.

## Novelty and Contradiction Analysis

The strongest novelty is evaluation governance. Existing work often asks whether an anomaly score detects a labeled interval. The proposed study asks whether a warning target survives time, event, mode, missingness, spacecraft, and mission separation, and whether uncertainty remains useful under those shifts. That is a different scientific question and produces a reusable benchmark artifact even when the model fails to transfer.

Four tensions must remain visible. First, benchmark reproducibility is not operational validity. Public data are useful, but random fragments and post hoc labels cannot establish prospective warning. Second, command context may reduce false alarms during expected transitions, but only if it is available at prediction time and remains beneficial after shuffled-command, time-shift, metadata-removal, and held-out-domain tests. Third, conformal coverage is not failure-risk calibration. Forecast intervals and event-warning scores require separate calibration analyses. Fourth, anomaly labels do not become prognostic labels merely because a residual rises before them.

The original hypothesis should therefore be split into falsifiable sub-hypotheses: (H1) a compact forecaster beats persistence and statistical baselines on event-level warning under chronology; (H2) command/mode context improves alert burden at matched recall without domain shortcuts; (H3) shift-aware conformalization preserves useful groupwise coverage under missingness and unseen modes; and (H4) any gains persist on an untouched spacecraft or mission. Failure of H2–H4 does not invalidate anomaly-onset research; it narrows the result.

## Recommended Research Specification

Define the target before model selection. Let an event be a documented anomaly interval with onset (t_e), after excluding or separately labeling nominal mode changes, data outages, and sensor-like faults. At time (t), using only information timestamped at or before (t), predict whether onset occurs in ([t+h_1,t+h_2]). Pre-specify one or more horizons, for example short, medium, and long warning windows, and do not tune them on the confirmation set. If a dataset lacks reliable onset chronology, the target becomes interval detection rather than early warning.

Define observation cadence, channel/subsystem scope, event and non-event windows, censoring rules, maintenance/intervention exclusions, alert persistence, cooldown, and an alert budget before fitting. Separate nominal regime-change alerts from anomaly alerts. Do not call an event a degradation or failure without a validated health-state or endpoint label.

Compare persistence and last-value rules; seasonal/statistical forecasts; logistic or tree models; a Telemanom-style residual detector; quantile forecasting; ordinary split conformal; a dependence-aware method such as EnbPI; and one compact sequence model. Command/mode conditioning is optional and must be compared with the same model without those features. A deployable candidate should report parameter count, latency, memory, update frequency, and a CPU-only or otherwise explicit onboard proxy. Do not claim flight deployment from a desktop benchmark.

The expected artifact is a benchmark repository with download scripts, immutable split manifests, checksums, channel maps, label cards, baseline implementations, calibration reports, and a negative-result map. A modest model that exposes leakage or transfer failure is a successful scientific result if the evidence is reproducible.

## Evaluation and Anti-Leakage Protocol

Use four progressively harder settings where the data permit: within-channel chronological testing; held-out-channel testing; held-out-spacecraft testing; and external-mission transfer. Prefer leave-one-event-out or event-group separation when the same event produces many windows. The final confirmation set must be frozen before model selection and never used to tune horizons, thresholds, preprocessing, calibration, or feature lists.

All preprocessing must be fitted inside the training/calibration period: scaling, imputation, feature selection, channel mapping, mode labels, missingness transforms, and conformal scores. A feature is legal only if available at prediction time. Commands must be time-shift tested; post-event commands, maintenance records, labels, and future-derived summaries are leakage. Windows from the same anomaly, intervention, or contiguous episode cannot cross train and test. Test-set min/max scaling, global interpolation, and label-derived threshold selection are prohibited.

Run explicit canaries: label shuffle; time shift; future-feature injection; random-fragment versus chronological split comparison; metadata removal; mission-identity removal; command shuffle; command time shift; and a preprocessing leakage audit. Include negative controls where a label or event is deliberately moved outside its true time. If performance remains high under a canary, the pipeline is not trustworthy.

Report event counts, base rates, precision-recall and AUCPR, missed-event rate, false alarms per mission-day and channel-day, warning lead time, alert duration, persistence sensitivity, confidence intervals, and worst-domain performance. Report calibration curves, Brier or log loss for a separately defined warning score, expected calibration error with uncertainty, and coverage and width for forecast intervals. Calibration must be stratified by operating mode, missingness burden, horizon, mission phase, and anomaly proximity. Use bootstrap or event-level resampling, not point-level iid assumptions.

Conformalization is conditional. Use a training/calibration split that respects chronology and event groups. Compare global, mode-conditional, recency-weighted, and dependence-aware variants with abstention or interval widening when support is sparse. Evaluate marginal and groupwise coverage, coverage error, interval width, sharpness, and coverage after the first unseen mode or mission. A nominal aggregate coverage number cannot hide severe undercoverage in the regime where the warning matters. Interval noncoverage is not an event probability; event-risk calibration must be evaluated separately.

## Risks, Threats to Validity, and Stop Conditions

The main threats are label ambiguity, temporal and event leakage, operating-mode confounding, missing-not-at-random telemetry, intervention censoring, nonstationarity, anonymization, small event counts, and simulator-to-flight mismatch. Public anomaly intervals may mix physical faults, benign transitions, data-quality failures, and annotation decisions. The study should preserve those categories where possible and state what is unknown.

Stop or narrow the project if no dataset supports a defensible onset time; if event counts are too small for intervals and domain holdouts; if chronological performance collapses to a trivial baseline with unacceptable alert burden; if calibration requires future or test-domain information; if command gains vanish under availability and shuffle tests; or if intervals become operationally vacuous. A no-go on the broad claim is not a failed study. It should trigger a metadata/data-quality benchmark or a nominal-mode-only calibration result.

Do not release sensitive mission details, infer physical vulnerabilities from anonymized channels, or imply NASA endorsement. Any synthetic anomalies must be labeled as synthetic and used only for controlled robustness, never as real-fault validation. The work is research-only and not safety- or flight-validated.

## Execution and Reproducibility Plan

In the first 30 days, freeze the claim, event definitions, horizons, alert budget, datasets, licenses, and split rules. Reproduce Telemanom and simple baselines. Build a data audit that records cadence, missingness, label intervals, mode proxies, channel identity, and possible intervention boundaries. Decide which corpora can support chronological evaluation before building complex models.

By 90 days, publish an internal benchmark report with four split settings, leakage canaries, baseline metrics, event-level uncertainty, and a pre-registered confirmation manifest. Implement quantile and conformal layers, including a dependence-aware baseline and abstention. Treat command conditioning as an ablation. If the data do not support a meaningful held-out domain, state that plainly and narrow the result.

By 12 months, deepen missingness and drift analysis, test observed-gap-derived missingness patterns, and seek independent review from spacecraft-health or operations experts. Package code, download scripts, environment lockfile, dataset cards, model cards, split manifests, checksums, experiment registry, calibration report, result tables, and limitation statement. Release the strongest result and the failure cases. Preserve a frozen confirmation set and a machine-readable provenance trail.

## Evidence That Would Change the Recommendation

Broaden the recommendation only if an independently curated public corpus supplies stable spacecraft and subsystem identity, physical units, synchronized telemetry and commands, documented interventions, a real degradation or failure endpoint, censoring rules, precursor timing, and enough independent events for mission-held-out testing. A mission-team validation that existing anomaly intervals are known precursors to component degradation would also change the label judgment.

Upgrade command conditioning only if commands are available before the alert, benefits persist after controlling for telemetry history and missingness, shuffled and time-shifted commands remove the gain, and the gain survives held-out modes or missions while reducing false alarms at matched recall. Reject it as a core assumption if it works only in random fragments or through mission identity.

Upgrade conformalization only if groupwise coverage remains near target across modes, missingness regimes, mission phases, and at least one unseen domain, with intervals narrow enough to support the alert policy. Narrow to nominal-mode calibration if coverage fails only under unseen regimes. Reject the uncertainty claim if calibration uses future data or produces intervals too wide to act on.

Change the entire telemetry recommendation to NO-GO if every public dataset fails to support a bounded anomaly-onset target, if all held-out-domain results are indistinguishable from trivial baselines with unacceptable alert burden, or if event scarcity makes uncertainty reporting meaningless. The next-ranked candidate would then be mission telemetry metadata and data-quality interpretation.

## Final Verdict

**NARROW — proceed only with calibrated, anomaly-onset warning under chronological, event-separated, mode/missingness-shift, and mission-held-out evaluation.** Command conditioning is a falsifiable ablation. Conformalization is a conditional uncertainty layer. The study must not claim degradation prediction, physical-failure probability, remaining useful life, NASA endorsement, operational readiness, or safety validity without new labels and mission-level validation.
