# Evidence digest

The vault contains 12 structured claims from seven claim files. The corpus is below the preferred 30-claim target because several sources did not emit structured claims; all available claims are included rather than inventing additional evidence.

### NASA mission need and operational alert burden

- Operational monitoring is centered on out-of-limits alarms, but no reproducible false-alarm-per-mission-day acceptance threshold was found. > The surveillance is mainly based on the Out-Of-Limits method, defining a nominal range with lower and upper thresholds and triggering an alarm when an acquisition leaves that range. [open-archive-toulouse-archive-ouverte-oatao]

### Public archive metadata and physical semantics

- NASA PDS archives can provide time-ordered records, sampling rates, field formats, status flags, calibration values, and ancillary data. > Each ATDF in the data set is accompanied by a full PDS label which defines both the content and the format of the file at the bit level. [pds-data-set-information]

- PDS standards distinguish raw bit streams, values converted to physical units, and derived products. > The processing-level discussion distinguishes the primitive bit stream, data converted to physical units, and derived products. [pds-standards-reference-120-2014-03-27]

### Cross-mission benchmark feasibility

- ESA-ADB is real telemetry from three ESA missions, but anonymization removes channel names, timelines, measured-value types, and mission-specific matching. > Datasets and results are anonymised to avoid disclosing sensitive mission-specific information, such as channel names, timelines, or types of measured values, among others. [research-article]

- ESA-ADB contains hundreds of telecommands and millions of executions, but portable command-conditioned usefulness is not established. > There are hundreds of different telecommands with millions of executions, but only a small fraction directly relates to annotated anomalies and rare nominal events. [research-article]

- ESA-ADB proposes streaming and mission-phase evaluation, but the published evidence does not provide a leave-one-mission-out result. > It proposes new quantitative metrics, dataset splits simulating real operational scenarios, and the idea of hierarchical evaluation. [research-article]

- OPSSAT-AD provides expert-annotated real telemetry with 2,123 segments from nine channels and a 1,494/529 train-test split. > The dataset contains 2123 short single-channel telemetry fragments captured within 9 telemetry channels, with 1494 training and 529 test segments. [the-ops-sat-benchmark-for-detecting-anomalies-in]

- OPSSAT-AD is not evidence of chronological, mission-held-out conformal calibration or an operational alert budget because its split is stratified random and its data are fragmented/anonymized. > The benchmark split is formed by stratified random sampling, while the dataset consists of selected telemetry fragments rather than a continuous mission timeline. [the-ops-sat-benchmark-for-detecting-anomalies-in]

### Early warning and uncertainty

- A real-spacecraft study reports a one-day advance alarm for one documented anomaly using residuals and training-derived ±3-sigma limits. > The predicted alarm time was 09 May 2018 and the actual anomaly occurrence was 10 May 2018, demonstrating a one-day lead time. [satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]

- That study does not establish conformal coverage, mode-stratified calibration, cross-mission transfer, or false alarms per mission-day. > The evaluation is presented as an offline case study on a decommissioned satellite subsystem rather than a multi-mission operational alert-burden analysis. [satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]

### Evaluation validity and benchmark criticism

- An independent re-evaluation finds spacecraft deep-anomaly results are often overestimated and recommends leakage-resistant evaluation with high-quality pre-split data. > It exposes limitations in current DAD research, highlighting the tendency for performance results to be overestimated. [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]

- Simpler methods can outperform complex deep models, and metric choice can inflate apparent performance. > suggesting that simpler methods can sometimes outperform more complex DAD algorithms [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]

### Evidence implications

- The load-bearing evidence supports a narrow anomaly-onset warning and evaluation-governance study, not an unqualified physical-failure or degradation predictor.
- A command-conditioned model remains a falsifiable ablation until prediction-time command availability and held-out-domain benefit are shown.
- Conformalization is a conditional method layer: interval coverage and event-risk calibration must be measured separately under mode shift, missingness, and mission shift.
