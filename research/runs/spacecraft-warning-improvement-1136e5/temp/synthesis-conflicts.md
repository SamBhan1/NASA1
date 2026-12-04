## Conflict 1: OPS-SAT precision/recall near 90–95 versus operational interpretation

- Draft A says: the OPSSAT-AD FCNN result of 0.963 precision and 0.929 recall is a selected, stratified-random fragment result rather than mission-level warning evidence [[the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]].
- Draft B says: the result is a legitimate reason to steelman the possibility of 90–95% for a tightly scoped, high-prevalence event-family task.
- Source check: the OPS-SAT paper reports 0.963 precision and 0.929 recall on the test segments, with 2,123 selected fragments, approximately 20% anomalous fragments, and stratified random sampling.
- **Verdict:** Both statements are compatible. Treat the score as evidence that a bounded classification task can approach the requested range, but do not translate it into rare-event mission-day warning precision/recall.

## Conflict 2: one-day warning as feasibility versus population-level prognostic evidence

- Draft A says: the DTG study demonstrates one timestamped warning case but not population recall, censoring, or transfer.
- Draft C says: the DTG case is useful for designing a mission-log-linked onset-label protocol.
- Source check: the source explicitly describes a known DTG anomaly, verifies its timing using mission logs, operator annotations, and official anomaly reports, and reports one-day advance warning; it does not establish a multi-event population estimate.
- **Verdict:** Draft C’s use is the correct boundary: retain it as a label-provenance template, not as a general performance result.

## Conflict 3: 90–95% interval coverage versus 90–95% warning skill

- Draft A permits 90–95% marginal in-support interval coverage as a testable hypothesis while rejecting a universal multi-metric target.
- Draft B emphasizes that a narrow stable event family might reach 90–95% precision and recall.
- Source check: conformal sources support coverage statements under assumptions, while spacecraft benchmark sources report detection labels and model scores rather than a physical-failure probability. These are different estimands.
- **Verdict:** Preserve both as separate conditional hypotheses. The final report must never combine interval coverage with warning recall or imply that one validates the other.

## Conflict 4: whether to use Mission 3 as confirmation

- Draft A recommends Mission 3 as a stress domain unless event count and chronology support a powered confirmation.
- Draft C recommends mission rotation using ESA-AD/ESA-ADB and retaining an underpowered Mission 3 as descriptive evidence.
- Source check: the ESA paper states that the dataset contains three missions while two are included in ESA-ADB; the source describes communication gaps, invalid segments, and limited anomaly support as reasons for exclusions.
- **Verdict:** Use Mission 3 only after a data/label audit. It may be a descriptive stress domain, but it cannot silently become a successful confirmation set with a fragile denominator.
