YOUR LOCUS (from loci.json):
- name: prognostic-labels-vs-retrospective-anomaly-labels
- one_line: Do available public datasets contain time-stamped degradation or failure-onset labels that can identify a forecast interval, rather than only retrospective anomaly segments?
- flavor: synthesis
- source_budget: 7
- rationale: OPS-SAT and ESA-ADB primarily provide anomaly segments and operational labels; the real-spacecraft warning study documents one advance-warning example; Mars Express and PDS records are well documented but not equivalent to labeled subsystem-health failure corpora. Depth must determine whether onset, tolerance, horizon, censoring, and post-onset contamination can be defined from public data before evaluating recall or interval coverage.
- corpus_evidence: the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-scientific; research-article; github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult; machine-learning-ready-data-on-the-thermal-power-consumption-of-the-mars-express; pds-data-set-information; satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data
