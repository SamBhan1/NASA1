---
title: Interim report — prognostic labels vs retrospective anomaly labels
id: interim-report-prognostic-labels-vs-retrospective-anomaly-labels
tags:
- spacecraft-warning-improvement-1136e5
- locus-prognostic-labels-vs-retrospective-anomaly-labels
created: '2026-11-16T06:59:49.930615Z'
updated: '2026-11-16T07:11:58.546961Z'
status: evergreen
type: interim
deprecated: false
summary: Public spacecraft corpora provide retrospective anomaly intervals, not a
  general intervention-aware failure-onset label set; prognostic claims require a
  pre-registered proxy tied to independent mission-event timestamps.
---

# Interim report: prognostic-labels-vs-retrospective-anomaly-labels

**Locus question:** Do available public datasets contain time-stamped degradation or failure-onset labels that can identify a forecast interval, rather than only retrospective anomaly segments?
**Flavor:** convergent

## What the corpus already said

The width corpus already points to a sharp distinction between anomaly detection and anomaly-onset warning. OPS-SAT-AD provides expert-reviewed anomalous fragments, but its 2,123 selected segments are not intervention-linked prognostic episodes [[the-ops-sat-benchmark-for-detecting-anomalies-in]]. ESA-AD/ESA-ADB is the strongest public real-flight resource and includes time-ordered telemetry, mission context, and annotations from three missions, but the benchmark is still designed around retrospective anomaly detection rather than a published degradation trajectory or failure-time target [[research-article]] [[esa-anomaly-dataset-zenodo]]. Mars Express is a valuable long, timestamped, context-rich telemetry archive, yet it is explicitly an ML-ready operational/thermal dataset without anomaly or failure-onset labels [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]].

## What the new sources say

No additional source note could be fetched within this investigator turn: the four-source cap was reached operationally by the existing corpus, while attempts to fetch the primary repositories/Zenodo record were blocked by the local headless-browser permission failure or deduplicated because the URLs were already in the vault. I therefore treated the full bodies of the four primary/near-primary corpus notes above as the source set for this locus rather than inventing a new fetch count.

The ESA dataset repository describes ESA-AD as “real satellite telemetry from three ESA missions” with “curated anomaly annotations,” and links the data to Zenodo [[github-esaanomaly-dataset-esas-anomaly-dataset-of-real-satellite-telemetry-from]]. The Zenodo description likewise calls it a “large-scale, real-life satellite telemetry dataset with curated anomaly annotations” [[esa-anomaly-dataset-zenodo]]. Those words establish provenance and annotation effort, not a prognostic target: an anomaly interval can be time-stamped without identifying when degradation began, when a failure became inevitable, or when an operator first had actionable evidence.

The ESA-ADB paper makes the missing semantics explicit. It says spacecraft telemetry has “trends connected with the degradation of spacecraft components” and concept drift across modes and phases, but its public benchmark component is an anomaly dataset plus an anomaly-detection evaluation pipeline [[research-article]]. Its annotations are operator/engineer judgments of anomalous operation; the paper does not publish a per-event failure time, intervention time, censoring indicator, or a rule that maps an annotated interval to a forecast horizon. OPS-SAT-AD is even more plainly retrospective: engineers selected “interesting” telemetry fragments and experts annotated periods of nominal and anomalous operation, with anomalies comprising about 20% of the selected sample [[the-ops-sat-benchmark-for-detecting-anomalies-in]].

The nearest public counterexample is not a general prognostics corpus but a single case study. The DTG study defines an anomaly as a forecast residual crossing training-derived upper/lower control limits and states that the reference event time came from “mission operation records, including operator annotations and anomaly reports”; it reports an alarm on 09 May 2018 before an anomaly on 10 May 2018 [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]]. That is useful evidence that a forecast interval can be constructed when mission logs supply a confirmed event timestamp, but it is one documented anomaly in one subsystem, not a reusable public label schema or a demonstrated distribution of lead times.

## Evidence synthesis

The public-data landscape has three different label regimes that must not be collapsed. First, SMAP/MSL and OPS-SAT-AD provide segment- or point-level anomaly labels, often on selected fragments; these support detection metrics but not a causal onset target. Second, ESA-AD/ESA-ADB provides richer real-flight multivariate telemetry, mission phases, commands, and curated anomalies across three missions, but the published task remains “is this telemetry anomalous?” rather than “will a confirmed degradation/failure occur within H hours?” Third, Mars Express and NASA PDS-style archives provide long, chronological, physically documented telemetry and event/operation metadata but generally leave the researcher to construct labels. The latter can support a transparent pseudo-prognostic study, but only if the construction rule is declared as a research label and not presented as flight-confirmed failure onset.

The label-defining information needed for a true forecast interval is absent or incomplete in the public benchmarks: a confirmed event endpoint, the first time at which the event was operationally actionable, intervention/repair or recovery time, right-censoring for sequences that do not fail, and enough nominal exposure to estimate false alarms per mission-day. A retrospective anomaly interval can begin after the physical degradation has already become visible, and an operator annotation can be made after the fact. Training on the interval start as if it were a failure onset risks target leakage from post-event knowledge and can reward detection of the already-visible anomaly rather than useful warning.

The most defensible next experiment is therefore a two-track design. Track A should use ESA-AD/OPS-SAT-AD only for leakage-resistant retrospective anomaly detection, with chronological/event-separated splits and explicit reporting that the target is anomaly-segment detection. Track B should use a long chronological archive such as Mars Express, or a restricted mission-log/telemetry pairing if the project has access, to define an *operational proxy* event: for example, the first timestamp in a pre-registered, expert-reviewed interval before a confirmed mission-log event. The proxy must include a fixed forecast horizon, right-censored nominal windows, and a frozen confirmation set. A one-day lead-time result from one DTG case cannot justify a 90–95% warning claim; sources in this corpus do not quantify a general attainable lead-time or onset-label accuracy threshold.

## Committed position

The evidence adds up to a clear “no” for the strong version of the question: available public spacecraft datasets do not presently provide a broad, reusable, intervention-aware set of degradation/failure-onset labels sufficient to validate 90–95% forecast-interval coverage or warning recall across spacecraft and missions. They do provide enough timestamped telemetry and retrospective anomaly annotations to build a rigorous detection benchmark, and a small number of mission-log case studies show how a forecast interval can be defined locally. The project should therefore proceed only by narrowing its claim: treat public anomaly labels as retrospective detection targets, construct any prognostic label as a pre-registered operational proxy tied to an independently timestamped event, and refuse cross-mission early-warning claims until a frozen mission/domain with confirmed event times exists.

- **Position:** Public spacecraft telemetry corpora support retrospective anomaly detection, not general prognostic onset forecasting; a forecast claim requires independently timestamped mission events and a declared proxy-label protocol.
- **Confidence:** high (>80% certain given available evidence)
- **Boundary conditions:** This applies to openly downloadable NASA/ESA spacecraft telemetry benchmarks and archives reviewed here. A restricted flight-operations corpus with anomaly reports, recovery/intervention logs, and censored nominal periods could support true prognostic labels; the public sources do not establish that resource.
- **What would change this position:** A public multi-mission release with synchronized telemetry, confirmed event/onset timestamps, intervention or recovery records, right-censoring, and a documented labeling protocol would justify upgrading the task from retrospective detection to prognostic forecasting.
- **Evidence weight:** 4 primary/near-primary public dataset or study notes support the position; 1 single-anomaly DTG case demonstrates local feasibility but not general validity; no source supplies a cross-mission, intervention-aware prognostic benchmark.

## Open questions

- Whether ESA or NASA mission-control archives contain unpublished anomaly reports that can be legally synchronized with ESA-AD or Mars Express telemetry.
- Whether the ESA-AD annotation files expose exact interval endpoints, annotator agreement, and any relation to operator actions beyond the published benchmark description.
- How many confirmed events and censored nominal windows are needed to estimate recall and forecast-interval coverage with useful confidence intervals at mission-day alert budgets.
- Whether a pre-registered proxy based on persistent threshold/rate-of-change excursions can be validated against independent mission logs without encoding post-event operator response.

## Sources

1. [[the-ops-sat-benchmark-for-detecting-anomalies-in]] — The OPS-SAT benchmark for detecting anomalies in satellite telemetry.
2. [[research-article]] — European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry.
3. [[esa-anomaly-dataset-zenodo]] — ESA Anomaly Dataset, Zenodo record.
4. [[github-esaanomaly-dataset-esas-anomaly-dataset-of-real-satellite-telemetry-from]] — ESA anomaly-dataset repository.
5. [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] — Machine-learning ready data on the thermal power consumption of the Mars Express Spacecraft.
6. [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]] — Satellite Anomaly Prediction Using Time-Series Analysis of Telemetry Data.
