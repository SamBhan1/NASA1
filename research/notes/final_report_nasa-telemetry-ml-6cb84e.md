# Calibrated Spacecraft Telemetry Warning Under Domain Shift

## Executive Recommendation

**NARROW — proceed only after changing the project from degradation/failure prediction to calibrated warning of a pre-specified anomaly onset.** The public evidence supports a technically serious, reproducible study of whether telemetry forecasting can warn before an annotated anomaly interval under chronological, event-separated, mode-shift, missingness-shift, and mission-held-out evaluation. It does not support claiming that a model predicts physical subsystem degradation, failure probability, or remaining useful life. Public benchmarks generally contain anomaly intervals or curated fragments, not validated degradation trajectories, failure endpoints, intervention histories, censoring rules, or time-to-failure labels.

The central question should be: *Given only information available by time t, can a compact forecaster produce a calibrated warning that a defined anomaly event will begin within horizon h, while keeping false alarms within a pre-specified operational budget under unseen modes, spacecraft, and missions?* Command and mode context should be tested as a falsifiable ablation, not assumed to transfer. Conformal methods should quantify forecast uncertainty and support abstention or widened intervals; they must not be described as converting residuals into failure probabilities [[conformal-calibration-under-operating-mode-shifts-and-missingness]].

This is valuable because NASA’s Diagnostics and Prognostics group identifies fault detection, diagnostics, prognostics, and prognostic decision making as NASA-relevant research areas [[diagnostics-prognostics-group-nasa]]. NASA fault-management guidance also makes state, command, persistence, enable/disable logic, and mission phase part of credible detection, so a detector that ignores operating context is not an adequate operational baseline [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]. The contribution should therefore be an evaluation protocol, split manifests, calibration analysis, and negative-result map before it is a new architecture.

## NASA Need and Operational Value

Spacecraft monitoring is a genuine mission need, but need and public-data feasibility are separate claims. Engineering systems commonly use out-of-limits surveillance and expected-state checks. These are transparent and cheap, but their thresholds may be inadequate when normal behavior changes with commands, mission phase, subsystem mode, sensor availability, or interacting channels [[open-archive-toulouse-archive-ouverte-oatao]] [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]. NASA’s diagnostics/prognostics program frames the broader problem as detection, diagnosis, prognosis, uncertainty, autonomy, constrained computation, and V&V rather than generic pattern recognition [[diagnostics-prognostics-group-nasa]].

The operational unit of value is an investigated event, not a correctly classified telemetry point. The Telemanom work is instructive: a large pilot exposed false positives as a major barrier because every alert can consume scarce engineering attention [[detecting-spacecraft-anomalies-using-lstms-and]]. A credible study must therefore report false alarms per mission-day or monitored channel-day, lead time, missed events, precision-recall, calibration, and worst-mode behavior. Aggregate accuracy is not a sufficient operational criterion.

Anomaly-onset warning is the defensible middle ground. It can ask whether a defined event begins within a fixed future horizon without pretending that the event is a component failure. The study must separate nominal regime change, abrupt anomaly, gradual precursor, and sensor or communications fault. A rising forecast residual may be an early physical signal, a command transition, an unmodeled nominal state, or a data artifact. The label and claim should say which interpretation is actually supported.

### Evidence ledger

| Claim | Source note | Source type | Directly establishes | Limitation / inference boundary |
|---|---|---|---|---|
| NASA-relevant research includes fault detection, diagnostics, prognostics, and prognostic decision making. | `[[diagnostics-prognostics-group-nasa]]` | NASA program page | NASA’s Diagnostics and Prognostics group identifies these research areas as relevant to NASA missions. | Does not by itself establish uncertainty, resource-constraint, or V&V claims, nor a public benchmark or operational endorsement. |
| Expected behavior depends on commanded state, mission phase, persistence, and system state. | `[[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]` | NASA engineering guidance | Supports conditioning detection logic on available operational context. | Engineering guidance does not prove incremental ML benefit or causal fault prediction. |
| Public SMAP/MSL, OPS-SAT, and ESA releases primarily label anomalies, not component degradation or failure. | — | Evidence synthesis grounded in primary notes | Supports narrowing the target to labeled anomaly onset. | Public schemas do not prove that mission teams lack richer private labels. |
| Random or point-adjusted evaluation can overstate spacecraft anomaly performance. | `[[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]` | Peer-reviewed re-evaluation | Supports chronological, event-separated and domain-held-out testing. | Does not by itself establish the best model or transfer result. |
| Conformal coverage under operating-mode and missingness shift is an explicit uncertainty question. | `[[conformal-calibration-under-operating-mode-shifts-and-missingness]]` | Methodological source | Supports groupwise coverage and shift-aware calibration tests. | Forecast-interval coverage is not calibrated physical-failure probability. |

## Candidate Problem Comparison

Scores are judgment scores from 1 to 5: 5 is strongest. They summarize mission value, neglectedness, public-data access, feasibility, technical depth, and publication potential; they are not NASA endorsements.

Weights are equal (one sixth each); the table is a transparent screening decision, not a quantitative NASA prioritization. Telemetry warning scores high on public-data access and feasibility only for a bounded anomaly-onset target; RUL loses those points because public releases lack outcomes and censoring. Triage and radiation candidates lose access/feasibility points because public decision-utility and flight-radiation evidence are thinner; terrain and space-weather have more accessible observations but different ground-truth risks. Health and planetary-protection scores reflect high mission value and technical depth but constrained cohorts or specialized samples. Metadata scores high on access because PDS documentation provides explicit data semantics; the cited evidence addresses archive interpretation and governance, not prospective-warning validation [[pds-data-set-information]].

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

The narrowed telemetry problem wins because it combines real operational value, accessible corpora, and a clear methodological fault line. The original prognostic version loses on data: anomaly intervals do not encode health state, failure time, intervention, or censoring. A more complex survival model cannot recover information the archive never recorded. The cited MGS PDS labels/documentation preserve time ordering, formats, status and calibration information, and distinguish raw/primitive, physical-unit, and derived products; availability is product-specific [[pds-data-set-information]] [[pds-standards-reference-120-2014-03-27]].

ORCHIDS makes the complement operational rather than cosmetic: mission ML preparation can require SME interpretation, time harmonization, feature selection, and provenance across telemetry, commands, event records, schedules, and ground logs; Open MCT illustrates an operational telemetry-monitoring ecosystem [[operational-recommendations-for-capturing-history-and-infusing-data-science-orch]] [[openmctapimd-at-master-nasaopenmct-github]]. The benchmark must therefore ship a semantic/provenance audit as a first-class work package. If onset labels cannot be made auditable, metadata/data-quality interpretation is the evidence-backed fallback.

## Current Practice and State of the Art

The field has three layers: engineering thresholds and expected-state logic; data-driven anomaly detection using statistical, recurrent, reconstruction, and hybrid methods; and newer work on uncertainty, transfer, and robustness. The research gap is not the absence of another architecture. It is the failure to connect these layers in a leakage-resistant operational evaluation.

### Research landscape map

| Practice / approach | Representative source | Target task | Data regime | Evaluation strength | Operational limitation | Relation to proposed gap |
|---|---|---|---|---|---|---|
| Expected-state and threshold/FDIR logic | `[[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]` | Detect and respond to out-of-limits or state-inconsistent behavior | Mission-contextual engineering telemetry and commands | Transparent, testable, operationally grounded | Threshold maintenance and mode coverage can be costly | Supplies the context-aware baseline and alert-budget framing. |
| NASA diagnostics/prognostics program | `[[diagnostics-prognostics-group-nasa]]` | Diagnostics, prognostics, uncertainty, V&V, constrained deployment | Mission and testbed data | Mission-relevant agenda, not a single benchmark | Public labels and flight validation are not supplied | Establishes need; the proposed work tests a reproducible public slice. |
| Telemanom-style forecasting | `[[detecting-spacecraft-anomalies-using-lstms-and]]` `[[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]` | Forecast residuals and threshold anomaly intervals | SMAP/MSL, anonymized channels and commands | Reproducible baseline with operational false-positive discussion | Pre-scaling, anonymization, and anomaly labels limit transfer/prognostic claims | Provides the reconstruction baseline to stress chronologically. |
| OPS-SAT-AD / ESA-AD | `[[the-ops-sat-benchmark-for-detecting-anomalies-in]]` `[[research-article]]` | Annotated anomaly detection | Real telemetry with gaps, irregularity, multiple missions | Stronger realism and annotation than synthetic faults | Fragment/random splits and missing command/failure semantics | Supplies missingness and multi-mission stress tests, not failure truth. |
| Re-evaluation and robustness work | `[[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]` | Audit anomaly scores and split/metric validity | Public spacecraft benchmarks and telemetry | Directly targets overestimation | Does not provide an operational early-warning protocol | Motivates frozen, event-separated, mission-held-out evaluation. |

Telemanom is a necessary reconstruction baseline. It forecasts telemetry with LSTMs and uses dynamic residual thresholds. Its public release makes SMAP/MSL experiments reproducible and includes command encodings, but anonymization and preprocessing constrain semantic and transfer claims [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]. Its paper shows the practical tradeoff between precision and recall and reports a false-positive burden in operations [[detecting-spacecraft-anomalies-using-lstms-and]]. It is evidence that forecasting residuals can support anomaly detection, not evidence of failure prediction.

The release covers 55 SMAP and 27 MSL channels, 105 labeled sequences, and 496,444 evaluated values; 59% of sequences are point anomalies and 41% contextual. Reported reconstruction metrics are benchmark results, not prognostic or cross-mission evidence: the release was pre-scaled with test-set min/max information, while timestamps/channel semantics are anonymized and command context is only module-level. A public TDRS case also shows that unsupervised anomaly detection and telemetry weighting can inform management of aging assets and contributing-parameter review; it is operationally relevant, but a presentation rather than a reproducible benchmark [[utilization-of-unsupervised-anomalies-detector-as-a-tool-for-managing-the-tdrs-c]].

OPS-SAT-AD improves realism by including missing readouts, gaps, changing sampling frequency, amplitude variation, and expert annotation. Yet it contains short fragments rather than a continuous mission timeline, and its published 1,494/529 split is stratified random [[the-ops-sat-benchmark-for-detecting-anomalies-in]]. It therefore supports reproducible anomaly classification and missingness stress tests, but not chronological alert burden, mission-held-out calibration, or time-to-failure.

It has 2,123 engineer-selected, single-channel fragments from nine channels: 434 anomalous and 1,689 nominal, with expert annotation and engineering review. Its roughly 20% anomaly prevalence and selected fragments are not a mission-day alert stream, so it is a robustness/classification resource rather than confirmation of alert burden or time-to-warning.

ESA-AD/ESA-ADB is a stronger stress-test resource: real telemetry from three missions, many points, annotated events, irregular timestamps, mission-phase changes, telecommands, and cross-channel structure [[research-article]]. It is also anonymized: channel names, timelines, measurement types, and mission semantics are removed. Its published results do not establish leave-one-mission-out early-warning calibration, and some difficult settings contain very few anomalies. The benchmark is valuable precisely as a test of what survives when identity and domain are withheld, not as proof of operational transfer.

The reported evaluation uses two of the three missions and 844 annotated events, including rare nominal events and communication gaps; Mission3 was excluded for too few/trivial anomalies and many gaps, and a difficult Mission2 test case has only nine anomalies. Mission-held-out calibration must therefore carry event-level uncertainty and be labeled exploratory when its event count cannot support a pre-specified precision target [[conformal-calibration-under-operating-mode-shifts-and-missingness]]. A direct 2026 counterexample already reports a one-day residual-based warning on a documented anomaly in decommissioned-satellite telemetry; its 80:20, single-event case study lacks conformal, mode-stratified, transfer, and alert-burden evaluation, so this project tests whether that kind of warning survives those controls rather than claiming a first demonstration [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]].

Independent re-evaluation is central evidence. It finds that spacecraft deep-anomaly results can be overestimated, that point-adjusted or accuracy-heavy metrics are misleading, and that simpler methods can beat deeper ones [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]. The proposed study should treat such negative findings as a target outcome. A new Transformer, SHAP plot, or synthetic anomaly generator is not novelty by itself.

## Dataset and Feasibility Assessment

| Corpus (access evidence) | License/access status | System and telemetry | Cadence/duration; variables/missingness | Labels, modes, interventions | Chronology/holdout feasibility and baseline limitation |
|---|---|---|---|---|---|
| SMAP/MSL Telemanom [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] | Public repository; license must be verified per release | NASA SMAP/MSL anonymized multivariate telemetry | 55/27 channels; 105 sequences; cadence/duration and physical units unknown; pre-scaled | Interval labels; point/context mix; module-level command encoding; no intervention/censoring history | Within-channel verification only; anonymization and test-set scaling preclude clean semantic/transfer claims. |
| OPS-SAT-AD [[the-ops-sat-benchmark-for-detecting-anomalies-in]] | Downloadable MIT-licensed benchmark | ESA OPS-SAT, nine single-channel telemetry streams | 2,123 fragments; gaps, irregular cadence, amplitude variation; continuous duration unavailable | Expert-reviewed fragment labels; engineer-selected; maintenance/mode record unavailable | Random 1,494/529 split; no continuous timeline or mission holdout. |
| ESA-AD/ESA-ADB [[research-article]] | Public anonymized benchmark; exact release license must be verified | Three ESA missions, telemetry, telecommands, cross-channel data | Cadence/physical units/timelines anonymized; communication gaps | 844 curated events, rare nominal events; intervention semantics unavailable | Multi-mission stress test; sparse event domains make leave-one-mission-out exploratory. |
| Mars Express thermal/power corpus [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] | Public ML-ready corpus; license must be verified | Mars Express thermal/power telemetry with physical/context features | 2008–2014, three Martian years, 1–60 minute resolutions, 33 power lines | Command, pointing, and flight-timeline context; no validated anomaly/failure endpoint | Strong nominal/mode/forecasting or external-domain control, not onset-warning confirmation. |
| NASA PDS engineering records [[pds-data-set-information]] [[pds-standards-reference-120-2014-03-27]] | Public archives; product-specific access/license and decoding vary | Mission-dependent engineering products with labels/status/calibration | Sampling, duration, variables, missingness are product-specific | Metadata may preserve units/status; anomaly/intervention linkage unresolved | Possible semantic-enrichment source; no qualifying public precursor-to-loss-of-function corpus was found in the targeted search. |
| SCAD [[github-jwd164space-cyber-anomaly-detection-dataset-the-scad-dataset-provides-hig]] | Public digital-twin resource; license must be verified | Simulated flight-software-style telemetry | About 140 columns; normal-mode variation; 1,800 attack scenarios | Synthetic cyber-attack labels, not physical fault labels | Controlled robustness/control only; excluded from real-flight and transfer confirmation. |

### Public-data inventory

| Corpus / access status | License / reproducibility | Mission, telemetry, cadence / duration | Channels, missingness, labels, modes/interventions | Chronology / holdout feasibility | Main limitation |
|---|---|---|---|---|---|
| SMAP/MSL via Telemanom repository (`[[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]`) — downloadable benchmark | Repository release; verify exact terms at checkout | SMAP and MSL spacecraft telemetry; cadence, duration, and physical units are anonymized/partly undocumented | Anonymized channels; anomaly intervals/classes; command encodings; missingness and maintenance effects unresolved | Within-channel chronology is possible from released streams; spacecraft/missions are not cleanly held out beyond the provided split | Pre-scaled values, anonymized semantics, and anomaly—not failure—labels. |
| OPS-SAT-AD (`[[the-ops-sat-benchmark-for-detecting-anomalies-in]]`) — public benchmark release | MIT-licensed per the source note; reproducible fragments | OPS-SAT channels; irregular sampling and short fragments; exact continuous duration is not supplied | Real gaps and sampling changes; expert anomaly labels; synchronized commands, interventions, and physical modes unknown | Useful for robustness and classification; published stratified random split is not a prospective chronology | Fragment selection and random split do not establish warning lead time or mission-held-out calibration. |
| ESA-AD / ESA-ADB (`[[research-article]]`) — public multi-mission release | Public dataset/documentation; verify release-specific license | Three ESA missions; irregular timestamps and mission-phase changes; exact cadence/duration are release-specific | Annotated anomalies, telecommands and cross-channel structure where released; anonymized semantics; intervention effects unknown | Best candidate for external-mission stress testing if identity and chronology can be reconstructed | Anonymization and sparse difficult events limit semantic and calibration claims. |
| NASA PDS engineering archives (`[[pds-data-set-information]]` `[[pds-standards-reference-120-2014-03-27]]`) — public archive/documentation, dataset-dependent | Archive/license is product-specific; labels and decoders must be checked per product | Mission engineering products may preserve physical units, formats, and provenance; cadence/duration vary | Metadata and status/calibration context may exist; linked anomaly, intervention, and failure labels are not established | Potentially strongest semantic/provenance source, but compatible mission-held-out corpus is unverified | Access to an archive is not evidence of a usable labeled early-warning benchmark. |

Unknown fields are intentionally marked as unresolved rather than inferred; access, license, cadence, label provenance, and intervention status must be frozen in dataset cards before modeling.

SMAP/MSL and Telemanom are reproducible reconstruction data, but their release contains anonymized timestamps and channels, pre-scaling choices, and anomaly sequences rather than physical failure labels. They are suitable for within-channel chronological tests and code verification. They are weak evidence for cross-spacecraft semantics or failure prognosis.

OPS-SAT-AD is MIT-licensed and operationally messy. It is useful for missingness, irregular cadence, and annotation robustness. Its fragments and stratified random split require reconstruction of chronology, if possible, before any warning claim. If chronology cannot be recovered, it must be used only for classification or controlled robustness, not as the confirmation test.

ESA-AD/ESA-ADB offers the most credible multi-mission stress test. The study should verify the exact release, license, channel and command availability, timestamp integrity, event definitions, and whether mission identity can be held out without using hidden identifiers. Its anonymization is a scientific limitation: command context may carry signal, but it may also encode mission-specific shortcuts or be unavailable before the alert.

NASA PDS engineering archives may provide richer semantics and provenance. PDS labels describe bit-level content and format, and standards distinguish primitive streams, physical-unit values, and derived products [[pds-data-set-information]] [[pds-standards-reference-120-2014-03-27]]. They are promising for a future curated benchmark, but archive availability alone does not guarantee linked anomaly, intervention, or failure labels. The available search found no public corpus with auditable precursor, loss-of-function, intervention, recovery, and censoring timelines. That absence is a limitation of the recommendation, not proof that mission teams lack such records.

The data ladder should be explicit: SMAP/MSL for reconstruction; OPS-SAT-AD for real missingness and irregularity; ESA for multi-mission stress testing; Mars Express for semantically documented nominal/context forecasting; PDS for semantic and provenance enrichment if a compatible series is found; and SCAD only for controlled synthetic-security ablations. None is, by itself, a flight-readiness dataset.

## Novelty and Contradiction Analysis

The strongest novelty is evaluation governance. Existing work often asks whether an anomaly score detects a labeled interval. The proposed study asks whether a warning target survives time, event, mode, missingness, spacecraft, and mission separation, and whether uncertainty remains useful under those shifts. That is a different scientific question and produces a reusable benchmark artifact even when the model fails to transfer.

Four tensions must remain visible:

- **Reproducibility versus validity.** Benchmark reproducibility is not operational validity. Public data are useful, but random fragments and post hoc labels cannot establish prospective warning.
- **Command context versus shortcuts.** Command context may reduce false alarms during expected transitions, but only if it is available at prediction time and remains beneficial after shuffled-command, time-shift, metadata-removal, and held-out-domain tests.
- **Coverage versus failure risk.** Conformal coverage is not failure-risk calibration. Forecast intervals and event-warning scores require separate calibration analyses.
- **Anomaly labels versus prognosis.** Anomaly labels do not become prognostic labels merely because a residual rises before them.

Ordinary split conformal assumes exchangeability that dependent, drifting telemetry can violate. Weighted/nonexchangeable variants only bound degradation when distributional discrepancy is controlled; EnbPI-style methods offer approximate marginal coverage under a strong-mixing condition that may fail at command transitions, outages, interventions, and anomaly onset. Wider joint or Bonferroni-style intervals can restore coverage at an alert-policy cost. The confirmation report must therefore show coverage error, width, and abstention at the first unseen mode/mission, not only nominal marginal coverage [[conformal-calibration-under-operating-mode-shifts-and-missingness]].

The original hypothesis should therefore be split into falsifiable sub-hypotheses: (H1) a compact forecaster beats persistence and statistical baselines on event-level warning under chronology; (H2) command/mode context improves alert burden at matched recall without domain shortcuts; (H3) shift-aware conformalization preserves useful groupwise coverage under missingness and unseen modes; and (H4) any gains persist on an untouched spacecraft or mission. Failure of H2–H4 does not invalidate anomaly-onset research; it narrows the result.

### Closest-work and novelty table

| Closest work | Scientific question / data regime | Evaluation and uncertainty claim | Deployment / artifact | Exact difference from this study |
|---|---|---|---|---|
| `[[detecting-spacecraft-anomalies-using-lstms-and]]` | LSTM residual anomaly detection on SMAP/MSL | Point/interval anomaly metrics and false-positive burden | Telemanom-style detector | Adds frozen chronological, event-separated, mode/missingness and mission-held-out warning tests. |
| `[[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]` | Open implementation with command encodings | Reproducibility baseline; no cross-mission calibration claim | Code and benchmark files | Audits preprocessing and treats command conditioning as a falsifiable ablation. |
| `[[the-ops-sat-benchmark-for-detecting-anomalies-in]]` | Expert-labeled OPS-SAT anomaly fragments | Stratified random fragment classification | Public benchmark | Reconstructs chronology where possible and measures alert burden/lead time rather than only fragment classification. |
| `[[research-article]]` | ESA multi-mission real telemetry anomalies | Multi-mission anomaly benchmark; transfer uncertainty unresolved | Public ESA-AD/ESA-ADB resource | Makes external-mission transfer and groupwise calibration primary tests. |
| `[[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]` | Re-evaluates deep anomaly detection | Shows split/metric overestimation risk | Re-evaluation and recommendations | Converts the warning into preregistered canaries and a frozen confirmation set. |
| `[[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]]` | Real-spacecraft telemetry anomaly prediction | Mission-specific time-series evaluation | Applied satellite study | Separates anomaly onset from failure and requires held-out-domain evidence. |
| `[[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]]` | Mars Express semantic telemetry preparation | Data-readiness and semantic context | Curated mission data | Uses semantic metadata as a controlled covariate, not as proof of transfer. |
| `[[utilization-of-unsupervised-anomalies-detector-as-a-tool-for-managing-the-tdrs-c]]` | NASA TDRS operational anomaly support | Operational utility evidence | Mission operations tool | Treats alert burden and analyst workflow as measured outcomes in a public benchmark. |
| `[[physics-informed-real-nvp-for-satellite-power-system-fault-detection]]` | Physics-informed power-system fault detection | Fault detection on modeled/testbed regimes | Compact model candidate | Adds public-data provenance, chronology, and cross-mission calibration rather than architecture novelty. |
| `[[fault-detection-and-diagnosis-in-spacecraft-electrical]]` | Model-based spacecraft electrical FDD | Engineering diagnosis, not public prognostic labels | Physics/model-based analysis | Uses it as a mission-grounded baseline and explicitly does not infer failure probability. |

## Recommended Research Specification

Define the target before model selection. Let an event be a documented anomaly interval with onset (t_e), after excluding or separately labeling nominal mode changes, data outages, and sensor-like faults. At time (t), using only information timestamped at or before (t), predict whether onset occurs in ([t+h_1,t+h_2]). Pre-specify one or more horizons, for example short, medium, and long warning windows, and do not tune them on the confirmation set. If a dataset lacks reliable onset chronology, the target becomes interval detection rather than early warning.

Define observation cadence, channel/subsystem scope, event and non-event windows, censoring rules, maintenance/intervention exclusions, alert persistence, cooldown, and an alert budget before fitting. Separate nominal regime-change alerts from anomaly alerts. Do not call an event a degradation or failure without a validated health-state or endpoint label.

- **Baselines.** Compare persistence and last-value rules; seasonal/statistical forecasts; logistic or tree models; a Telemanom-style residual detector; quantile forecasting; ordinary split conformal; a dependence-aware method such as EnbPI; and one compact sequence model.
- **Context comparisons.** Command/mode conditioning is optional: use chronologically nested telemetry-only, commands-only, inferred-mode-only, telemetry-plus-mode, and telemetry-plus-command comparisons; mask commands after the forecast origin and remove mission identity.
- **Transfer checks.** Gains count only if they survive shuffled/time-shifted commands and held-out modes/spacecraft, excluding policy-confounding shortcuts [[command-conditioned-mode-aware-modeling]].
- **Deployment reporting.** A deployable candidate should report parameter count, latency, memory, update frequency, and a CPU-only or otherwise explicit onboard proxy. Do not claim flight deployment from a desktop benchmark.

The expected artifact is a benchmark repository with download scripts, immutable split manifests, checksums, channel maps, label cards, baseline implementations, calibration reports, and a negative-result map. A modest model that exposes leakage or transfer failure is a successful scientific result if the evidence is reproducible.

## Evaluation and Anti-Leakage Protocol

Use four progressively harder settings where the data permit: within-channel chronological testing; held-out-channel testing; held-out-spacecraft testing; and external-mission transfer. Prefer leave-one-event-out or event-group separation when the same event produces many windows. The final confirmation set must be frozen before model selection and never used to tune horizons, thresholds, preprocessing, calibration, or feature lists.

All preprocessing must be fitted inside the training/calibration period: scaling, imputation, feature selection, channel mapping, mode labels, missingness transforms, and conformal scores. A feature is legal only if available at prediction time. Commands must be time-shift tested; post-event commands, maintenance records, labels, and future-derived summaries are leakage. Windows from the same anomaly, intervention, or contiguous episode cannot cross train and test. Test-set min/max scaling, global interpolation, and label-derived threshold selection are prohibited.

Run explicit canaries:

- **Label and time controls:** label shuffle and time shift.
- **Feature controls:** future-feature injection and preprocessing leakage audit.
- **Split controls:** random-fragment versus chronological split comparison.
- **Metadata controls:** metadata removal and mission-identity removal.
- **Command controls:** command shuffle and command time shift.

Include negative controls where a label or event is deliberately moved outside its true time. If performance remains high under a canary, the evaluation is not trustworthy.

Report:

- **Event and alert outcomes:** event counts, base rates, precision-recall and AUCPR, missed-event rate, false alarms per mission-day and channel-day, warning lead time, alert duration, and persistence sensitivity.
- **Uncertainty:** confidence intervals, calibration curves, Brier or log loss for a separately defined warning score, expected calibration error with uncertainty, and coverage and width for forecast intervals.
- **Stratification:** operating mode, missingness burden, horizon, mission phase, and anomaly proximity.
- **Resampling:** use bootstrap or event-level resampling, not point-level iid assumptions.

Conformalization is conditional. Use a training/calibration split that respects chronology and event groups. Compare global, mode-conditional, recency-weighted, and dependence-aware variants with abstention or interval widening when support is sparse. Evaluate marginal and groupwise coverage, coverage error, interval width, sharpness, and coverage after the first unseen mode or mission. A nominal aggregate coverage number cannot hide severe undercoverage in the regime where the warning matters. Interval noncoverage is not an event probability; event-risk calibration must be evaluated separately.

## Risks, Threats to Validity, and Stop Conditions

The main threats are:

- label ambiguity;
- temporal and event leakage;
- operating-mode confounding;
- missing-not-at-random telemetry;
- intervention censoring;
- nonstationarity;
- anonymization;
- small event counts; and
- simulator-to-flight mismatch.

Public anomaly intervals may mix physical faults, benign transitions, data-quality failures, and annotation decisions. The study should preserve those categories where possible and state what is unknown.

Stop or narrow the project if no dataset supports a defensible onset time; if event counts are too small for intervals and domain holdouts; or if chronological performance collapses to a trivial baseline with unacceptable alert burden. Stop or narrow the project if calibration requires future or test-domain information; if command gains vanish under availability and shuffle tests; or if intervals become operationally vacuous. A no-go on the broad claim is not a failed study. It should trigger a metadata/data-quality benchmark or a nominal-mode-only calibration result.

Do not release sensitive mission details, infer physical vulnerabilities from anonymized channels, or imply NASA endorsement. Any synthetic anomalies must be labeled as synthetic and used only for controlled robustness, never as real-fault validation. The work is research-only and not safety- or flight-validated.

SCAD is a simulated digital-twin cyber-anomaly resource with flight-software-style channels, mode variation, and labeled attack scenarios; it may support controlled security/robustness ablations, but it is not evidence of physical-fault validation, operational transfer, or NASA mission-specific need [[github-jwd164space-cyber-anomaly-detection-dataset-the-scad-dataset-provides-hig]].

## Execution and Reproducibility Plan

In the first 30 days, freeze the claim, event definitions, horizons, alert budget, datasets, licenses, and split rules. Reproduce Telemanom and simple baselines. Build a data audit that records cadence, missingness, label intervals, mode proxies, channel identity, and possible intervention boundaries. Decide which corpora can support chronological evaluation before building complex models.

By 90 days, publish an internal benchmark report with four split settings, leakage canaries, baseline metrics, event-level uncertainty, and a pre-registered confirmation manifest. Implement quantile and conformal layers, including a dependence-aware baseline and abstention. Treat command conditioning as an ablation. If the data do not support a meaningful held-out domain, state that plainly and narrow the result.

By 12 months, deepen missingness and drift analysis, test observed-gap-derived missingness patterns, and seek independent review from spacecraft-health or operations experts. Package code, download scripts, environment lockfile, dataset cards, model cards, split manifests, checksums, experiment registry, calibration report, result tables, and limitation statement. Release the strongest result and the failure cases. Preserve a frozen confirmation set and a machine-readable provenance trail.

## Evidence That Would Change the Recommendation

Broaden the recommendation only if an independently curated public corpus supplies stable spacecraft and subsystem identity, physical units, synchronized telemetry and commands, documented interventions, a real degradation or failure endpoint, censoring rules, precursor timing, and enough independent events for mission-held-out testing. A mission-team validation that existing anomaly intervals are known precursors to component degradation would also change the label judgment.

Upgrade command conditioning only if commands are available before the alert, benefits persist after controlling for telemetry history and missingness, shuffled and time-shifted commands remove the gain, and the gain survives held-out modes or missions while reducing false alarms at matched recall. Reject it as a core assumption if it works only in random fragments or through mission identity.

Upgrade conformalization only if groupwise coverage remains near target across modes, missingness regimes, mission phases, and at least one unseen domain, with intervals narrow enough to support the alert policy. Narrow to nominal-mode calibration if coverage fails only under unseen regimes. Reject the uncertainty claim if calibration uses future data or produces intervals too wide to act on.

Change the entire telemetry recommendation to NO-GO if every public dataset fails to support a bounded anomaly-onset target, if all held-out-domain results are indistinguishable from trivial baselines with unacceptable alert burden, or if event scarcity makes uncertainty reporting meaningless. The next-ranked candidate would then be mission telemetry metadata and data-quality interpretation.

## Annotated Bibliography

- [[diagnostics-prognostics-group-nasa]] — NASA program context for uncertainty, resource-constrained prognostics, and V&V; mission-need evidence, not a public telemetry benchmark.
- [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]] — NASA engineering guidance establishing state, command, and phase context; it defines operational logic rather than ML performance.
- [[detecting-spacecraft-anomalies-using-lstms-and]] and [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] — the foundational SMAP/MSL forecasting/reconstruction baseline and release; reproducible, but anonymized and unsuitable for unqualified prognostic claims.
- [[the-ops-sat-benchmark-for-detecting-anomalies-in]] — expert-annotated real OPS-SAT fragments with missingness and irregularity; random fragment splits prevent mission-day warning validation.
- [[research-article]] — ESA-AD/ESA-ADB multi-mission anomaly corpus with telecommands and curated events; anonymization and sparse difficult domains constrain held-out calibration.
- [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]] — independent evidence that split/metric choices can overstate deep-anomaly results; it motivates the leakage canaries and simple baselines.
- [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]] — real decommissioned-satellite, one-day warning case; valuable direct precedent but single-event and non-conformal.
- [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] — semantically richer Mars Express thermal/power telemetry; useful external nominal/control data without a validated anomaly/failure endpoint.
- [[utilization-of-unsupervised-anomalies-detector-as-a-tool-for-managing-the-tdrs-c]] — public NASA operational use case for fleet anomaly management and parameter weighting; not a reproducible benchmark.
- [[pds-data-set-information]] and [[pds-standards-reference-120-2014-03-27]] — primary archive/standards evidence for telemetry semantics, units, and provenance; archive presence does not establish event labels.

## Final Verdict

**NARROW — proceed only with calibrated, anomaly-onset warning under chronological, event-separated, mode/missingness-shift, and mission-held-out evaluation.** Command conditioning is a falsifiable ablation. Conformalization is a conditional uncertainty layer. The study must not claim degradation prediction, physical-failure probability, remaining useful life, NASA endorsement, operational readiness, or safety validity without new labels and mission-level validation.

