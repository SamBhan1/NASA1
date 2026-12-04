---
title: Interim depth investigation — benchmark validity
id: interim-depth-investigation-benchmark-validity
tags:
- nasa-telemetry-ml-6cb84e
- locus-benchmark-validity
created: '2026-11-16T04:19:11.598180Z'
updated: '2026-11-16T04:31:04.163177Z'
source: research/runs/nasa-telemetry-ml-6cb84e/query.md
status: evergreen
type: interim
tier: institutional
content_type: review
deprecated: false
summary: Public benchmarks support reproducible robustness studies, not an unqualified
  cross-mission early-warning claim.
---

# Interim depth investigation: benchmark validity

## Question and scope

This locus asks whether public spacecraft telemetry benchmarks are valid enough to support a claim of cross-mission early warning. I distinguish two claims: (1) a benchmark can support reproducible comparison of anomaly detectors under a specified data-generating regime; and (2) performance on that benchmark supports calibrated early-warning probabilities on an unseen spacecraft or mission. The evidence supports the first claim for carefully chosen subsets and protocols, but not the second as currently published.

## Evidence

### SMAP/MSL and Telemanom are reproducible, but structurally weak for transfer claims

The Telemanom repository and its KDD paper make the classic NASA corpus unusually reproducible: code, pre-split arrays, labels, predictions, and a Docker path are public. The repository documents 55 SMAP channels, 27 MSL channels, 105 anomaly sequences, 496,444 evaluated telemetry values, and a nominal/anomaly split by channel. It reports 85.5% precision and recall on SMAP and 92.6% precision / 69.4% recall on MSL under its default setup. Those numbers establish a useful reconstruction target, not cross-mission early-warning validity.

The same documentation exposes why. Timestamps are anonymized; channel IDs and physical units are anonymized; values are pre-scaled to (-1,1) using min/max in the test set; commands are only module-level one-hot context; and labels are intervals in the test streams rather than prognostic failure outcomes. The corpus mixes point and contextual anomalies (62/38% for SMAP and 53/47% for MSL), with short fragments rather than a representative mission history. A model can therefore learn channel- or mission-specific regularity and still score well without learning a transferable precursor-to-failure relation. The test-set scaling is especially important: even if it is harmless for the original benchmark’s intended reconstruction, it is not an acceptable preprocessing rule for a strict forecasting or mission-held-out evaluation.

The original paper reports a pilot deployment on SMAP, but it also says false positives were a major obstacle to adoption and that command information was coarse. That operational experience is evidence that residual-based anomaly detection is useful as an engineering aid, while simultaneously warning that benchmark precision/recall does not equal an actionable early-warning probability or acceptable alert burden.

### OPS-SAT-AD improves realism but not cross-mission identification

The OPS-SAT benchmark is a meaningful improvement in data realism. It contains 2,123 short fragments from nine telemetry channels, with missing readouts, data gaps, changing sampling frequencies, and amplitude variation. Three ESA operations engineers supplied anomaly selections, machine-learning experts curated them, and the engineers reviewed the final annotations. Raw timestamps, segment IDs, sampling information, and labels are released, along with 18 handcrafted features and 30 baselines.

However, its published protocol uses a stratified random split: 1,494 fragments for training and 529 for testing, preserving an approximately 20% anomaly rate. The fragments were selected as the most “interesting” by operations engineers, not sampled as a mission-wide chronological stream. The dataset is one CubeSat mission, nine channels, univariate fragments, and segment-level labels. It is therefore strong evidence for a reproducible, real-flight anomaly-detection benchmark with difficult missingness, but weak evidence for unseen-mission transfer, time-to-warning, or failure/degradation forecasting. A random fragment split can place neighboring regimes, repeated event types, or the same mission-specific signatures on both sides of the boundary.

### ESA-AD/ESA-ADB is the best current public foundation, but its own results argue for a narrower claim

The ESA Anomaly Dataset and ESA Anomaly Detection Benchmark are materially stronger. The public release contains curated real telemetry from three ESA missions; the benchmark uses two of them, with tens of millions of points and 844 annotated events across anomalies, rare nominal events, and communication gaps. The data retain irregular timestamps, varying sampling rates, training anomalies, gaps, concept drift across mission phases, telecommands, and dependencies among channels. Annotations were produced by spacecraft operations engineers and ML experts, and the benchmark publishes code, data, and a hierarchical evaluation pipeline using event-, affiliation-, channel-, and timing-aware measures.

This is counterevidence to a blanket “public benchmarks are invalid” verdict. ESA-ADB is valid enough to support a serious benchmark-reconstruction and robustness paper, especially because it distinguishes rare nominal events from anomalies, treats events rather than points as the unit of evaluation, and tests different mission phases. It also requires simple baselines: in some settings Windowed Isolation Forest performs competitively or better than deep models.

But ESA-ADB still does not, by itself, validate a cross-mission early-warning claim. Mission3 is excluded from the benchmark because it has too few/trivial anomalies and many gaps. The two benchmarked missions are anonymized, so physical units, mission identity, and semantic correspondence are deliberately hidden. The main experiments train and test within each mission (including training-length / mission-phase variants), not leave-one-mission-out transfer. In the difficult Mission2 case, there are only nine actual anomalies in the full test set, and several models fail on anomalies once rare nominal events are separated. The authors explicitly describe concept drift and note that longer training does not always improve performance. These are reasons to use ESA-ADB as a stress-test corpus, not reasons to treat its within-mission scores as evidence of cross-mission calibration.

### Evaluation methodology is a first-order validity issue

The 2024 CEAS Space Journal re-evaluation finds that spacecraft deep-anomaly-detection results are often overestimated, that point-adjusted metrics can inflate scores, and that simpler methods can outperform more complex ones. It identifies leakage concerns in ostensibly unsupervised studies and recommends high-quality pre-split datasets and metrics less prone to accuracy inflation. This directly supports the locus concern: a high F1 or F0.5 on a public telemetry benchmark is not persuasive unless the split is chronological and event-separated, the threshold is frozen before test evaluation, and false alarms are reported in operational units.

The ESA benchmark’s event-wise and time-aware metrics reduce some of these failures, but they do not eliminate the domain-shift problem. The decisive experiment remains an explicit leave-one-mission-out or external-mission test, with preprocessing, imputation, normalization, feature selection, and calibration fitted only on the training missions. Public benchmarks currently make that experiment possible as a research design more than they demonstrate that it will work.

## Counterevidence

1. The public corpus is no longer limited to SMAP/MSL. ESA-AD supplies multiple real missions, expert annotation, irregular telemetry, command context, rare nominal events, open code, and a large enough volume for frozen test sets.
2. ESA-ADB reports mission-phase experiments and operationally motivated metrics, so it can support claims about within-mission robustness, alert timing, and false-alarm behavior.
3. The benchmark releases enough metadata to reproduce baseline failures and to test whether transfer degrades gracefully. A negative transfer result would itself be a valuable and publishable finding.
4. Telemanom’s public pilot and OPS-SAT’s on-board validation show that public benchmarks can be connected to real operations, though neither establishes generalization across missions.

## Limitations and unresolved risks

- The available labels are anomaly annotations and rare nominal events, not consistently defined subsystem degradation, failure onset, censoring, or remaining useful life. Early warning of “anomaly” is not early warning of failure.
- ESA mission identities, units, and semantics are anonymized. This improves release feasibility but makes physically meaningful cross-mission alignment and causal interpretation difficult.
- SMAP/MSL preprocessing artifacts, especially test-set scaling and anonymized time, can invalidate a naïve chronological transfer implementation.
- OPS-SAT’s random fragment split and engineer-selected “interesting” segments do not approximate a mission-day alert stream. Its 20% anomaly rate is not operationally realistic.
- Cross-mission sample sizes remain small at the event level. Confidence intervals, worst-mission performance, calibration coverage, and false alarms per mission-day may be unstable.
- Command data are incomplete or semantically coarse in Telemanom and may be unavailable or differently encoded across missions. Command-conditioned claims must be limited to features observable before the alert and tested with command ablations.
- A benchmark can show detector ranking under released annotations; it cannot establish flight readiness, NASA endorsement, or safety validity.

## Implication for the proposed research

The strongest defensible project is not “train a conformal model and prove cross-mission early warning.” It is a benchmark validity and transfer study with a preregistered ladder: (a) reproduce SMAP/MSL and OPS-SAT under leakage-safe chronological/event-level protocols; (b) use ESA-ADB for within-mission and mission-phase tests; (c) hold out one ESA mission where the data permit, and separately test external-mission transfer; (d) report calibrated intervals or risk scores only as conditional statistical quantities, with coverage, precision-recall, time-to-warning, false alarms per mission-day, and worst-domain confidence intervals; and (e) explicitly label the target as anomaly warning unless a mission provides a defensible degradation/failure endpoint.

## Committed position

**Verdict: NARROW.** Public spacecraft telemetry benchmarks are valid enough for a reproducible, high-value study of leakage-resistant anomaly detection, calibration, and domain shift, and ESA-AD/ESA-ADB is a substantially better foundation than SMAP/MSL alone. They are not yet valid enough to support a cross-mission early-warning claim from published benchmark scores. The project should proceed only if it changes the claim to: *can a detector retain calibrated, operationally bounded anomaly-warning performance under explicit mission-held-out testing?* Confidence is **high**. I would change my mind toward GO for the original cross-mission claim if an independently curated, semantically documented multi-mission corpus supplied chronological mission-held-out labels for precursor windows or degradation/failure onset, with frozen preprocessing, event-level separation, stable base rates, and replication by an independent team; I would change toward NO-GO if those held-out tests show no better-than-simple-baseline performance or unusable calibration/false-alarm burden across missions.
