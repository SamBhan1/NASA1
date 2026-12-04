---
title: Interim report — simultaneous-targets-vs-alert-budget
id: interim-report-simultaneous-targets-vs-alert-budget
tags:
- spacecraft-warning-improvement-1136e5
- locus-simultaneous-targets-under-alert-budget
created: '2026-11-16T06:59:53.452514Z'
updated: '2026-11-16T07:11:58.555041Z'
status: evergreen
type: interim
deprecated: false
summary: Real-flight benchmarks support high task-scoped detection, but no evidence
  supports simultaneous 90–95% warning precision and recall under rare-event prevalence,
  a fixed mission-day alert budget, early-warning timing, and held-out mission transfer.
---

# Interim report: simultaneous-targets-under-alert-budget

**Locus question:** Under a rare-event base rate and an explicit mission-day alert budget, can warning recall and precision both approach 90–95%?
**Flavor:** dialectical

## What the corpus already said

The width corpus already gives the stronger methodological case to the alert-budget side of the dispute. ESA-ADB and OPS-SAT show that real-flight, expert-annotated telemetry is now available and that high task-scoped scores can occur, but their protocols are not equivalent to a chronological, mission-held-out early-warning test. The re-evaluation of spacecraft benchmarks identifies threshold tuning on test data, standard random splits, point-adjusted scoring, and simple-baseline failures as sources of overestimation. The corpus therefore frames the issue as a genuine scope conflict: benchmark detection performance can be high while deployable precision, recall, and false alarms per mission-day remain unestablished ([[the-ops-sat-benchmark-for-detecting-anomalies-in]], [[research-article]], [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]], [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]]).

## What the new sources say

No additional sources were fetched in this depth pass. The source allowance was left unused because the existing primary source set directly covers the alert-budget question; this investigation instead read the full source bodies and reconciled their denominators, event definitions, split protocols, and operational measures. That avoids adding generic precision-recall commentary that would not establish spacecraft prevalence or false-alarm workload.

The OPS-SAT benchmark is the strongest positive case for high precision/recall on a bounded task. It contains 2,123 short, single-channel real telemetry fragments from nine channels, with 434 anomalous fragments (about 20%), 1,494 training segments, and 529 test segments. The paper says the fragments were selected as “interesting” by operations engineers, then annotated by three ESA spacecraft operations engineers, curated by two ML experts, and reviewed again by the operations engineers. It reports seven metrics, including precision, recall, F1, MCC, AUROC, and AUPRC. This is useful evidence that an engineered detector can separate curated fragments at a high score, but the paper explicitly uses “stratified random sampling” to preserve the anomaly percentage in train and test. A 20% anomaly-fragment prevalence and random fragment sampling are not a rare-event mission-day operating point. The benchmark therefore supports reproducibility of fragment classification, not simultaneous 90–95% precision and recall under an alert quota.

ESA-ADB is a stronger operationally realistic positive case, but its own numbers expose the trade-off. The dataset covers two benchmarked ESA missions with 1,551,591,259 data points, 844 annotated events, and only 0.57% and 1.80% annotated-point density by mission. It distinguishes anomalies from “rare nominal events” such as commanded manoeuvres, resets, and calibrations; most annotated events in one mission are rare nominal events rather than faults. The paper reports a Telemanom-ESA-Pruned corrected event-wise F0.5 of 0.968 for anomalies-only on Mission 1 and says dynamic thresholding “merges adjacent detections together” to obtain the highest alarming precision. But F0.5 weights precision more than recall, is event-wise rather than an alert-per-day measure, and the paper says the algorithm can detect anomalies too early, producing poor timing quality. Its strongest score is thus compatible with a precision-favoring operating point, not evidence that recall, precision, lead-time coverage, and alert burden all sit in the 90–95% range simultaneously ([[research-article]]).

The same ESA-ADB paper states the operational reason an alert budget matters: false positives are costly to resolve and can deter operators from using the system; repeated alarms for one continuous anomaly are “annoying and confusing” nearly like false positives. Its corrected event-wise precision counts at most one event-level true positive and explicitly penalizes multiple detections. This is directionally correct, but it is still not a mission-day workload constraint. A detector can obtain strong event-wise precision by merging or suppressing repeated alerts while producing too many distinct alerts across long nominal periods. The next experiment must therefore report both event-level recall/precision and an explicit alert rate such as distinct alarms per mission-day, with cooldown and deduplication rules frozen before test evaluation.

The spacecraft re-evaluation supplies the strongest negative case. It reports that many anomaly-detection studies determine thresholds using test data, that ordinary random cross-validation is inappropriate for dependent and drifting telemetry, and that point adjustment can “artificially inflate metric scores.” The paper describes a particularly revealing failure: when a single point inside an anomalous sequence is detected, point adjustment can mark the entire sequence as true positive. It also reports that a random signal can outperform nearly all methods on the point-adjusted metric, while raw-signal and classical baselines can outperform sophisticated anomaly transformers. For alert-budget claims, this is decisive: a metric that gives credit for covering a long event after one hit does not establish that the system raised a timely, non-redundant, high-confidence warning at an acceptable false-alarm rate ([[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]).

The small published early-warning case study is not counterevidence. It uses one decommissioned satellite’s DTG subsystem, an 80:20 split, a one-day forecast horizon, and a single documented anomaly for which the model alarmed on 9 May before a 10 May event. It reports no false alarms per mission-day, no precision/recall confidence interval, no mode-stratified result, and no held-out spacecraft or mission. It demonstrates that a forecast residual can precede one known event; it cannot estimate a 90–95% warning operating point ([[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]]).

## Evidence synthesis

### Position A: 90–95% precision and recall can coexist on a carefully scoped benchmark

The positive position is not frivolous. OPS-SAT provides real flight data and expert labels, and its curated fragment prevalence makes supervised discrimination feasible. ESA-ADB reports 0.968 corrected event-wise F0.5 for anomalies-only in one mission, while its dynamic thresholding and alarm merging materially improve alarming precision. If “recall” means detecting an event at least once, if alerts are merged, if the anomaly family is stable, and if the evaluation domain resembles training, then a 90–95% precision/recall claim may be attainable for a subset of events or channels. This is a legitimate engineering subclaim.

But that position changes the question’s denominator and operating conditions. It does not address rare-event base rates, a fixed mission-day budget, lead-time coverage, calibration, or held-out mission transfer. It is strongest for event-wise, task-specific detection and weakest for deployable early warning.

### Position B: under rare events and a fixed alert budget, the joint 90–95% target is generally infeasible without narrow scope

The negative position has the better evidence for the actual locus. At prevalence \(\pi\), precision is \(PPV = (r\pi)/(r\pi+f(1-\pi))\), where \(r\) is recall and \(f\) is the false-positive rate. If prevalence is 1% and recall is 90%, achieving 90% precision requires \(f \le 0.10\%\); achieving 95% precision requires \(f \le 0.047\%\). At 0.1% prevalence, 90% recall and 90% precision require \(f \le 0.01\%\), while 95% precision requires roughly \(0.0047\%\). These are not impossible mathematically, but they are stringent enough that a mission-day alert budget, mode changes, missing blocks, and multiple channels must be part of the claim. If the system evaluates thousands of channel-time opportunities per day, even a tiny per-opportunity false-positive rate can exceed the operator’s alert budget unless alarms are clustered and deduplicated.

The practical implication is that precision and recall are not independent knobs. Raising the threshold to meet a mission-day alert cap usually reduces recall or lead-time coverage; relaxing it to recover early warnings increases false alarms. Calibration does not remove this trade-off: it makes the probability meaningful, but the threshold still encodes the cost ratio and base rate. A 90–95% number is therefore defensible only after specifying the event unit, forecast window, cooldown/merge rule, prevalence, alert budget, and frozen domain.

For the next experiment, the scientifically honest target is a Pareto frontier, not a single promised score. On a genuinely rare, chronological, untouched domain, a plausible initial target is 70–90% event recall at 70–90% precision under a pre-registered alert budget, with 90–95% reserved as an aspirational upper bound for a narrow, stable anomaly family. A 90%+ value on one metric should not be accepted if the other falls below the agreed operating floor or if the system exceeds the alert budget. Confidence intervals should be event-bootstrap or block-bootstrap intervals, not point estimates over correlated samples.

The base-rate constraint can be stated before any model is trained. If \(\pi\) is event prevalence, \(r\) warning recall, and \(f\) the false-positive rate, then \(PPV=(\pi r)/(\pi r+(1-\pi)f)\). At 1% prevalence, 90% recall and 90% precision require \(f\leq 0.10\%\); 90% recall and 95% precision require about \(f\leq 0.048\%\). At 0.1% prevalence, the corresponding limits are about 0.010% and 0.0047%. These are mathematical requirements, not evidence that a detector can meet them. With many channel-time opportunities per day, the project must also report distinct alarms per mission-day after a frozen cooldown and deduplication policy; event merging can prevent duplicate credit inflation but does not itself prove a low false-alarm rate over long nominal periods.

This makes the affirmative and negative positions compatible only after scope is made explicit. OPS-SAT and ESA-ADB support a narrow yes for curated fragments or stable event families under in-domain event-wise scoring. The re-evaluation and CNES operational experience support a project-level no for assuming the same numbers under rare prevalence, early-warning timing, and bounded operator workload. Calibration does not remove the trade-off: it makes probabilities interpretable, while the threshold still encodes the base rate, lead-time requirement, and operator cost.

The concrete next experiment should freeze one event unit, one forecast window, one minimum lead time, one alarm cooldown, and one mission-day alert budget before model comparison. Use chronological train/validation/test partitions with event separation and a purge at least as long as feature lookback plus forecast horizon. Fit scaling, imputation, missingness indicators, residual models, and probability calibration on training or calibration data only; choose thresholds on calibration data only; then lock the full pipeline and evaluate once on a spacecraft- or mission-held-out confirmation domain. Compare persistence and robust statistical limits, logistic/tree models, residual detectors, quantile/conformal intervals, dependence-aware variants, and only then a compact sequence model. Report event recall/precision, warning-window coverage, lead-time distribution, Brier or reliability results, alarms per mission-day, duplicate-alert rate, and strata by mode, command availability, missingness, anomaly class, and spacecraft.

Stop or narrow the project if the held-out domain has too few independent events for useful confidence intervals; if command/mode gains disappear under availability, permutation, or time-shift controls; if calibration degrades materially by mode or missingness regime; if a 90% recall threshold exceeds the alert budget; or if performance depends on point adjustment, test-set thresholding, or random fragment splits. Proceed only as a scoped anomaly-onset warning study if the frozen confirmation data show a nontrivial Pareto improvement over persistence/statistical baselines without increasing the pre-registered alert burden.

## Open questions

- The corpus does not provide a public spacecraft dataset with enough independently confirmed onset events to estimate 90–95% recall and precision together with narrow confidence intervals at a realistic mission-day base rate.
- ESA-ADB reports operationally motivated event metrics but does not publish a universal false-alarms-per-mission-day threshold; the project must set that threshold with an explicit operator-cost assumption.
- The exact event prevalence for the proposed `spacecraft_warning` task, after defining forecast windows and excluding post-event telemetry, remains to be measured.
- It remains unknown whether a held-out spacecraft or mission retains enough invariant signal for a 90% precision floor; the current public benchmarks do not establish this.
- The fetcher permission failure prevented checking the primary full texts for several methodology papers that would sharpen the alert-budget and precision-recall literature comparison.

## Sources

1. [[the-ops-sat-benchmark-for-detecting-anomalies-in]] — OPS-SAT real-flight benchmark, data curation, random split, metrics, and prevalence.
2. [[research-article]] — ESA-ADB benchmark, mission-scale event density, rare nominal events, F0.5/alarming precision, and operator-oriented evaluation.
3. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]] — leakage, point-adjustment inflation, simple baselines, and threshold-selection critique.
4. [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]] — one-day warning case study and limitations of its 80:20 single-event evaluation.
5. [[open-archive-toulouse-archive-ouverte-oatao]] — operational monitoring context and absence of a reproducible public alert-budget threshold.
6. [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]] — NASA fault-detection/response context for the cost of false or inappropriate responses.

## Committed position

The evidence supports a narrow yes but a project-level no: 90–95% precision and recall can coexist for a curated, stable anomaly family under event-wise scoring, yet the current public spacecraft evidence does not justify expecting both simultaneously under realistic rare-event prevalence, a fixed mission-day alert budget, early-warning timing, and held-out mission transfer. The next experiment should therefore pre-register a Pareto frontier and an alert cap, and should treat 90% recall at 90% precision as a pass condition only if it survives chronological event separation, calibration-only threshold selection, deduplicated alerts, and an untouched spacecraft or mission; otherwise the project should narrow its claim rather than tune the test set. 

- **Position:** Under realistic rare-event prevalence and a fixed alert budget, simultaneous 90–95% warning recall and precision is not a defensible general target; it is plausible only for a narrowly defined, stable event family after frozen held-out validation.
- **Confidence:** medium (50–80%)
- **Boundary conditions:** This applies to mission-level anomaly-onset warning with event-separated alerts, explicit lead-time windows, and held-out modes/spacecraft; it does not rule out 90–95% fragment classification or event-wise detection on curated in-domain benchmarks.
- **What would change this position:** A large, independently labeled, chronological and mission-held-out evaluation showing both at least 90% recall and 90% precision, with calibrated probabilities, non-overlapping alert cooldowns, confidence intervals excluding the alert-budget failure region, and no test-set threshold tuning would overturn the negative general claim.
- **Evidence weight:** Two real-flight benchmark papers support high task-scoped scores; one independent spacecraft re-evaluation and one operational early-warning case study strongly constrain interpretation; no source establishes simultaneous 90–95% precision/recall under a frozen mission-day alert budget.
