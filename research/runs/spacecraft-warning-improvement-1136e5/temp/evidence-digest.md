# Evidence digest

This index keeps load-bearing empirical and methodological evidence close to its source note. Synthetic demo outputs are not included as evidence.

### Atomic item: Dataset availability and label provenance

- OPSSAT-AD addresses the lack of real satellite telemetry with annotations for anomaly-model verification.  
  > “However, there are no available datasets of real satellite telemetry with annotations to verify anomaly detection models.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- SMAP/MSL are short-fragment collections with 55 and 27 parameters and 105 annotated anomalies.  
  > “They offer short fragments of signals and related commands from 55 and 27 telemetry parameters, respectively, with a total of 105 annotated anomalies.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- OPS-SAT telemetry contains gaps, artifacts, sampling changes, and amplitude variation.  
  > “The raw telemetry from OPS-SAT is characterized by many data gaps, artifacts, sampling frequency changes, and signal amplitude variations.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- OPS-SAT-AD contains 2,123 fragments from nine channels and about 20% anomalous fragments.  
  > “It includes ... 2123 short single-channel satellite telemetry fragments ... captured within 9 telemetry channels.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- OPS-SAT’s published split has 1,494 training and 529 test segments.  
  > “All of them were trained on 1494 and tested on 529 telemetry segments.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- Labels encode an operator-notification decision, not necessarily physical failure onset.  
  > “The telemetry segments have been designated as anomalous for the cases that the operators should be notified about.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- ESA-ADB contains annotated real telemetry from three missions, with two in the benchmark.  
  > “The newly introduced ESA Anomalies Dataset contains annotated real-life telemetry from three different ESA missions, out of which two are included in ESA-ADB.”  
  [research-article]

- The public NASA PDS archive is chronologically organized but is radio-science/support data rather than a labeled health-warning corpus.  
  > “This data set contains archival raw, partially processed, and ancillary/supporting radio science data acquired during the Extended Mission phase of the MGS mission.”  
  [pds-data-set-information]

### Atomic item: Benchmark validity and transfer

- ESA-ADB exists because few flight anomalies and fragmented collections make comparisons difficult.  
  > “There are relatively few anomalies in flying missions and no comprehensive data collection from multiple sources, thus it is hard to objectively conclude that one approach works better than the other.”  
  [research-article]

- ESA-ADB’s hierarchical evaluation found typical methods insufficient for operator needs.  
  > “Results of typical anomaly detection algorithms assessed in our novel hierarchical evaluation pipeline show that new approaches are necessary to address operators’ needs.”  
  [research-article]

- ESA-ADB is publicly available for reproducibility, but reproducibility is not held-out mission transfer.  
  > “All elements of ESA-ADB are publicly available to ensure its full reproducibility.”  
  [research-article]

- The official OPS-SAT protocol uses stratified random sampling.  
  > “To extract these subsets, we performed stratified random sampling to maintain the original percentage of anomalies in both ... sets.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- An independent held-out scorecard reports 0.038 false alarms per channel-day at F-beta 0.573 for one detector.  
  > “Shape detector 0.573 ... 0.038”  
  [ops-sat-ad-benchmark-held-out-detection-results-jantar]

- A second detector reports 0.002 false alarms per channel-day at F-beta 0.564.  
  > “Graph detector 0.564 ... 0.002”  
  [ops-sat-ad-benchmark-held-out-detection-results-jantar]

- The same scorecard exposes a degenerate mission-spanning alert.  
  > “On long real telemetry it emits one event spanning the whole mission, which overlaps every label: its F-beta is degenerate and says nothing.”  
  [ops-sat-ad-benchmark-held-out-detection-results-jantar]

- A recent ESA-ADB preprint shows model rankings and precision/recall vary by mission and channel set.  
  > “No single architecture is universally optimal; performance depends on dataset characteristics such as dimensionality and temporal complexity.”  
  [toward-deployable-satellite-anomaly-detection]

### Atomic item: Metrics, alert budget, and 90–95% feasibility

- OPSSAT-AD provides 30 classic and deep baselines before new architecture claims.  
  > “The dataset is accompanied with the baseline results obtained using 30 supervised and unsupervised classic and deep machine learning algorithms.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- Event-based scoring is appropriate because anomalies occupy intervals.  
  > “Model performance was evaluated using event-based metrics rather than point-wise metrics, since anomalies in telemetry data occur over time intervals instead of isolated timestamps.”  
  [toward-deployable-satellite-anomaly-detection]

- Mission 1 full-channel GAT reaches precision 0.8318 and recall 0.6272, not a joint 90–95% result.  
  > “GAT achieved ... precision 0.8318 ... recall 0.6272.”  
  [toward-deployable-satellite-anomaly-detection]

- Mission 2 full-channel GCN reaches recall 0.7868 with precision 0.1676.  
  > “The GCN achieved the highest recall.”  
  [toward-deployable-satellite-anomaly-detection]

- The CEAS re-evaluation finds spacecraft DAD results tend to be overestimated.  
  > “It exposes limitations in current DAD research, highlighting the tendency for performance results to be overestimated.”  
  [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]

- Simpler methods can sometimes beat complex DAD methods.  
  > “Simpler methods can sometimes outperform more complex DAD algorithms.”  
  [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]

- Point adjustment can inflate apparent accuracy.  
  > “The widely used point adjust (PA) method ... has faced criticism ... due to its tendency to overestimate accuracy.”  
  [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]

- F-beta, precision, recall, false alarms per mission-day, and alert count must be reported jointly.  
  > “A detection score means little without its protocol.”  
  [ops-sat-ad-benchmark-held-out-detection-results-jantar]

### Atomic item: Forecasting and onset-warning evidence

- Forecasting-based warning uses future telemetry predictions and control-limit violations.  
  > “The proposed approach first predicts future telemetry values and then detects anomalies based on violations of statistically derived upper and lower control limits.”  
  [satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]

- One real DTG case produced a one-day advance alert.  
  > “The proposed model successfully generated an anomaly alert, demonstrating a one-day early warning capability.”  
  [satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]

- The DTG event time was independently checked against operational records.  
  > “The anomaly occurrence time [was] verified using mission operation logs, operator annotations, and official anomaly reports.”  
  [satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]

- That result is a single known anomaly, not a general prognostic recall estimate.  
  > “The case study focuses on a known anomaly observed in the DTG telemetry parameter.”  
  [satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]

- ESA benchmark labels and public archives generally do not supply independent failure-onset/censoring labels.  
  > “The telemetry segments have been designated as anomalous for the cases that the operators should be notified about.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

### Atomic item: Calibration and uncertainty under shift

- Conformal forecasting addresses irregularity, nonstationarity, and temporal dynamics.  
  > “Time-series observations are not comparable due to differences in observation lengths, irregular frequencies, non-stationarity, and other variations in temporal dynamics.”  
  [conformal-time-series-forecasting]

- Conformal methods can produce multi-step intervals under stated assumptions.  
  > “Produce multi-step prediction intervals with coverage guarantees across the prediction horizon.”  
  [conformal-time-series-forecasting]

- Standard conformal validity depends on exchangeability.  
  > “Its validity relies on the assumptions of exchangeability of the data.”  
  [conformal-prediction-beyond-exchangeability]

- Deployment drift violates exchangeability.  
  > “Exchangeability is often violated when predictive models are deployed in practice.”  
  [conformal-prediction-beyond-exchangeability]

- Weighted quantiles are proposed for robustness to distribution drift, not as a universal cross-mission guarantee.  
  > “We employ weighted quantiles to introduce robustness against distribution drift.”  
  [conformal-prediction-beyond-exchangeability]

- Ordinary conformal intervals can fall below nominal 90% coverage during drift.  
  > “Conformal prediction loses coverage, its intervals decreasing far below the target 90% coverage level.”  
  [conformal-prediction-beyond-exchangeability]

### Atomic item: Implementation and evaluation controls

- The ESA-ADB preprint uses training-only normalization.  
  > “Min-Max normalization was applied using statistics computed exclusively from the training data before being applied to the validation and test sets.”  
  [toward-deployable-satellite-anomaly-detection]

- Zero-order hold is used to avoid future information entering prior timestamps.  
  > “Zero-order hold (ZOH) interpolation was applied during resampling because it preserves causal relationships by preventing future information leakage into previous timestamps.”  
  [toward-deployable-satellite-anomaly-detection]

- The CEAS re-evaluation recommends pre-split data and less accuracy-inflating metrics.  
  > “The adoption of best practices, the need for high-quality, pre-split datasets, and the investigation of other prediction error methods.”  
  [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]

- Command/mode context should remain secondary until its availability and semantics are verified.  
  > “The dataset ... [contains] hundreds of telecommands.”  
  [research-article]

- The NASA PDS archive includes mission phase and contingency/safe-mode records useful for stress tests but not a validated health label.  
  > “Spacecraft in Contingency Mode or recovery” and “Spacecraft in Safe Mode.”  
  [pds-data-set-information]

### Consensus and contested claims

- [consensus] Public spacecraft telemetry benchmarks are anomaly-detection resources, not validated physical-degradation/failure datasets.  
  > “The telemetry segments have been designated as anomalous for the cases that the operators should be notified about.”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- [consensus] Chronological/event-aware evaluation and false-alarm reporting are necessary because random or point-adjusted evaluation can overstate performance.  
  > “To extract these subsets, we performed stratified random sampling...”  
  [the-ops-sat-benchmark-for-detecting-anomalies-in-satellite-telemetry-pmc]

- [consensus] Conformal coverage is conditional on assumptions and is not a physical-failure probability.  
  > “Its validity relies on the assumptions of exchangeability of the data.”  
  [conformal-prediction-beyond-exchangeability]

- [contested: benchmark score vs operational warning] OPS-SAT and ESA-ADB show feasible within-benchmark anomaly detection; CEAS and held-out scorecard evidence show that this does not establish low-burden mission-level warning.  
  > “A detection score means little without its protocol.”  
  [ops-sat-ad-benchmark-held-out-detection-results-jantar]

- [contested: calibration vs shift] Conformal methods offer marginal/dependence-aware tools; nonexchangeable examples show that target coverage can fail under drift.  
  > “Conformal prediction loses coverage ... far below the target 90% coverage level.”  
  [conformal-prediction-beyond-exchangeability]

- [contested: architecture vs evaluation] Deep models can be useful, but simple methods sometimes outperform and the correct next step is a frozen baseline ladder.  
  > “Simpler methods can sometimes outperform more complex DAD algorithms.”  
  [unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]
