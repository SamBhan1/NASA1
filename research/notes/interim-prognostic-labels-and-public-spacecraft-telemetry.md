---
title: 'Interim: prognostic labels and public spacecraft telemetry'
id: interim-prognostic-labels-and-public-spacecraft-telemetry
tags:
- nasa-telemetry-ml-6cb84e
- locus-prognostic-labels
created: '2026-11-16T04:20:35.484416Z'
updated: '2026-11-16T04:31:04.166696Z'
source: research/runs/nasa-telemetry-ml-6cb84e/query.md
status: evergreen
type: interim
tier: institutional
content_type: review
deprecated: false
summary: Public spacecraft telemetry labels support anomaly detection and bounded
  anomaly-onset warning, not unqualified degradation or failure forecasting.
---

# Interim investigation: prognostic labels

**Locus:** Do available public labels support degradation or failure forecasting rather than retrospective anomaly detection?  
**Corpus:** `nasa-telemetry-ml-6cb84e`  
**Scope:** public NASA/ESA telemetry benchmarks and the distinction between anomaly labels, failure labels, degradation trajectories, and prognostic targets.

## Evidence

The strongest public NASA-adjacent benchmark evidence is negative for a broad prognostic claim. The SMAP/MSL material distributed with Telemanom is explicitly an anomaly-detection resource: it supplies pre-split train/test streams, anonymized timestamps and channel identities, and `anomaly_sequences` with start/end indices plus an anomaly class. It reports 105 sequences across SMAP and MSL, with 59% point anomalies and 41% contextual anomalies. The repository describes the telemetry as pre-scaled using the test-set min/max and says that command information is encoded but the timing or nature of commands is not identified. Nothing in the released label schema encodes component age, degradation state, failure time, maintenance intervention, censoring, or remaining useful life. A sequence boundary is therefore an observed abnormal interval, not a future failure target. [Telemanom vault note](research/notes/github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult.md)

The OPS-SAT benchmark is more operationally realistic but reaches the same boundary. Its paper presents OPSSAT-AD as a benchmark for *detecting anomalies*, not forecasting failures. It contains 2,123 short, single-channel fragments from nine channels; 434 fragments are labeled anomalous and 1,689 nominal. The fragments were selected as “interesting” by operations engineers, manually annotated as nominal or anomalous by domain experts, and reviewed by engineers. The data retain real gaps, artifacts, sampling-frequency changes, and amplitude variation. Those are valuable ingredients for studying early warning under missingness, but the released target is a segment-level anomaly label. The prescribed evaluation is a stratified random train/test split over fragments, with classification metrics such as AUCPR, recall, and MCC. There is no event chronology, failure endpoint, degradation scale, intervention record, or right-censoring scheme in the benchmark protocol. The paper’s own future-looking language points to validating anomaly algorithms on a successor spacecraft, not to estimating time-to-failure. [OPS-SAT benchmark vault note](research/notes/the-ops-sat-benchmark-for-detecting-anomalies-in.md)

The ESA anomaly dataset repository likewise describes a large, real-life, curated anomaly-annotation resource from three ESA missions intended to benchmark anomaly detection. Its public description does not promise failure outcomes or health-index trajectories. This is useful evidence that the field is improving label quality and mission diversity, but “curated anomaly annotation” is still not equivalent to a prognostic label. [ESA dataset repository vault note](research/notes/github-esaanomaly-dataset-esas-anomaly-dataset-of-real-satellite-telemetry-from.md)

The re-evaluation of spacecraft deep anomaly detection reinforces the task mismatch. Herrmann et al. evaluate anomaly scores on popular benchmarks and real satellite telemetry, warn that point-adjusted and accuracy-heavy evaluations can overstate performance, and recommend high-quality pre-split datasets and more rigorous metrics. Their framing is still anomaly detection: prediction/reconstruction error is converted into an anomaly score and thresholded. The paper also notes a limitation for complex systems that lack a single clear predictive failure channel. This supports using the public corpus to test detection rigor and warning lead time, but it does not create a failure label where the benchmark lacks one. [Herrmann et al. vault note](research/notes/unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft.md)

The NASA operational material is counterbalancing evidence about mission value, not evidence of public labels. NASA’s diagnostics/prognostics group and fault-detection/response guidance establish that spacecraft health management includes detection, diagnosis, response, and prognostics, and that autonomous fault management is mission-relevant. NASA electrical-power work in the corpus demonstrates model-based fault detection and diagnosis for spacecraft power systems and discusses future ML integration. These sources make degradation forecasting a credible *need* and a technically meaningful research direction, but they do not expose the longitudinal labeled failure histories required to train and validate it publicly. [NASA Diagnostics & Prognostics vault note](research/notes/diagnostics-prognostics-group-nasa.md); [NASA FDIR handbook vault note](research/notes/fault-detection-and-response-sw-engineering-handbook-ver-d-global-site.md); [spacecraft electrical FDD vault note](research/notes/fault-detection-and-diagnosis-in-spacecraft-electrical.md)

## Counterevidence

There are reasons not to conclude that public telemetry is useless for prognostic research. Telemanom uses forecasting residuals and command-conditioned context, so a researcher can define a prospective warning experiment by censoring data before an annotated anomaly interval and asking whether a score rises early. OPS-SAT contains raw fragments with gaps and variable sampling, and its labels were produced with substantial operations-engineer involvement rather than purely synthetic injection. The ESA three-mission corpus may offer more mission diversity than SMAP/MSL. These properties could support a carefully bounded study of *precursor discrimination* or *time-to-anomaly onset*.

However, that would be a constructed target, not a validated failure forecast. A rising residual before an anomaly interval could indicate an operating-mode transition, a benign transient, a sensor/data-quality artifact, or an anomaly that never threatens a component. The public labels do not establish causal progression from degradation to failure. In addition, the OPS-SAT benchmark’s random fragment split and Telemanom’s anonymized/pre-scaled release are unsuitable as-is for claims about chronological operational warning or cross-spacecraft generalization. The corpus contains no public, mission-held-out confirmation that an anomaly interval was a precursor to irreversible loss of function.

## Limitations

This investigation is limited to the vault corpus and sources reachable through the required hyperresearch fetch path. Five attempted additional fetches were blocked by the local headless-browser permission failure or were duplicates of existing notes; no new external source was added. The absence of a field in a public benchmark schema is evidence about what the released artifact supports, not proof that the mission teams never possess richer private labels. Public descriptions may also omit maintenance or operational context that is unavailable to independent researchers.

The label audit should therefore distinguish four claims: (1) retrospective anomaly detection, supported; (2) prospective warning of an annotated anomaly onset, potentially supportable after chronological/event-level relabeling; (3) degradation forecasting, not supported without a health-state trajectory or validated monotonic proxy; and (4) failure/RUL forecasting, not supported without failure endpoints, censoring, and intervention history. A benchmark can support (2) without supporting (3) or (4).

## Committed position

**Verdict:** Available public labels do **not** support an unqualified degradation or spacecraft-failure forecasting claim. They support retrospective anomaly detection and can support a narrower, explicitly constructed study of chronological early warning for curated anomaly onsets. The project should be **NARROW** to “calibrated warning of labeled anomaly onset under operating-mode and missingness shift,” and must not call the target degradation, failure probability, or remaining useful life unless new mission data provide those labels.

**Confidence:** High (0.88) for the label mismatch; moderate (0.68) that the ESA/OPS-SAT releases cannot be transformed into a defensible prognostic benchmark without additional operational metadata.

**Evidence that would change my mind:** a public dataset with stable spacecraft/component identity, chronological telemetry before and after real interventions or failures, a documented failure/degradation endpoint, time-to-event or health-state labels, censoring rules, and enough independent events for spacecraft- or mission-held-out evaluation. A validated mission-team mapping showing that existing anomaly intervals are known precursors to component degradation or failure would also justify a narrower prognostic claim.
