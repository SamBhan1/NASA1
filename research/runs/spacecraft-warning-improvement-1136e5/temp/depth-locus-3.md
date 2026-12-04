YOUR LOCUS (from loci.json):
- name: conformal-coverage-under-mode-shift
- one_line: Can conformal or dependence-aware forecast intervals retain 90–95% useful coverage, including by mode and missingness regime, without becoming operationally too wide under spacecraft telemetry shift?
- flavor: dialectical
- source_budget: 7
- rationale: General conformal and dynamic time-series methods offer principled marginal or approximate coverage, but spacecraft telemetry has irregular sampling, missing blocks, mode transitions, and distribution shift that challenge exchangeability or mixing assumptions. The unresolved decision is whether coverage remains useful groupwise and near anomaly onset, and what interval width or undercoverage is paid under purged calibration and held-out modes.
- corpus_evidence: conformal-prediction-beyond-exchangeability; conformal-time-series-forecasting; conformal-prediction-interval-for-dynamic-time-series; the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry; unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft
