YOUR LOCUS (from loci.json):
- name: command-context-transferability-and-leakage
- one_line: When does command, mode, or mission-phase context reduce false alarms, and when does it proxy policy or post-event action and create leakage or non-transferable gains?
- flavor: dialectical
- source_budget: 5
- rationale: NASA fault-detection guidance and Telemanom support state- and configuration-aware expectations, while OPS-SAT and the re-evaluation warn that command availability, routine transitions, anonymization, or post-event actions can confound gains. Depth should specify prediction-time availability and test telemetry-only, pre-event command, time-shifted, omitted, and held-out-mode variants.
- corpus_evidence: fault-detection-and-response-sw-engineering-handbook-ver-d-global-site; github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult; the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry; unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft
