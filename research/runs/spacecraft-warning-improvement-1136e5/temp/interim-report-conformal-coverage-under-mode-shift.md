# Interim report: conformal-coverage-under-mode-shift

**Locus question:** Can conformal or dependence-aware forecast intervals retain 90–95% useful coverage, including by mode and missingness regime, without becoming operationally too wide under spacecraft telemetry shift?
**Flavor:** dialectical

## What the corpus already said

The corpus separates a promising calibration idea from an unproven spacecraft claim. Nonexchangeable conformal methods address drift by weighted residual quantiles, while dynamic-time-series conformal prediction gives approximate marginal coverage under dependence [[conformal-prediction-beyond-exchangeability]] [[conformal-prediction-interval-for-dynamic-time-series]]. But the flight corpus contains gaps, changing sampling frequencies, artifacts, and regime variation; OPS-SAT's 2,123 short fragments use a stratified random split, not chronological or held-out-mission confirmation [[the-ops-sat-benchmark-for-detecting-anomalies-in]] [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]]. The existing interim note therefore correctly treated 90–95% as a frozen-test hypothesis, not an achieved result [[interim-report-conformal-coverage-under-mode-shift]].

## What the new sources say

No additional source note was successfully created. I attempted five primary-method fetches (adaptive/weighted conformal inference, conformalized quantile regression, dynamic time-series conformal prediction, and two methodological expositions) within the seven-source budget. The installed fetch provider failed in its browser/PDF lane, including a permission failure when launching its browser subprocess; I do not count those URLs as evidence. I consequently re-read and used the full-text vault notes already attached to this locus rather than presenting failed fetches as sources.

Barber, Candès, Ramdas, and Tibshirani provide the key theoretical qualification. Standard conformal validity relies on exchangeability; under drift, observations are not exchangeable. Their weighted procedure can bound the coverage gap using a weighted sum of total-variation distances between the calibration/test sequence and swapped sequences. This is a defensible reason to test recency weighting or predeclared regime conditioning, not a universal guarantee: the weights must be fixed in advance and the shift bound must be plausibly small [[conformal-prediction-beyond-exchangeability]]. The paper's electricity example demonstrates that ordinary conformal coverage can fall far below a nominal 90% target during a drift segment, while the weighted method restores approximately target coverage; it does not establish conditional spacecraft coverage or a fixed interval-width budget.

The dynamic-time-series source gives a second, complementary basis for experimentation. EnbPI-like procedures are described as providing “finite-sample, approximately valid marginal coverage” for time series with strongly mixing errors, without requiring i.i.d. exchangeability [[conformal-prediction-interval-for-dynamic-time-series]]. “Approximately valid” and “marginal” are decisive qualifiers. A spacecraft mode transition, a missing-data block, or an anomaly-onset episode can violate the local dependence/stability assumptions exactly where a warning system matters. The proper comparison is therefore not nominal coverage alone, but coverage, width, and calibration error by prespecified regime and forecast horizon.

The OPS-SAT evidence makes the operational risk concrete. The benchmark reports real telemetry with many gaps and artifacts, sampling-frequency changes, amplitude variation, and anomaly fragments comprising roughly 20% of the selected data; it includes missing-data features and expert-reviewed anomaly segments [[the-ops-sat-benchmark-for-detecting-anomalies-in]] [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]]. Its random stratified 1,494/529 train/test split supports reproducibility, but it cannot answer whether an interval calibrated on one time/mode distribution covers a future mode or spacecraft. The benchmark's own limitations around fragment construction, anomaly density, labels, and distribution shift mean that a high anomaly score cannot be converted into a conditional 90–95% early-warning claim.

Mars Express is useful for a separate stress test, not as anomaly-warning ground truth. Its public thermal-power data document communication-driven missing values and recommend a time-based split corresponding to two Martian years for training and one for testing [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]]. That supports interval-coverage experiments under temporal drift and missingness, but the resource supplies predictive targets rather than independent failure-onset labels. It therefore cannot validate warning recall near an operational anomaly.

## Evidence synthesis

### Position A: dependence-aware conformalization can preserve useful marginal coverage

This side has the stronger methodological case. Weighted nonexchangeable conformal methods explicitly quantify why stale calibration fails and offer a prespecified response to drift; dependence-aware dynamic-series methods match the temporal structure better than i.i.d. split conformal. Both support a falsifiable 90% or 95% marginal-coverage experiment on a chronological confirmation block. Quantile or residual scores should be trained only on the training period, calibrated on a disjoint chronological block, and frozen before confirmation. A recency factor, regime partition, or recalibration cadence must be selected on calibration data only.

### Position B: conditional coverage under mode shift may require an unusably wide interval

This side has the stronger spacecraft-specific case. There is no public evidence here that conformal intervals achieve 90–95% coverage simultaneously across unseen modes, missingness regimes, horizons, and anomaly-onset neighborhoods. Conditioning on mode and missingness reduces effective calibration sample size; purging overlapping windows reduces it further. If the residual distribution shifts, coverage can be repaired only by widening intervals, accepting undercoverage, or restricting the claim to a domain represented in calibration. A single marginal number can conceal a high-risk subgroup failure. The re-evaluation source's warning about benchmark optimism reinforces that coverage and width must be measured after leakage-resistant chronological/event-separated splitting, not inferred from random fragments [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecra-2]].

The apparent disagreement is therefore mostly about the estimand. Conformal methods can target 90–95% marginal chronological coverage under explicit local-dependence assumptions; they do not promise 90–95% conditional coverage on an unseen mode. “Useful” must include a width or alert-budget constraint, and the warning task's onset labels must not be conflated with continuous forecast-interval coverage.

The next experiment should use one real, time-ordered telemetry resource with known missingness and, if available, mode labels. Freeze a persistence/statistical residual baseline, a quantile-regression interval, ordinary split conformal, recency-weighted conformal, and an EnbPI-like sequential method. Fit preprocessing and models on train only; calibrate on a later block; purge at least the maximum lookback plus forecast horizon around split boundaries; select decay, score, and any width/alert policy only on calibration; then evaluate once on frozen confirmation data. Predeclare 90% and 95% marginal targets, horizon-specific coverage, mean and 90th-percentile normalized width, interval score, and missingness-conditioned coverage. Report Wilson or exact binomial intervals for independent events, block/bootstrap intervals for dependent residuals, and effective sample sizes for every subgroup.

The acceptance rule should be explicit: a candidate may claim marginal 90% coverage only if the frozen confirmation lower confidence bound clears 0.90; a 95% claim requires the analogous 0.95 bound. Report mode, missingness quartile, channel, horizon, and spacecraft strata descriptively, with a prespecified floor such as 85% for any safety-relevant represented subgroup, but do not call a small subgroup a guarantee. Reject a method if it meets coverage only by exceeding the mission's predeclared normalized-width or alert-budget limit, or if the held-out mode is materially undercovered. Do not retune on confirmation. If no public dataset supplies enough independent mode episodes, narrow the claim to marginal within-domain forecasting and stop short of anomaly-onset coverage.

## Committed position

The evidence supports conformalized or dependence-aware intervals as the next calibration layer, but the burden of proof is decisively against claiming 90–95% useful conditional coverage under unseen spacecraft modes or missingness shift: the only defensible near-term target is marginal chronological coverage on a frozen domain, paired with an explicit width budget and subgroup diagnostics. The load-bearing reason is that the strongest methods provide approximate or shift-robust marginal guarantees whose assumptions and effective sample size degrade exactly at mode transitions and missing blocks, while the available spacecraft benchmarks do not provide a held-out confirmation setting to establish otherwise.

- **Position:** Proceed with dependence-aware conformal calibration for marginal coverage; do not promise 90–95% conditional cross-mode/cross-mission coverage without frozen evidence and acceptable width.
- **Confidence:** high (about 85% for this methodological verdict); low-to-medium for any spacecraft-specific numeric width or subgroup floor because public anomaly-onset labels and independent mode counts are insufficient.
- **Boundary conditions:** This applies to research-only telemetry forecasting with prediction-time-known context, a calibration period containing the relevant local regimes, and a frozen chronological confirmation period. It does not extend to a new spacecraft, severe change point, unrepresented missingness block, or sparse subgroup.
- **What would change this position:** A preregistered multi-spacecraft evaluation with enough independent mode/missingness episodes showing lower confidence bounds at or above 0.90 while normalized width remains inside the mission budget would justify the stronger claim. Severe undercoverage on a frozen held-out domain despite prespecified recency/regime methods would justify abandoning conformal calibration for that domain.
- **Evidence weight:** Two primary methodological sources support dependence-aware or nonexchangeable marginal calibration; two real-spacecraft benchmark/data sources establish gaps and split limitations; one independent re-evaluation source supports leakage/benchmark caution. No source establishes 90–95% conditional spacecraft coverage.

## Open questions

- What forecast horizon, channel normalization, and operational width/alert budget does `spacecraft_warning` define?
- How many independent episodes remain per mode and missingness regime after purging overlapping windows?
- Can a public archive expose synchronized, prediction-time mode/command metadata and a genuinely untouched spacecraft or mission?
- Are interval-coverage labels and anomaly-onset warning labels being evaluated separately?
- Can rolling calibration, decay, and retraining cadence be preregistered without using confirmation outcomes?

## Sources

1. [[conformal-prediction-beyond-exchangeability]] — Barber, Candès, Ramdas, and Tibshirani.
2. [[conformal-prediction-interval-for-dynamic-time-series]] — Xu and Xie, dynamic time-series conformal prediction.
3. [[the-ops-sat-benchmark-for-detecting-anomalies-in]] — OPS-SAT benchmark corpus note.
4. [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]] — OPS-SAT full-text source.
5. [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] — Mars Express thermal-power data.
6. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecra-2]] — Herrmann et al., independent re-evaluation.

