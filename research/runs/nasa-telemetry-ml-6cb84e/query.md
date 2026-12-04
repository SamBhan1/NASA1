---
vault_tag: nasa-telemetry-ml-6cb84e
created: 2026-11-15T19:58:00-08:00
source: project-prompt
---

# HyperResearch Prompt: Underexplored NASA ML Research Opportunity

Use the full research profile, or the highest-quality profile available. Treat this as an evidence-driven research investigation, not a brainstorming exercise.

## Objective

Identify and justify one high-value, underexplored, technically credible machine-learning research problem that NASA or NASA-affiliated missions genuinely need, and that an independent researcher can investigate with public data and reproducible methods.

The leading candidate to test—not assume—is:

> Uncertainty-aware prediction of spacecraft subsystem degradation or failure from irregular, noisy, incomplete telemetry, including cross-mission transfer and onboard-compute constraints.

The final recommendation may reject or narrow this candidate if the evidence supports a better problem.

The preferred narrowed hypothesis to test is:

> Can conformalized, command-conditioned telemetry forecasting provide calibrated
> early-warning probabilities for spacecraft anomalies under unseen operating modes
> and cross-mission transfer?

Do not assume that forecasting residuals equal fault probability. Separate nominal
regime changes, abrupt anomalies, gradual precursors, and sensor-like faults.

## Core research questions

1. What NASA mission needs are both important and poorly solved by current ML research?
2. Which candidate problem has the strongest combination of mission value, neglected research gap, public-data availability, methodological difficulty, and independent-research feasibility?
3. For spacecraft telemetry early fault/degradation prediction specifically:
   - What public NASA or closely related datasets exist?
   - What failures, anomalies, operating modes, and labels do they contain?
   - What has already been published, by whom, and with what evaluation quality?
   - Where are the real gaps: rare-event learning, temporal leakage, domain shift, uncertainty calibration, missing data, causal diagnosis, explainability, radiation effects, or onboard deployment?
4. What narrower research question could produce a credible paper or open-source benchmark within 3–12 months?
5. What result would falsify the recommendation or show that the project is not worth pursuing?

## Candidate areas to compare

Compare at least five candidates, including:

- spacecraft telemetry degradation and early fault prediction;
- onboard science-data triage and uncertainty-aware downlink selection;
- radiation-resilient/onboard ML under spacecraft SWaP-C constraints;
- lunar or planetary terrain-risk prediction under changing illumination, dust, and sparse labels;
- space-weather impact prediction on spacecraft operations;
- personalized human-spaceflight health modeling with sparse multimodal data;
- planetary-protection contamination or sample-analysis detection;
- mission telemetry metadata, data-quality, and semantic interpretation.

Do not treat this list as exhaustive. Add better candidates if the literature supports them.

## Evidence and sourcing rules

Use a source hierarchy:

1. NASA mission documentation, NASA solicitations/technology shortfalls, NTRS, official dataset documentation, and mission-team papers.
2. Peer-reviewed papers and authoritative conference proceedings.
3. NASA/JPL technical reports and validated benchmark documentation.
4. arXiv or other preprints, clearly labeled as not peer-reviewed.
5. Industry or news sources only for leads, never as sole support for technical or mission claims.

Prefer primary sources over review articles. Track publication date, dataset version, mission, DOI or stable URL, peer-review status, and whether the source is independent or derivative of another source. Do not count syndicated copies as independent evidence. Explicitly flag paywalled sources, inaccessible data, unverifiable claims, retracted work, and sources that only provide abstracts.

## Required scientific standards

For every strong claim, attach a citation that directly supports it. Distinguish clearly between:

- NASA-stated need vs. researcher inference;
- anomaly detection, fault classification, degradation forecasting, diagnosis, and remaining-useful-life prediction;
- proof-of-concept performance vs. operational readiness;
- within-mission performance vs. cross-mission generalization;
- labeled failures vs. synthetic or injected faults.

Audit for common ML errors:

- random train/test splits that leak future telemetry;
- normalization or feature engineering fitted across the time boundary;
- windows from the same failure appearing in both train and test;
- labels created from information unavailable at prediction time;
- evaluation on synthetic faults presented as real-world validation;
- class imbalance hidden by accuracy;
- ignoring changing operating modes, sensor outages, and maintenance events;
- reporting confidence without calibration or coverage analysis;
- comparing models across incompatible datasets or prediction horizons.

Require the final study design to define the target variable, prediction horizon,
observation cadence, censoring rules, subsystem/asset scope, and operational alert
budget before model selection. Require chronological splits and, where possible,
leave-one-spacecraft-out or leave-one-mission-out testing. Preprocessing, feature
selection, imputation, normalization, and calibration must be fit only inside the
training/validation data. Report event counts, base rates, false alarms per
mission-day, time-to-warning, missed-event rate, precision-recall, calibration,
confidence intervals, and worst-domain performance. Include persistence,
threshold/rule, statistical, logistic/tree, and simple sequence baselines before
complex models. Require missing-telemetry, operating-mode, label-shuffle, time-shift,
and leakage-canary tests, plus ablations that remove metadata and mission identity.
Require negative results and a frozen confirmation test set; do not repeatedly tune
against held-out results.

## Required analysis of the telemetry candidate

Find and assess public datasets from NASA, JPL, ESA, or other spaceflight sources. For each dataset, report:

- mission/system and telemetry type;
- access license and reproducibility status;
- sampling rate, duration, variables, and missingness;
- anomaly/failure labels and how they were produced;
- known operating modes and maintenance/intervention effects;
- whether a truly chronological and mission-held-out evaluation is possible;
- prior published baselines and their limitations.

Give special attention to NASA SMAP/MSL telemetry and the Telemanom benchmark, but
do not treat it as sufficient evidence of flight readiness. Assess anonymized
timestamps, missing physical units, imperfect anomaly-interval labels, channel
synchronization, and heavy reuse in prior work. Consider whether NASA PDS engineering
telemetry or an external ESA/CubeSat benchmark can support a stronger held-out test.

Require four progressively harder evaluation settings when data permit: within-channel
chronological testing, held-out-channel testing, held-out-spacecraft testing, and
external-mission transfer. Compare persistence/statistical baselines, a Telemanom-style
forecasting baseline, quantile forecasting, conformalized intervals, and one compact
sequence model. Treat a new Transformer, SHAP explanations, or synthetic anomalies as
insufficient novelty by themselves.

Design an evaluation protocol using chronological splits, event-level separation, mission-held-out testing where possible, precision-recall and time-to-warning metrics, false-alarm burden, calibration/error bars, and ablations for missingness, operating mode, and domain shift. Include simple baselines before deep models.

## Novelty test

Do not call an idea “novel” merely because it combines familiar algorithms. For the recommended idea, identify the closest prior work and explain the exact difference in:

- scientific question;
- data regime;
- evaluation design;
- uncertainty or causal claim;
- deployment constraint;
- benchmark or artifact produced.

Search backward citations and forward citations for the closest papers. Search NASA technology-gap language, mission operations reports, benchmark repositories, theses, and negative/null results. Look specifically for work that attempted the same idea and failed.

## Deliverables

Produce a report with these sections:

1. Executive recommendation in no more than 250 words.
2. NASA-need evidence map.
3. Candidate-problem comparison table scored 1–5 for mission value, neglectedness, public-data access, feasibility, technical depth, and publication potential; explain every score.
4. State of the art and contradiction map for the top two candidates.
5. Public-data inventory with access links, licenses, and risks.
6. Exact research gap and falsifiable hypothesis.
7. Proposed benchmark and experimental protocol.
8. Baselines, ablations, metrics, uncertainty tests, and failure analysis.
9. 30-day, 90-day, and 12-month execution plan.
10. Risks, ethical/security concerns, and stop conditions.
11. What evidence would change the recommendation.
12. Reproducibility package specification: code, data-download scripts, environment, dataset cards, model cards, experiment registry, and limitation statement.
13. Annotated bibliography of the most important primary sources.

## Final decision format

End with exactly one of:

- GO — proceed with the proposed project;
- NARROW — proceed only after changing the scope as specified;
- NO-GO — select the next-ranked candidate.

Do not claim NASA endorsement, operational readiness, or clinical/safety validity. The project is research-only unless independently validated by mission experts.
