---
title: Interim report — conformal coverage under mode shift and missingness
id: interim-report-conformal-coverage-under-mode-shift-and-missingness
tags:
- spacecraft-warning-improvement-1136e5
- locus-conformal-coverage-under-mode-shift-and-missingness
created: '2026-11-16T07:15:23.093268Z'
updated: '2026-11-16T07:29:29.843277Z'
status: evergreen
type: interim
deprecated: false
summary: Dependence-aware conformalization can make marginal chronological coverage
  auditable, but 90–95% conditional coverage across unseen spacecraft modes and missingness
  regimes is not defensible without support assumptions, widening, or abstention.
---

# Interim report: conformal coverage under mode shift and missingness

**Locus question:** Can conformal or dependence-aware forecast intervals retain 90–95% useful groupwise coverage without becoming operationally too wide under spacecraft mode shifts and missing telemetry?

**Flavor:** dialectical

## Scope and evidence boundary

The project asks for anomaly-onset warning, but a forecast interval is not a probability of failure. Interval coverage concerns whether a future continuous telemetry value is contained in a set; warning recall and precision concern an event label and a decision threshold. The two can be coupled only after the team predefines the event, horizon, censoring/intervention rules, and alert policy. A noncovered value is not automatically a fault, and a covered value is not evidence that a future fault cannot occur.

The existing spacecraft-warning implementation and synthetic numbers are smoke tests only. The real-flight evidence is also narrower than the desired claim. OPS-SAT provides expert-annotated telemetry with data gaps, artifacts, changing sampling frequencies, and amplitude variation, but its 2,123 short fragments use a stratified random train/test split rather than a chronological or mission-held-out calibration design [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]] [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry]]. ESA's larger anomaly dataset has curated annotations from three missions and an 11.6 GB release, making mission rotation feasible, but it remains an anomaly-detection benchmark rather than a validated failure-onset or interval-coverage benchmark [[esa-anomaly-dataset-zenodo]] [[github-esaanomaly-dataset-esas-anomaly-dataset-of-real-satellite-telemetry-from]]. Mars Express supplies a much longer, time-ordered continuous prediction resource and documents missing values caused by communication problems, but it is a thermal-power prediction dataset without general anomaly-onset labels [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]].

These sources support a real-data calibration experiment. They do not support promising 90–95% cross-mission warning performance in advance.

The stronger conditional claim is also ruled out in the general case: exact distribution-free conditional coverage is incompatible with informative finite-width intervals, and approximate subgroup coverage requires a restricted family of groups, support assumptions, or very wide intervals [[arxiv190304684v2-mathst-15-apr-2020]]. Weighted conformal under covariate shift is useful only when the test covariate law changes by a known or estimable likelihood ratio while the conditional response law remains stable [[conformal-prediction-under-covariate-shift]]. A new spacecraft mode can change the response law itself, so mode-weighting is an empirical transport hypothesis to be tested on held-out modes, not a universal correction.

## The methodological case for conformalization

Ordinary split conformal is attractive because it wraps a point or quantile forecaster and gives finite-sample marginal coverage under exchangeability. Conformalized quantile regression (CQR) adds a useful width improvement: it starts with conditional lower and upper quantiles, then calibrates their residual misspecification, so intervals can adapt to heteroscedasticity rather than having one global width [[conformalized-quantile-regression]]. That is a sensible first upgrade over a fixed residual band when telemetry variance differs by load, phase, or operating region.

The key limitation is the guarantee's scope. CQR's exact statement is marginal over exchangeable calibration and test examples. It does not guarantee coverage conditional on a spacecraft mode, missingness pattern, future mission, or anomaly proximity. A conditional quantile model can make intervals shorter in familiar regimes while still undercovering a rare or shifted regime. Thus CQR is a width-efficient baseline, not evidence of conditional validity.

For dependent telemetry, EnbPI is a more appropriate comparator than naïve split conformal. Xu and Xie construct sequential intervals without requiring exchangeability and establish finite-sample, approximately valid marginal coverage for broad regression functions when errors are strongly mixing [[conformal-prediction-interval-for-dynamic-time-series]]. That assumption is plausible for some stable thermal streams and least plausible at command transitions, safe-mode entry, sensor outages, interventions, and anomaly onset. EnbPI therefore provides a principled dependence-aware baseline, not a blanket spacecraft guarantee.

Two online approaches are especially relevant to mode drift. Barber, Candès, Ramdas, and Tibshirani replace unweighted calibration with prespecified weighted procedures and bound coverage loss through distributional discrepancies between the calibration/test sequence and swapped sequences [[conformal-prediction-beyond-exchangeability]]. Their result is useful when recency or covariate similarity is a credible proxy for the next regime; it is not a universal guarantee after an abrupt unrepresented mode change. Gibbs and Candès' adaptive conformal inference (ACI) updates the nominal error level after observed misses and targets long-run coverage frequency under changing distributions, while noting a stability/adaptivity trade-off in the update rate [[adaptive-conformal-inference]]. Zaffran et al. extend this line to general-dependent time series with an expert-aggregation variant, but their empirical case study is electricity-price forecasting, not spacecraft telemetry [[adaptive-conformal-predictions-for-time-series]].

ACI/AgACI exposes an operational catch: it learns from realized outcomes. It can correct persistent undercoverage after a new regime has produced labels, but it cannot make the first unseen-mode interval valid before feedback, and its short-window or subgroup behavior is not the same as long-run marginal coverage. A decay factor, learning rate, or mode-specific fallback selected after looking at confirmation outcomes would be test-set tuning. These choices must be frozen using training/calibration data only.

Multi-horizon coverage is another source of hidden width. The CF-RNN work calibrates joint coverage across a forecast trajectory under exchangeable sequence-level examples and uses a Bonferroni correction across horizons; its non-spacecraft experiments show that hitting joint coverage can require substantially wider intervals than methods that report only per-horizon coverage [[conformal-time-series-forecasting]]. A spacecraft team must decide whether 90–95% means per-step marginal coverage, joint coverage for every point in a warning window, or coverage of a summary such as maximum excursion. These are different targets. Reporting the easiest one while operationally acting on the hardest one is metric leakage by definition.

The implementation has the right starting controls—NaNs and missingness indicators are preserved, preprocessing is intended to be train-only, the split is chronological with a purge gap, and mode-conditional conformalization falls back explicitly for sparse modes—but it is not yet a shift-aware coverage experiment. The current conformal class groups only by mode: it has no missingness-burden or gap-length strata, recency weighting, effective-sample-size report, subgroup confidence interval, or abstention/width budget. The CSV runner also does not enforce event-ID grouping across every split boundary or a held-out spacecraft/mission partition. These are evaluation changes, not excuses to add a larger model.

## Why mode and missingness make the 90–95% target conditional

There are three different shifts that should not be collapsed into one “telemetry distribution.”

1. **Observable regime shift:** a pre-prediction mode, command phase, or mission phase changes the conditional distribution. Mode-conditional calibration can help if the mode is available before the forecast and if each calibration group has enough independent episodes.
2. **Missingness shift:** telemetry absence may indicate a communication outage, sensor fault, commanded mode, ground processing artifact, or ordinary random loss. Interpolating every gap before calibration can make the most operationally important cases look artificially easy. The missingness mask and gap length must be inputs or explicit abstention triggers; a long unknown block should not be silently imputed and treated as normal.
3. **Unobserved domain shift:** the held-out spacecraft or mission has a new sensor scale, command policy, mode vocabulary, or failure mechanism. Weighted conformal methods can help only when the new domain is sufficiently represented by the prespecified weighting/support model. No current source demonstrates 90–95% conditional interval coverage on an unseen spacecraft mission.

The usual exchangeability guarantee is therefore too weak for the requested subgroup claim, while full distribution-free conditional coverage is generally incompatible with informative, finite-width intervals when groups are sparse or the test distribution is unrestricted. The honest compromise is a hierarchy: guarantee or target marginal chronological coverage in a defined support region; report descriptive group coverage with confidence intervals; widen or abstain when support is inadequate; and treat held-out-mode/mission performance as a falsification test, not as a guarantee inferred from calibration.

## Falsifiable next experiment

Run a two-track experiment with the same frozen protocol.

**Track A — continuous forecast intervals.** Use a real, time-ordered stream with enough missingness and mode/phase context. Mars Express is a candidate for interval calibration and missingness stress testing; ESA's three mission files are preferable when their raw time ordering and usable context fields are available. Rotate the held-out mission where possible. Do not call this track anomaly-onset evidence unless an independent event label and forecast horizon are supplied.

**Track B — warning alerts.** On the same or a separate dataset, define anomaly episodes and a pre-event warning window from independent timestamps. Estimate alert probabilities or interval-exceedance scores from the forecast track, but score recall, precision, warning lead time, and false alarms per mission-day against event labels. If public labels are retrospective intervals only, label the result “anomaly detection” and stop short of a degradation/failure warning claim.

Freeze the following before touching confirmation data:

- chronological train/calibration/confirmation order;
- event-level separation, with no anomaly episode split across partitions;
- a purge gap of at least maximum feature lookback plus forecast horizon plus any alert aggregation window;
- train-only normalization, imputation rules, mode mapping, and feature selection;
- an explicit missingness mask, short-gap policy, long-gap abstention policy, and maximum tolerated missingness;
- a calibration-only choice among persistence/seasonal, linear or tree quantile, residual, CQR, EnbPI, and recency/mode-weighted conformal methods;
- a prespecified recency half-life or ACI/AgACI update-rate grid searched only on the calibration period;
- an alert threshold chosen only on calibration data under a stated alert budget;
- a completely untouched confirmation mission or future block, with no threshold, method, imputation, or subgroup redefinition after inspection.

The first model ladder should be deliberately compact: persistence and seasonal/statistical forecast; logistic/tree or quantile tree model on lag, phase, and missingness features; residual model with train-derived control limits; CQR; EnbPI; and one weighted/online conformal method. A sequence model is allowed only if it beats these baselines on the same frozen split and adds value on the untouched domain. Use command/mode-present, mode-permuted, mode-removed, missingness-mask-present, and missingness-shuffled ablations. A gain that disappears when post-event or policy-proxy features are removed is not transferable evidence.

Report, separately and with block or episode-bootstrap confidence intervals: per-horizon and joint interval coverage; coverage error; interval width and normalized width; coverage by mode, missingness burden, channel, horizon, and spacecraft; calibration curves for any alert probability; warning recall; precision/PR-AUC only as secondary summaries; false alarms per mission-day; alerts per independent event; time-to-warning; abstention rate; and the number of independent episodes supporting each subgroup. Overlapping windows are not independent observations. The confidence unit should be an episode, block, or spacecraft/mission split, not a row count.

## Defensible target ranges and stop rules

These are preregistered hypotheses for the next experiment, not achieved results:

- **Marginal chronological interval coverage:** 90–95% is scientifically attainable in an in-support, frozen domain for a well-calibrated method; require the lower confidence bound to meet the selected target rather than reporting a point estimate alone.
- **Joint multi-horizon coverage:** 90% may be attainable, but expect wider intervals than per-step coverage; 95% should be treated as a stress target unless the width budget remains useful.
- **Supported mode/missingness groups:** 90% is a reasonable aspirational target only for groups with prespecified minimum independent-episode support; otherwise report uncertainty and abstain/widen. A groupwise point estimate above 90% with a broad interval is not a pass. A useful exploratory band before the lower-bound requirement is met is roughly 85–95%, not a claim of conditional validity.
- **Unseen mode or spacecraft/mission:** no 90–95% promise is defensible before evaluation. Treat roughly 85–90% coverage with nonvacuous width as an exploratory success, not a guarantee, and require replication across rotations.
- **Operational usefulness:** require median and upper-quantile normalized interval width, abstention, and false-alarm burden to remain below a mission-approved budget fixed before confirmation. If 90–95% coverage is obtained only by intervals that trigger nearly continuously or cover the physical range, it is a statistical pass but an operational fail.

Stop or narrow the project if any of the following occurs: the event labels cannot distinguish pre-onset from retrospective anomaly time; confirmation coverage collapses on the first held-out mission or missingness regime; a valid coverage result requires confirmation-tuned imputation, mode definitions, or thresholds; calibration is supported by too few independent episodes; weighted/online methods oscillate or under-cover during the first unseen regime; or interval width/abstention exceeds the frozen alert budget. A failed held-out test is evidence against the broad claim, not a reason to add model complexity.

## Sources

1. [[adaptive-conformal-inference]] — Gibbs and Candès, *Adaptive Conformal Inference Under Distribution Shift*.
2. [[adaptive-conformal-predictions-for-time-series]] — Zaffran et al., *Adaptive Conformal Predictions for Time Series*.
3. [[conformal-prediction-beyond-exchangeability]] — Barber, Candès, Ramdas, and Tibshirani, *Conformal Prediction Beyond Exchangeability*.
4. [[conformal-prediction-interval-for-dynamic-time-series]] — Xu and Xie, *Conformal prediction interval for dynamic time-series* (EnbPI).
5. [[conformal-prediction-under-covariate-shift]] — Tibshirani et al., *Conformal Prediction Under Covariate Shift*.
6. [[arxiv190304684v2-mathst-15-apr-2020]] — Barber et al., *The limits of distribution-free conditional predictive inference*.
7. [[conformalized-quantile-regression]] — Romano, Patterson, and Candès, *Conformalized Quantile Regression*.
8. [[conformal-time-series-forecasting]] — Stankeviciute, Alaa, and van der Schaar, *Conformal Time-Series Forecasting*.
9. [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]] — Ruszczak et al., *The OPS-SAT benchmark for detecting anomalies in satellite telemetry*.
10. [[esa-anomaly-dataset-zenodo]] — ESA Anomaly Dataset, Zenodo record.
11. [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] — Petković et al., *Machine-learning ready data on the thermal power consumption of the Mars Express Spacecraft*.
12. [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] — Telemanom repository and dataset documentation.
13. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]] — *Unmasking overestimation: a re-evaluation of deep anomaly detection in spacecraft telemetry*.

## Committed position

**Verdict: proceed, but narrow the claim.** Use conformalization as an auditable calibration layer and compare CQR, EnbPI, and prespecified recency/mode-weighted ACI-style methods after simple residual baselines. A 90–95% marginal chronological coverage target is plausible in a supported domain; 90–95% useful groupwise coverage across unseen modes, missingness regimes, or missions is not currently supported by evidence and should not be promised. The likely trade is coverage versus interval width, abstention, and alert burden; adaptive online methods can improve long-run coverage after feedback but cannot certify the first unseen regime.

**Confidence:** high (about 0.88) that the broad conditional claim is too strong; moderate (about 0.72) that the proposed calibration ladder can yield useful marginal coverage on at least one real telemetry domain; low-to-moderate (about 0.45) that public data will support a robust mission-held-out warning result.

**Evidence that would change my mind:** a preregistered, chronological, event-separated, purged, mission-rotated study with enough independent episodes showing lower confidence bounds at or above 0.90 (or the preselected 0.95 target) for both marginal and supported-group coverage, while normalized width, abstention, and false alarms remain within a frozen operational budget, would justify a stronger claim. Conversely, systematic undercoverage on the first held-out mode/mission, vacuous intervals, or label provenance that cannot establish pre-onset warning would justify stopping the broad warning objective and retaining only a narrower within-domain forecasting result.
