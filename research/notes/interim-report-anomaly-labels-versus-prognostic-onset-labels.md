---
title: Interim report — anomaly labels versus prognostic onset labels
id: interim-report-anomaly-labels-versus-prognostic-onset-labels
tags:
- spacecraft-warning-improvement-1136e5
- locus-anomaly-labels-versus-prognostic-onset-labels
created: '2026-11-16T07:12:27.238052Z'
updated: '2026-11-16T07:14:11.012129Z'
status: evergreen
type: interim
deprecated: false
summary: Public spacecraft corpora support retrospective anomaly detection and operational
  proxies, but not a general intervention-aware prognostic onset benchmark; true warning
  claims require independent event, censoring, and horizon labels.
---

# Interim report: anomaly-labels-versus-prognostic-onset-labels

**Locus question:** Do public datasets contain degradation or failure-onset labels and forecast horizons rather than only retrospective anomaly segments?
**Flavor:** synthesis

## What the corpus already said

The width corpus establishes a recurring distinction between anomaly detection and prognostic warning. OPS-SAT-AD is a real-flight, expert-curated benchmark, but it contains 2,123 selected short fragments from nine channels, with anomalous fragments deliberately overrepresented at about 20%; the paper describes operator notification-worthy nominal/anomalous segments, not intervention-linked degradation episodes [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]]. ESA-AD/ESA-ADB is richer and chronological, with telemetry from three ESA missions, mission context, telecommands, and expert annotations, but the published task remains anomaly detection [[research-article]]. Mars Express supplies long, timestamped, context-rich telemetry and operation-plan features without a published failure-onset label [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]]. The Telemanom SMAP/MSL collections are useful anomaly-detection artifacts, not a public run-to-failure or action-time corpus [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]].

## What the new sources say

The official ESA-AD Zenodo record calls the release the first large-scale real-life satellite telemetry dataset with “curated anomaly annotations” from three ESA missions [[esa-anomaly-dataset-zenodo-2]]. That strengthens provenance and reproducibility, but the record describes the dataset and files rather than a prognostic label schema: it supplies no published field for first degradation time, confirmed failure time, intervention/recovery, right-censoring, or an allowed warning horizon. The wording supports a benchmark for locating annotated anomalous behavior; it does not convert an annotated interval into a forecast target.

The official Mars Express Figshare collection describes six telemetry datasets spanning four Martian years and six resolutions from one to 60 minutes, with context data and thermal power measurements [[collection-machine-learning-ready-data-on-the-thermal-power-consumption-of-the-m]]. It explicitly positions the collection for regression, data streams, anomaly detection, clustering, and health monitoring. That makes it a strong chronological substrate for constructing a transparent proxy experiment, but the collection metadata exposes no confirmed degradation/failure endpoint or intervention record. “Health monitoring” is therefore a possible use, not evidence that prognostic labels are included.

The closest positive example is a single case study rather than a reusable corpus. The DTG study states that its reference anomaly time came from mission-operation records, operator annotations, and official anomaly reports, and reports an alarm on 9 May 2018 before an event on 10 May 2018 [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]]. The same study uses an 80:20 split, a one-day forecast horizon, and residual control limits; it does not report a population of independently timestamped events, censoring, false alarms per mission-day, or held-out spacecraft performance. It demonstrates that a forecast interval can be defined when operations records exist, not that public benchmarks generally contain such labels.

## Evidence synthesis

Three label regimes must not be collapsed. A retrospective anomaly label marks a segment that experts judged unusual or operationally noteworthy. An event label groups one or more such segments and can separate anomalies from rare-but-planned behavior. A prognostic label additionally requires an independently defined event time, a prediction-time information boundary, a forecast horizon, and nominal sequences that did not experience the event. Only the third regime supports a claim such as “warning within H hours/days.” ESA-ADB is valuable because it distinguishes anomalies, rare nominal events, and communication gaps and records 844 annotated events across two benchmarked missions, but that structure still describes anomaly-monitoring events rather than confirmed degradation onset.

The missing fields are operational, not merely machine-learning details: the first time a failure became actionable, an endpoint or intervention/recovery time, a rule for cases that never fail, and enough exposure to estimate false alarms over mission time. An interval annotated after operators recognized an anomaly can start after the physical degradation was already visible. Treating that interval start as the target onset rewards retrospective detection and can leak post-event knowledge into the label. The OPS-SAT selection process is especially important here: engineers chose “interesting” fragments for anomaly detection, so the public sample is not an unbiased sequence of mission days from which event incidence or lead-time distributions can be estimated.

The scientifically defensible next experiment is two-track. Track A should remain explicitly retrospective: evaluate detection of anomaly/event segments on ESA-AD and OPS-SAT-AD with chronological, event-separated, purged splits and report event recall, channel/subsystem localization, alert precision, and alert burden. Track B should be called an operational-proxy prognostic study unless a restricted mission archive supplies confirmed event and intervention times. On a long archive such as Mars Express, pre-register an event-construction rule and a forecast interval before fitting any model; if an independent mission-log timestamp is available, define positives relative to that timestamp, include right-censored nominal windows, and freeze confirmation data. The horizon should be chosen from the mission’s operational response requirement and fixed before model selection; the sources do not justify selecting a universal one-day horizon or promising 90–95% recall.

For this locus, the strongest attainable claim is therefore conditional: 90–95% marginal interval coverage may be a calibration target for a fixed, clearly defined forecast problem, but 90–95% warning recall or precision cannot be inferred from retrospective anomaly labels. A single one-day warning and high benchmark F-scores are smoke-test or task-scoped evidence until the label protocol establishes what event is being forecast, when it becomes actionable, what counts as a miss, and how non-events are censored.

## Open questions

- Whether ESA-AD annotation files expose interval endpoints, annotator agreement, event-class semantics, or any link to operator actions beyond the paper and Zenodo metadata.
- Whether a legally shareable NASA, ESA, JPL, or CNES archive pairs raw telemetry with anomaly reports, intervention/recovery times, and censored nominal operation.
- How many independently confirmed events are available for each subsystem and horizon; without that count, 90–95% recall/coverage intervals will be too wide to support a strong claim.
- Whether the project can obtain an operations-approved event timestamp for a Mars Express or other public mission record without using the future response or post-event annotation to define the predictor.

## Sources

1. [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific]] — The OPS-SAT benchmark for detecting anomalies in satellite telemetry.
2. [[research-article]] — European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry.
3. [[esa-anomaly-dataset-zenodo-2]] — ESA Anomaly Dataset, official Zenodo record.
4. [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] — Machine-learning ready data on the thermal power consumption of the Mars Express Spacecraft.
5. [[collection-machine-learning-ready-data-on-the-thermal-power-consumption-of-the-m]] — Official Mars Express Figshare collection.
6. [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] — Telemanom repository and SMAP/MSL anomaly data.
7. [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]] — Satellite Anomaly Prediction Using Time-Series Analysis of Telemetry Data.

## Committed position

The evidence supports a clear narrowing, not a broad prognostic claim: public spacecraft telemetry resources are presently strong enough for leakage-resistant retrospective anomaly/event detection and for constructing a transparent operational-proxy study, but they do not provide a general, intervention-aware, multi-mission onset-label benchmark from which 90–95% forecast-interval coverage or warning recall can be defended. The load-bearing reason is that the releases expose expert anomaly annotations and chronological telemetry, while the independent event, actionable-onset, intervention/recovery, and censoring fields required to define a forecast horizon are absent or undocumented. The project should proceed only with the two-track design and should not upgrade a proxy label to “failure onset” until a frozen mission-log-linked confirmation set exists.

- **Position:** Public spacecraft datasets support retrospective detection, not general prognostic onset forecasting; any prognostic result must be labeled an operational proxy unless independent event and censoring records are available.
- **Confidence:** high (>80% certain given available evidence)
- **Boundary conditions:** This applies to the openly downloadable NASA/ESA spacecraft telemetry and benchmark resources reviewed here. A restricted flight-operations corpus with synchronized anomaly reports, actionable-onset definitions, intervention/recovery times, and censored nominal periods could support a stronger prognostic claim.
- **What would change this position:** A public multi-mission release—or a permitted project dataset—with independently timestamped event onset/confirmation, intervention or recovery, right-censored non-events, and a pre-specified horizon would justify evaluating true prognostic warning and revising the label verdict.
- **Evidence weight:** Four public dataset/benchmark sources support the narrowing; one mission-log-linked DTG case demonstrates local feasibility but only one event; no reviewed source supplies a cross-mission, intervention-aware prognostic benchmark.
