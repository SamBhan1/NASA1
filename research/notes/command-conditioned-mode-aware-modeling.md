---
title: Command-conditioned mode-aware modeling
id: command-conditioned-mode-aware-modeling
tags:
- nasa-telemetry-ml-6cb84e
- locus-command-mode
created: '2026-11-16T04:18:35.833616Z'
updated: '2026-11-16T04:31:04.159179Z'
status: evergreen
type: interim
deprecated: false
summary: 'Narrow GO: commands and modes likely add signal, but only under leakage-safe
  held-out-domain tests.'
---

# Command-conditioned, mode-aware signal beyond telemetry-only baselines

## Scope and decision criterion

This locus asks whether command and operating-mode context improves early-warning prediction after a fair telemetry-only baseline, or whether apparent gains are mostly mission-specific confounding, label leakage, or a proxy for the same state already present in telemetry. The relevant claim is predictive, not causal: context is useful only if it improves event-level, chronological warning metrics and remains useful when the operating mode or spacecraft is held out.

## Evidence

1. The original Telemanom artifact is direct evidence that command context can be operationally relevant. Its LSTM inputs use prior telemetry together with one-hot encoded information about commands sent or received by spacecraft modules in a time window; the stated motivation is to learn normal behavior conditional on commands. This is stronger than a generic anomaly-detector claim because it explicitly models commanded context. However, the released SMAP/MSL data anonymize time, channel identity, and command timing/nature, so the artifact demonstrates feasibility of command-conditioned modeling, not that commands add transportable signal. [github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]

2. NASA's fault-detection guidance supports the engineering premise for mode/context variables. It says detection thresholds are expected to depend on the current system state, and lists checking a telemetry value against the expected state based on a commanded state (for example, verifying a valve position after an open command). It also says detection and response can change with mission phase and system state, and that enable/disable, trigger, and persistence parameters should be commandable and telemetered. Thus, a telemetry-only model that ignores commanded state is structurally misspecified for some faults; the expected value of a reading is conditional on what the spacecraft was told to do. [fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]

3. The same guidance supplies the principal confounder: commands alter both spacecraft state and the data-collection/evaluation process. A command may intentionally create a transient, change thresholds, enable a detector, or initiate a time-critical activity. A model can therefore obtain apparent predictive power by recognizing a command-associated routine or by learning the operator's response policy rather than a precursor to degradation. The document's emphasis on mission phase, system state, persistence, and operator-modifiable response tables implies that mode labels must be time-aligned and treated as information available at the prediction timestamp, not as retrospective annotations. [fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]

4. The OPS-SAT benchmark is useful counterevidence to a broad claim that mode-aware modeling is already validated. Its public OPSSAT-AD release contains 2,123 single-channel fragments from nine channels with expert-curated labels, variable lengths, missing readouts, sampling-frequency changes, and amplitude variation. But its prescribed train/test split is stratified random sampling of fragments (1,494/529), and the benchmark is fragment-level anomaly classification with handcrafted duration/gap features. The release does not provide a comparable command stream or a mission-held-out mode-transfer protocol. It can test robust telemetry baselines, but it cannot by itself identify incremental command signal or prove early warning. [the-ops-sat-benchmark-for-detecting-anomalies-in]

5. The newer ESA anomaly-dataset records establish better multi-mission data availability, but the available corpus description still centers on curated anomaly annotations from three ESA missions and anomaly-detection benchmarking. The repository/Zenodo notes do not establish that synchronized command logs, mode labels, command availability latency, or degradation horizons are public. Consequently, “mode-aware” may need to mean inferred mode from telemetry or mission metadata rather than actual command conditioning, unless the raw package and documentation prove otherwise. The dataset is a promising held-out-mission testbed, not evidence that command variables are available or valid. [github-esaanomaly-dataset-esas-anomaly-dataset-of-real-satellite-telemetry-from; esa-anomaly-dataset-zenodo]

6. The spacecraft anomaly re-evaluation literature strengthens the leakage warning. The re-evaluation note reports that common spacecraft telemetry anomaly results are sensitive to split construction and that more realistic evaluation reduces overestimated performance. Telemanom's repository also states that values were pre-scaled using the min/max in the test set, which is an explicit preprocessing concern for any strict temporal or deployment evaluation. If command-conditioned models are compared against telemetry-only models without fitting scaling, imputation, mode encoding, and command alignment inside each training fold, the incremental signal is not identifiable. [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft; github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]

## Counterevidence and competing explanations

- Commands may add no information once telemetry history, channel identity, and a sufficiently long context window are included. In that case, a command feature only restates a state transition already visible in the sensors.
- Commands may be predictive but not actionable: planned maneuvers and routine sequences can correlate with benign transients, while a fault-triggering command can be issued in response to a precursor already observed by operators. This creates policy confounding rather than causal early warning.
- Mode labels may be unavailable at inference time, delayed, incomplete, or defined after the event. The public SMAP/MSL command vectors are anonymized; OPSSAT-AD is fragment-based and lacks an evident synchronized command table. A paper showing gains on these releases could therefore be a metadata or split artifact.
- Mode-aware models can hurt robustness under unseen modes. A model that memorizes per-mode baselines may improve within-mode AUCPR while failing on a held-out mode or spacecraft, exactly the deployment condition the proposed project cares about.

## What a decisive test requires

The minimum design is a nested chronological comparison: persistence/statistical, telemetry-only sequence, and telemetry-plus-command/mode models, with all preprocessing and calibration fit in training windows. Evaluate within-mode, held-out-mode, held-out-spacecraft, and external-mission transfer. Report event-level precision-recall, false alarms per mission-day, time-to-warning, missed events, calibration/coverage, and worst-domain performance—not just pointwise accuracy. Add ablations for (a) commands alone, (b) inferred mode alone, (c) telemetry plus mode, (d) shuffled commands, (e) time-shifted commands, (f) commands masked after the forecast origin, and (g) mission identity removed. A positive result must survive command shuffling/time-shift controls and a frozen confirmation set; otherwise it is evidence of leakage or confounding.

## Limitations

The corpus provides strong engineering rationale and a clear Telemanom precedent, but weak direct evidence for incremental command signal under modern, cross-mission early-warning evaluation. Several notes are benchmark or repository documentation rather than independent flight studies; OPSSAT-AD and ESA-ADB primarily address anomaly detection, not degradation forecasting. The fetch lane could not add new sources because the installed crawler lacked permission to create its default cache directory and one target was already present as a duplicate; this note therefore relies on the full-text vault notes read through the CLI. No available note establishes a public dataset with command logs, mode labels, and operationally timed failure/degradation outcomes together.

## Committed position

Verdict: **NARROW GO**. Command-conditioned, mode-aware modeling is likely to add real predictive signal for some spacecraft faults because NASA fault-detection practice explicitly conditions expected behavior on current state and commanded state, and Telemanom already encoded command context. But the evidence does not justify treating command conditioning as a validated cross-mission advantage: public benchmarks mostly anonymize or omit command semantics, use fragment/random splits, and support anomaly detection more readily than prognostic warning. The project should proceed only as a controlled incremental-signal study, with telemetry-only baselines and held-out-mode/spacecraft tests as the primary contribution. Confidence: **moderate (0.72)**. I would change my mind toward telemetry-only if command ablations show no improvement after leakage-safe chronological and held-out-domain evaluation; toward a stronger GO if a public dataset exposes time-aligned commands/modes and the gain survives shuffled/time-shift controls, calibration tests, and external-mission transfer; toward NO-GO for this locus if commands are unavailable at prediction time or gains disappear once operator-policy and routine-sequence confounding are controlled.
