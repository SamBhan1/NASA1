---
title: Interim report — benchmark-validity-and-cross-mission-transfer
id: interim-report-benchmark-validity-and-cross-mission-transfer
tags:
- spacecraft-warning-improvement-1136e5
- locus-benchmark-validity-and-cross-mission-transfer
created: '2026-11-16T06:59:49.361202Z'
updated: '2026-11-16T07:11:58.540904Z'
status: evergreen
type: interim
deprecated: false
summary: Public telemetry supports reproducible within-benchmark testing, but only
  ESA-ADB can currently support a mission-rotation experiment; published scores do
  not establish cross-mission warning robustness.
---

# Interim report: benchmark-validity-and-cross-mission-transfer

**Locus question:** Which public real-flight telemetry resources support a genuinely held-out spacecraft or mission test, and which only support within-benchmark reproducibility?
**Flavor:** dialectical

## What the corpus already said

The width corpus already identified a real-data positive case and a validity problem. ESA-ADB/ESA-AD contains expert-annotated telemetry from three ESA missions, but only two enter the benchmark, with mission semantics anonymized and no published leave-one-mission-out calibration result [[research-article]]. OPS-SAT-AD is carefully annotated real flight data, but its 2,123 short fragments are selected from one CubeSat and split by stratified random sampling [[the-ops-sat-benchmark-for-detecting-anomalies-in]]. The corpus also warned that NASA SMAP/MSL fragments, Mars Express, and WebTCAD are not interchangeable evidence: the first pair have anomaly labels but problematic benchmark construction, while the latter resources lack anomaly-event labels [[the-ops-sat-benchmark-for-detecting-anomalies-in]] [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]].

## What the new sources say

No additional URL was successfully fetched in this depth pass. The CLI rejected the canonical Zenodo and GitHub URLs as already present in the vault, while the local browser-backed fetch lane failed with a permission error and the builtin lane encountered refused connections. I therefore do not count any new fetches; the evidence below is from full-text vault records, re-read for this locus rather than inferred from summaries.

The OPS-SAT paper is a strong reproducibility artifact but a weak transfer artifact. It states that the benchmark uses “2,123 short single-channel satellite telemetry fragments” from “9 telemetry channels,” with “1494” training and “529” test segments, and that the split is stratified random sampling. The data are genuinely flight-derived and the labels were produced by ESA operations engineers, curated by ML experts, and reviewed again by operations engineers. But the paper also says the fragments were recommended by operations engineers as the most “interesting” samples, and that anomalous fragments comprise 20% of the dataset. That is a selection-enriched, single-spacecraft classification benchmark, not a mission-prevalence warning stream. Its published FCNN result (precision 0.963, recall 0.929) is therefore evidence of separability under this benchmark protocol, not evidence that either metric will survive a chronological or spacecraft-held-out test [[the-ops-sat-benchmark-for-detecting-anomalies-in]].

ESA-ADB is materially stronger for transfer experiments because ESA-AD contains three missions and very long, irregular telemetry records. The primary paper reports 76 channels for Mission1 and 100 for Mission2, more than 700 million points per mission, 844 annotated events across the two benchmarked missions, and anomaly point densities of 1.80% and 0.58%. It explicitly documents concept drift across operating modes and mission phases, missing/idle segments, varying sampling rates, categorical flags, counters, and binary telecommands. However, Mission3 is excluded from ESA-ADB because it has few/trivial anomalies and many communication gaps; the benchmark thus does not publish a clean, representative third-mission test. The anonymization also prevents physics-informed matching of channel names and telecommands. These facts make ESA-ADB excellent for a *new* leave-one-mission-out experiment if Mission3 or an unreleased holdout can be obtained, but they do not turn the paper’s within-mission baselines into cross-mission evidence [[research-article]].

The NASA-derived alternatives have different limitations. Telemanom’s public repository provides SMAP and MSL telemetry with commands and anomaly annotations, which is useful for reproducing a historical baseline and for testing whether a pipeline leaks across fragments. But the OPS-SAT paper summarizes the community’s objections: the collections are short fragments with unrealistic anomaly density, trivial or mislabeled anomalies, distribution shifts, and weak command-channel correspondence [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]. Mars Express is a well-documented real mission dataset, but its published thermal-power resource is a physical telemetry archive, not an expert-labeled anomaly-onset corpus; PDS records likewise supply time ordering, units, calibration and metadata without synchronized subsystem-fault endpoints or intervention labels [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] [[pds-data-set-information]]. A NASA archive can therefore support domain-shift or unlabeled false-alarm studies, but not supervised warning recall unless labels are independently constructed and frozen.

Finally, the independent spacecraft re-evaluation is a warning against treating a held-out *fragment* as a held-out *domain*. It notes that common point-adjustment scoring can inflate event detection and that grid-searching thresholds on test labels creates leakage; its Sentinel-1 case has only seven reaction-wheel anomalies, each surrounded by seven-day windows, so even a real spacecraft study is not automatically a robust multi-mission sample [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]].

## Evidence synthesis

The resources fall into three tiers. First, OPS-SAT-AD supports within-spacecraft reproducibility: expert labels, raw fragments, code, and fixed train/test membership are unusually valuable, but the random split, selected fragments, 20% anomaly prevalence, and lack of a mission-day alert budget make it unsuitable for a held-out robustness claim. Second, ESA-ADB/ESA-AD supports the *construction* of a held-out mission test because it contains multiple missions and long timelines; nevertheless, the published benchmark itself evaluates Mission1 and Mission2 rather than reporting a genuinely untouched mission, and Mission3’s exclusion is informative censoring rather than a free test set. Third, Mars Express, NASA PDS, and Telemanom support archive, preprocessing, or historical-baseline work, but they do not jointly supply the intervention-aware onset labels and comparable semantics needed for a supervised cross-mission forecast claim.

The central dialectic is therefore not “public versus private data.” It is whether the unit of independence is a fragment, an event, a channel, a spacecraft, or a mission. The positive case is that ESA-ADB contains enough scale and mission separation to make a credible experiment feasible. The negative case is that current published scores mostly use selected segments or within-resource splits, and the very properties needed for transfer—physical meaning, command semantics, mode definitions, and comparable labels—are anonymized, absent, or not aligned. A result on OPS-SAT or NASA SMAP/MSL can be reproducible without being transportable.

The next experiment should freeze a *domain-level* protocol before model selection: train on one ESA mission, calibrate on a later non-overlapping block of that mission, and test once on the other mission; rotate the role of each available mission, preserving event separation and a purge at least as long as the forecast horizon plus maximum feature window. Report mission-level and event-level recall, precision, false alarms per mission-day, calibration error/Brier score, warning lead-time coverage, and subgroup results by mode and missingness. If the third ESA mission is excluded for low anomaly count, retain it as an explicitly descriptive stress test—not as a statistically powered confirmation set—and state the minimum number of independent events required before making a 90–95% claim. Do not combine OPS-SAT’s selected-fragment test with ESA-ADB’s mission test into one headline score.

## Implication for the spacecraft_warning implementation

The current runner is evaluation-safe within one `asset_id`/`channel_id` stream, but its own limitation is decisive for this locus: `chronological_split` is per stream and `run_csv_benchmark` has no mission-level grouping, event-group manifest, or calendar-exposure calculation. A real ESA-ADB adapter must therefore add immutable `mission_id`, `event_id`, mode/phase, and source-release/checksum fields; build windows after grouping all channels belonging to an event; and split whole missions before fitting preprocessing, models, or calibration. Its confirmation driver should train on one mission, calibrate only on a later purged block from that training mission, and evaluate once on the other mission, with the roles rotated in a pre-registered manifest. False alarms must be computed from timestamped monitored exposure with an explicit gap and cooldown policy, not from row counts. OPS-SAT can exercise the adapter and missingness logic, but if its original chronology cannot be reconstructed it must not be promoted to the confirmation domain.

## Open questions

- Can ESA-AD Mission3 or another ESA/NASA mission be released with timestamps and label provenance sufficient for a frozen domain holdout?
- Are the command streams available before the prediction timestamp, or do they include operator responses and post-event actions?
- What is the number of independent onset events per mission after purging overlapping windows and excluding selected fragments?
- Can mission-day exposure, telemetry gaps, and alert cooldown rules be reconstructed for OPS-SAT and ESA-ADB?
- Are there compatible physical-unit channels across any two missions, or must transfer be evaluated in anonymized rank/shape space?

## Sources

1. [[research-article]] — European Space Agency Benchmark for Anomaly Detection in Satellite Telemetry.
2. [[the-ops-sat-benchmark-for-detecting-anomalies-in]] — The OPS-SAT benchmark for detecting anomalies in satellite telemetry.
3. [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] — Telemanom repository and SMAP/MSL data description.
4. [[machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express]] — Mars Express thermal-power telemetry dataset.
5. [[pds-data-set-information]] — NASA Planetary Data System dataset information.
6. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]] — Independent re-evaluation of spacecraft anomaly detection.

## Committed position

The project should proceed only with a narrowed claim: public telemetry currently supports rigorous within-benchmark reproducibility and a feasible ESA-ADB mission-rotation experiment, but it does not support promising 90–95% held-out spacecraft/mission robustness from OPS-SAT, SMAP/MSL, Mars Express, or the published ESA-ADB scores alone. The load-bearing reason is that the available resources do not simultaneously provide an untouched domain, representative rare-event prevalence, and comparable onset labels/operational semantics; until a frozen mission-level test supplies those three, any cross-mission performance target is a hypothesis, not evidence. **Position:** treat ESA-ADB as the primary candidate for a pre-registered leave-one-mission-out test, OPS-SAT as within-spacecraft reproducibility only, and NASA/Mars Express archives as unlabeled stress-test resources. **Confidence:** high (>80% certain given available evidence). **Boundary conditions:** this applies to supervised anomaly-onset warning and calibrated alert claims; it does not rule out transfer for unsupervised representation learning or physics-based channels with validated semantic alignment. **What would change this position:** a public, timestamped, expert-labeled third mission or independent spacecraft with enough non-overlapping onset events, prediction-time commands, and mission-day exposure to support a frozen domain test could justify a cross-mission claim. **Evidence weight:** 2 primary ESA benchmark papers and 1 independent re-evaluation support the limitation; 1 real-flight OPS-SAT benchmark supports reproducibility but not transfer; NASA/PDS/Mars Express resources support archive quality or baseline construction without labeled warning endpoints.
