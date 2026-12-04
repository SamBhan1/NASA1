# Command-Conditioned, Shift-Aware Telemetry Warning: A Benchmark-First Research Proposal

## Executive Recommendation

The strongest independent research opportunity is not to claim that a new neural network can predict spacecraft failure from public telemetry. The public evidence does not support that claim. Most accessible datasets label retrospective anomalies, not degradation trajectories, loss of function, component failure, or remaining useful life. Their strongest contribution is reproducibility: they make it possible to test whether a detector can issue a bounded warning before a labeled anomaly onset, while remaining calibrated when operating modes, missingness patterns, and spacecraft or mission domains change. That narrower question is both technically difficult and scientifically useful.

I recommend a 90-day benchmark study of calibrated anomaly-onset warning with four conditions: within-channel chronological testing, held-out-channel or subsystem testing where semantics permit, held-out-spacecraft or mission testing, and external-mission transfer. The study should begin with SMAP/MSL and Telemanom for reconstruction, use OPS-SAT-AD to stress missingness and fragment-level realism, and use the ESA anomaly corpus as the principal multi-mission stress test. ESA-AD/ESA-ADB is materially stronger than SMAP/MSL alone because it contains real telemetry from multiple missions, irregular sampling, gaps, changing mission phases, telecommands, rare nominal events, expert annotations, and event-oriented evaluation. Yet its anonymization and published within-mission emphasis prevent it from proving portable cross-mission calibration. [[interim-depth-investigation-benchmark-validity]] [[research-article]]

The proposed scientific contribution is therefore a benchmark and evaluation protocol, with modeling as a controlled component. A telemetry-only model must be compared with a command- or mode-conditioned model. The latter earns scientific status only if commands are available before the prediction timestamp, improve event-level warning under held-out modes or domains, and survive shuffled-command, time-shift, metadata-removal, and frozen-test controls. Conformalization should be used to produce uncertainty intervals or selective risk scores, not to turn anomaly labels into failure probabilities. Its validity must be assessed by operating mode, missingness regime, mission, coverage, interval width, abstention rate, and warning burden. [[command-conditioned-mode-aware-modeling]] [[conformal-calibration-under-operating-mode-shifts-and-missingness]]

The result should be judged useful even if the sophisticated model loses. A finding that a persistence, robust statistical, logistic/tree, or compact sequence baseline is better calibrated and produces fewer false alarms would directly answer an operationally relevant question. A publishable artifact would include frozen data manifests, leakage tests, event definitions, split generators, baselines, calibration reports, and negative results. The project should proceed only with the target rewritten as: *Can a telemetry detector retain calibrated, operationally bounded warning performance for labeled anomaly onset under operating-mode, missingness, and mission shift?* It should not call the output a physical-failure probability unless new labels establish that mapping. [[interim-prognostic-labels-and-public-spacecraft-telemetry]]

## NASA Need and Operational Value

NASA’s own systems-health and data-science programs make the mission value clear. NASA describes diagnostics and prognostics for spacecraft systems, uncertainty representation and management, resource-constrained prognostics, testbed development, human-machine interaction, verification and validation, and health-informed decision-making as active research areas. This places the problem at the intersection of mission operations, autonomy, uncertainty, and system assurance rather than treating it as a generic anomaly-detection benchmark. [[diagnostics-prognostics-group-nasa]]

NASA’s Data Sciences Group similarly frames the work as extracting actionable knowledge from engineering data, discovering precursors, filling gaps through virtual sensors, and monitoring systems whose physical models are too complex for real-time use. The historical emphasis on inductive monitoring, virtual sensing, and propulsion-system health management is especially relevant: a useful method must represent normal context, missing data, and the cost of missed or spurious alerts. The institutional need is not simply a higher F1 score. It is a health-monitoring aid that operators can interrogate, calibrate, and constrain. [[data-sciences-group-nasa]]

The systems-engineering evidence supports a broader interpretation of operational value. NASA guidance treats validation, verification, mission phases, modes, data requirements, lifecycle evidence, and configuration management as part of engineering credibility. A model that performs well on a random split but cannot explain the data provenance, prediction-time inputs, calibration set, intervention effects, and test boundary does not meet that standard. The relevant output is an evidence-bearing monitoring component, not an autonomous safety decision. [[expanded-guidance-for-nasa-systems-engineering-i]]

The fault-detection and response handbook makes the conditional nature of telemetry explicit. Detection logic depends on system state, mission phase, persistence, trigger configuration, and sometimes commanded state. The expected position of a valve, for example, is meaningful only relative to what the system was commanded to do. A detector that ignores that context can flag an intentional transient as abnormal; a detector that uses it carelessly can learn routine command sequences rather than degradation. The engineering premise for context conditioning is therefore strong, but it is not evidence that a public command feature is portable or available at inference time. [[fault-detection-and-response-sw-engineering-handbook-ver-d-global-site]]

The mission value can be stated as a decision-support problem. At a prediction origin (t), the system observes a history of telemetry, data-quality indicators, and any command or mode information that would truly be available by (t). It outputs either a predictive interval for future telemetry, a calibrated score for a pre-specified anomaly-onset event within horizon (H), or an abstention. Operators need to know four things: how often the warning is right, how long before the event it arrives, how often it interrupts nominal operations, and when the system refuses to make a strong claim. These quantities are more actionable than a retrospective label score.

This framing also explains why a benchmark-governance contribution is operationally valuable. Existing spacecraft monitoring is often organized around out-of-limits alarms, where a value leaving a nominal range triggers an alarm. That method is transparent and useful, but it may produce nuisance alerts under changing regimes and does not by itself quantify precursor warning. [[open-archive-toulouse-archive-ouverte-oatao]] A study that compares out-of-limits rules, persistence, statistical forecasts, and compact learned models under a fixed alert budget would establish whether added complexity buys usable warning. It would also show whether uncertainty estimation changes the alert policy rather than merely decorating a plot.

The need should not be overstated. NASA’s public pages establish active interest and mission relevance, not endorsement of this particular project or evidence that any proposed model is flight-ready. NASA’s civil-space shortfall process emphasizes that a shortfall identifies a technology area requiring further development; it does not imply that the solution, gap boundaries, or operational acceptance criteria are already known. That distinction supports a research study, but it requires discipline about what has and has not been demonstrated. [[civil-space-shortfalls]]

## Candidate Problem Comparison

The telemetry problem is attractive because it combines mission value, public-data access, and methodological depth. It is not automatically the highest-value NASA ML area in the abstract. The relevant comparison is which opportunity an independent researcher can investigate credibly in 3–12 months without private mission data. Scores below use a 1–5 scale, where 5 is strongest. “Neglectedness” means the gap between mission-relevant need and the quality of public evidence, not the absence of papers.

| Candidate problem | Mission value | Neglectedness | Public-data access | Feasibility | Technical depth | Publication potential | Rationale |
|---|---:|---:|---:|---:|---:|---:|---|
| Telemetry anomaly-onset warning with shift-aware calibration | 5 | 5 | 4 | 4 | 5 | 5 | High-value monitoring need; many papers but weak leakage and transfer evidence; multiple real public corpora; labels limit the claim but create a precise benchmark gap. |
| Onboard science-data triage and uncertainty-aware downlink selection | 4 | 4 | 3 | 3 | 5 | 4 | Important for bandwidth and autonomy, but mission-specific utility labels and downlink decisions are harder to reproduce independently. |
| Radiation-resilient/onboard ML under SWaP-C constraints | 5 | 4 | 2 | 2 | 5 | 4 | Strong deployment relevance, but credible radiation, hardware, and fault-injection evidence usually requires specialized facilities or mission access. |
| Lunar or planetary terrain-risk prediction | 5 | 3 | 4 | 3 | 5 | 4 | Public imagery and terrain data are available, but changing illumination, dust, sparse labels, and operational validation make a 90-day independent study difficult. NASA’s autonomous rover work demonstrates value, not a simple benchmark. [[super-intelligence-nasa]] |
| Space-weather impact prediction on spacecraft operations | 5 | 3 | 4 | 3 | 4 | 4 | Public space-weather observations are strong, but translating environmental forecasts into spacecraft subsystem events requires mission-specific causal linkage. |
| Personalized human-spaceflight health modeling | 5 | 4 | 2 | 2 | 5 | 4 | Important and technically rich, but privacy, small samples, clinical interpretation, and access constraints make independent reproducibility weak. |
| Planetary-protection contamination or sample-analysis detection | 5 | 4 | 2 | 2 | 5 | 4 | High consequence, but data are specialized and labels are tightly tied to instruments, laboratories, and mission protocols. |
| Mission telemetry metadata and data-quality interpretation | 4 | 5 | 4 | 4 | 4 | 4 | Very underexplored as a reproducibility problem; less direct than fault warning but could be a strong alternative if event labels prove unusable. |

Telemetry receives the highest combined score not because it is solved, but because it permits a meaningful negative-result study. Public data can support a reproducible investigation of split construction, event definitions, calibration, missingness, and domain shift. The same data cannot support every stronger claim. This is a productive asymmetry: the research question can be made narrower without becoming trivial.

The next-ranked alternative is metadata and data-quality interpretation. PDS documentation shows that engineering archives can encode time-ordered records, sampling rates, field formats, status flags, calibration values, and ancillary data. It also distinguishes raw bit streams, physical-unit values, and derived products. [[pds-data-set-information]] [[pds-standards-reference-120-2014-03-27]] That alternative could produce a valuable semantic and provenance benchmark. It becomes the better choice if the anomaly events in ESA-AD/OPS-SAT cannot be separated from regime changes, if command information is inaccessible, or if mission-held-out evaluation has too few events for stable uncertainty estimates.

The decision is therefore conditional. Telemetry warning is the lead project, but metadata quality is not a discarded side issue. It is one of the study’s measured variables and one of its fallback contributions. If the final benchmark demonstrates that physical semantics, mode labels, or event linkage are too weak for trustworthy warning, the project should pivot to a data-quality and semantic-interpretation benchmark rather than manufacture prognostic labels.

## Current Practice and State of the Art

The state of the art is best understood as a conflict between useful forecasting machinery and weak evaluation claims. Telemanom is the canonical reproducibility anchor. Its public repository provides code, experiments, labels, predictions, and a containerized path; it documents 55 SMAP channels, 27 MSL channels, 105 anomaly sequences, and hundreds of thousands of evaluated values. Its reported precision and recall establish a reconstruction target for a benchmark implementation. They do not establish cross-mission warning. [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]]

Telemanom’s design is also important for the proposed angle. It combines telemetry history with one-hot command context, motivated by the idea that normal behavior depends on commands sent to spacecraft modules. That is an engineeringly sensible conditional model. But SMAP/MSL timestamps, channel identities, physical units, and command semantics are anonymized or coarse. The repository documentation also exposes preprocessing that is unsuitable for a strict deployment evaluation, including scaling concerns tied to the test data. The correct use of Telemanom is to reproduce it, quarantine its original assumptions, and then rerun the task with training-only preprocessing and explicit temporal boundaries.

ESA-AD/ESA-ADB changes the evidence base. The corpus contains real telemetry from three ESA missions, with millions of points, irregular timestamps, varying sampling rates, communication gaps, concept drift across mission phases, telecommands, channel dependencies, and expert annotations. It separates anomalies, rare nominal events, and gaps more explicitly than many older anomaly corpora. Its evaluation is event-oriented and includes timing and affiliation concepts. These are substantial improvements over pointwise anomaly scoring. [[research-article]]

Yet the ESA benchmark also contains the strongest argument for narrowing the claim. Mission identities and physical semantics are anonymized to protect sensitive mission-specific information. One mission is excluded from the principal benchmark because of sparse or trivial anomalies and many gaps. The published experiments emphasize within-mission and mission-phase evaluation rather than a demonstrated leave-one-mission-out result. In the more difficult mission, the event count is small enough that several detectors fail once rare nominal events are separated. The benchmark is a serious stress-test foundation, not a completed proof of transfer.

OPS-SAT-AD provides another useful boundary. It contains 2,123 short fragments from nine channels, with missing readouts, gaps, changing sampling frequencies, and amplitude variation. Engineers supplied and reviewed annotations, and the release includes features and many baselines. But the standard 1,494/529 split is stratified random sampling of selected fragments, not a continuous chronological mission stream. It can evaluate robust fragment-level anomaly detection; it cannot by itself estimate false alarms per mission-day, time-to-warning, or held-out-mission calibration. [[the-ops-sat-benchmark-for-detecting-anomalies-in]]

The recent re-evaluation of spacecraft deep anomaly detection is the methodological counterweight to benchmark enthusiasm. It finds that reported performance is often overestimated, that point-adjusted or otherwise forgiving metrics can inflate scores, and that simpler methods can outperform deep models. It recommends leakage-resistant evaluation and better quality pre-split data. This does not invalidate all spacecraft anomaly research. It changes the burden of proof: a model must survive chronological, event-level, threshold-frozen, and domain-held-out tests before its score can be interpreted as operational evidence. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]]

The literature also includes a real-spacecraft-style early-warning case study using ARIMA, SARIMA, LSTM, and GRU forecasts with control limits. It reports a one-day advance alarm for a documented anomaly in a decommissioned satellite subsystem. That is a useful example of the desired workflow—forecast, compute residuals, compare with a threshold, and relate the first alarm to a mission-record event. But an offline one-event case study does not establish calibration, a false-alarm budget, mode-stratified reliability, or cross-mission transfer. It is evidence that a narrow warning target is concrete, not evidence that an unrestricted prognostic claim is ready. [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]]

The state-of-the-art contradiction is therefore not “deep learning versus classical methods.” It is “benchmark reproducibility versus operational validity.” The favorable side is right that public data, open implementations, event annotations, and multi-mission corpora make serious research possible. The skeptical side is right that benchmark scores can be inflated by splits, labels, point-adjustment, preprocessing, and mission-specific regularities. The reconciled position is to use the favorable resources under the skeptical protocol.

## Dataset and Feasibility Assessment

### SMAP/MSL and Telemanom

SMAP/MSL is the right first reconstruction dataset because it has a well-known public implementation and explicit anomaly sequences. Its value is reproducibility and comparability. Its limitations must be encoded in the dataset card: anonymized timestamps, anonymized channel names and units, channel-level streams rather than a fully semantically documented spacecraft record, coarse command context, and labels that mark anomalies rather than degradation or failure. A strict reimplementation must not reuse test-set scaling or any feature transformation learned from the evaluation period. The original data can be used to reproduce the published task, but the proposed benchmark must define a separate leakage-safe protocol.

### OPS-SAT-AD

OPS-SAT-AD is useful for missingness and fragment heterogeneity. Its nine channels, expert annotation process, variable segment lengths, gaps, and sampling changes create a realistic challenge for interval construction and abstention. It should not be used as evidence of mission-day alert burden without reconstructing a continuous timeline, and even then the selected-fragment sampling process must remain explicit. The standard random split should be reported only as a legacy reproduction condition, not as the primary result. [[the-ops-sat-benchmark-for-detecting-anomalies-in]]

### ESA-AD/ESA-ADB

ESA-AD/ESA-ADB is the principal candidate for domain-shift analysis. Its three real missions and operationally motivated annotation pipeline make held-out mission experiments conceivable. The main risks are anonymized semantics, incomplete command availability, mission selection, irregular sampling, gaps, concept drift, and small event counts in some evaluation partitions. The benchmark should report mission-level uncertainty rather than average results that hide a failing mission. A mission with too few anomalies should not be forced into a headline transfer score; it can be a qualitative or stress-test domain.

The evidence digest notes that the ESA dataset contains hundreds of telecommands and millions of executions, but only a small fraction directly relates to annotated anomalies or rare nominal events. The presence of commands is not equivalent to a usable command-conditioned feature. Before modeling, the study must audit whether a command is timestamped, whether its propagation and effect latency are known, whether it is available at the prediction origin, and whether the same representation exists across missions. [[research-article]]

### NASA PDS engineering telemetry

NASA PDS material offers a route to stronger physical semantics and provenance. PDS labels define content and bit-level file format; standards distinguish primitive bit streams, values converted to physical units, and derived products. That makes PDS engineering records attractive for a semantic-quality extension or a small physically interpretable case study. [[pds-data-set-information]] [[pds-standards-reference-120-2014-03-27]]

The cost is decoding and event linkage. An archive can document fields without documenting a failure endpoint, intervention, operator response, or censoring rule. PDS should therefore be used only when the data package can be tied to a pre-specified anomaly onset or operational event. Otherwise it is still valuable for testing whether metadata and unit-aware preprocessing affect transfer, but it cannot be silently converted into a prognostic dataset.

### Feasibility verdict

The minimum feasible data stack is: Telemanom for reproducibility; OPS-SAT-AD for missingness and fragment stress; ESA-AD/ESA-ADB for multi-mission and command-context investigation; and PDS-derived engineering data only if a documented event linkage can be established. All licenses, repository commits, downloads, checksums, and preprocessing decisions should be recorded. The public-data inventory must distinguish raw telemetry, engineered features, labels, commands, modes, and metadata rather than collapsing them into “the dataset.”

## Novelty and Contradiction Analysis

The novelty claim must be methodological and evaluative, not algorithmic. A new Transformer, SHAP visualization, synthetic anomaly injection, or conformal wrapper around an existing detector is not sufficient by itself. The exact contribution is the combination of a bounded target, conditional context tests, shift-aware uncertainty evaluation, and a frozen, leakage-resistant benchmark ladder.

| Closest line of work | What it establishes | What it does not establish | Proposed difference |
|---|---|---|---|
| Telemanom and related LSTM thresholding | Forecasting residuals with dynamic thresholds can detect labeled spacecraft anomalies; command context is a plausible input. [[github-khundmantelemanom-a-framework-for-using-lstms-to-detect-anomalies-in-mult]] [[detecting-spacecraft-anomalies-using-lstms-and-nonparametric-dynamic-thresholdin]] | Portable calibration, mission-held-out warning, or physical-failure probability. | Reproduce with training-only preprocessing, event separation, explicit command ablations, and domain-held-out tests. |
| ESA-ADB | Multi-mission real telemetry, expert annotations, gaps, drift, rare nominal events, and event-oriented metrics are feasible. [[research-article]] | Leave-one-mission-out calibrated warning and semantically portable command conditioning. | Use ESA data as a transfer stress test with mission-level uncertainty and frozen confirmation domains. |
| OPS-SAT-AD | Real-flight fragment anomaly detection with missingness and expert review. [[the-ops-sat-benchmark-for-detecting-anomalies-in]] | Chronological mission-day alert burden or mission-held-out calibration. | Treat random fragments as a secondary reproduction and build chronological/event-level alternatives only where justified. |
| Deep anomaly-detection re-evaluation | Published performance can be overstated; simple baselines can win. [[unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft]] | A complete protocol for command context plus conditional calibration. | Make leakage tests, alert burden, calibration, and negative results first-class outputs. |
| Conformal time-series forecasting | Forecast intervals can be calibrated under stated assumptions or dependence-aware approximations. [[conformal-time-series-forecasting]] [[conformal-prediction-beyond-exchangeability]] | Generic guarantees under mode shifts, interventions, missingness, and anomaly onset. | Measure groupwise coverage and interval utility under those exact shifts; use abstention when validity is doubtful. |

The first major tension is between conformal guarantees and non-exchangeable operations. Conformal methods are attractive because they can wrap a forecaster and produce finite-sample or approximate coverage statements under assumptions. Time series, however, are dependent; spacecraft data have operating modes, drift, missingness, interventions, and selection effects. Work on conformal prediction beyond exchangeability shows that coverage can degrade under distributional change and that weighting or change-point-aware strategies are needed. [[conformal-prediction-beyond-exchangeability]] The spacecraft-specific calibration analysis therefore supports only a conditional yes: mode-conditional, recency-weighted, missingness-aware, or dependence-aware conformalization may help, but ordinary split conformal must not be treated as automatically valid. [[conformal-calibration-under-operating-mode-shifts-and-missingness]]

The second tension is between commands as signal and commands as confounding. NASA engineering guidance makes the conditional expectation premise credible; Telemanom shows that command features can be included. But commands may be delayed, unavailable, anonymized, mission-specific, or issued in response to an already observed precursor. They may identify routine sequences rather than a portable fault mechanism. Therefore, a command-conditioned gain is interesting only if it survives command shuffling, time shifting, masking after the forecast origin, held-out-mode testing, mission identity removal, and external transfer. [[command-conditioned-mode-aware-modeling]]

The third tension is between anomaly labels and prognostic targets. Curated anomaly intervals can support anomaly detection and perhaps a narrowly defined warning of anomaly onset. They do not automatically encode degradation, failure, severity, remaining useful life, or censoring. The label analysis is decisive here: the claim must be rewritten to anomaly-onset warning unless an independent dataset supplies a documented endpoint and pre-event timing. [[interim-prognostic-labels-and-public-spacecraft-telemetry]]

The fourth tension is between a model contribution and a data-curation contribution. The strongest work may be a benchmark that reveals that no model currently meets a useful alert burden across missions. That is not a failure of the study. It is a result about the validity of a common research claim. The research should therefore pre-specify that a simple method winning, conformal intervals becoming too wide, or command gains disappearing are publishable outcomes.

## Recommended Research Specification

### Target and prediction origin

Define the primary target as a labeled anomaly-onset event, not failure. For each event (e), establish an onset time (t_e) from the released annotation or a documented mission record. At each prediction origin (t), predict whether an event will begin in a horizon (H), for example 1 hour, 6 hours, or 24 hours after a minimum lead-time buffer. The buffer prevents a model from receiving measurements already inside the annotated event. If the source’s sampling cadence is incompatible with a fixed physical horizon, report the horizon in source-native time and harmonize only after documenting the conversion.

Separate four event classes wherever labels permit: nominal regime changes, abrupt anomalies, gradual precursors, and sensor-like or data-quality faults. If the dataset does not support that taxonomy, mark the class as unknown rather than infer it from residual magnitude. A model can be good at detecting a communication gap while being poor at detecting a subsystem precursor. The benchmark must not pool these into a single “failure” class.

### Inputs and command conditioning

The baseline input is a time-ordered telemetry window with missingness masks, time deltas, channel identity only when legitimately available, and data-quality indicators. The contextual input adds commands or mode labels only if the audit confirms prediction-time availability. A second contextual model uses an inferred mode derived from telemetry or mission metadata, clearly distinguishing it from actual command conditioning.

The hypothesis is directional and falsifiable: *after leakage-safe chronological training, command- or mode-conditioned models reduce false alarms or improve event-level warning at matched recall and matched alert budget on held-out modes or domains, without losing calibration.* A null result is meaningful. If a telemetry-only model matches or beats the contextual model on held-out domains, the project should conclude that context was redundant, nonportable, or confounded in the available public data.

### Uncertainty outputs

The forecasting branch predicts a point estimate and a quantile or conformalized interval for each selected channel. The event branch maps forecast residuals, context, and missingness into a risk score for the defined anomaly-onset horizon. These outputs must remain separate. Interval coverage answers whether future telemetry lies inside a set; event-risk calibration answers whether cases assigned 0.2 risk contain approximately 20% events under a defined population. Neither output is a calibrated physical-failure probability without a failure label.

Use a small method ladder: residual quantiles from training data; split conformal under a strict chronological calibration block; recency-weighted or mode-conditional conformalization; and a dependence-aware method such as an ensemble bootstrap or EnbPI-style baseline when implementation is feasible. The study should not promise finite-sample guarantees under spacecraft drift. It should report empirical conditional coverage and the assumptions under which each method is interpreted. [[conformal-time-series-forecasting]] [[conformal-prediction-beyond-exchangeability]] [[conformal-prediction-interval-for-dynamic-time-series]]

### Four evaluation settings

1. **Within-channel chronological:** train on early nominal and labeled history, calibrate on a later block, and test on the final untouched period. Event windows must not cross the split.

2. **Held-out-channel or subsystem:** hold out channels or semantically related groups where the dataset supports a meaningful grouping. If channel identity is anonymized and no relation can be established, mark this setting unavailable rather than pretending channels are exchangeable.

3. **Held-out-spacecraft or mission:** train and calibrate on one or more spacecraft or missions and test on a fully unseen domain. Preprocessing, feature selection, imputation, normalization, command encoding, and calibration must be fit without touching the test domain.

4. **External-mission transfer:** train on one corpus or mission family and test on another. Because semantics may not align, use only portable features or a documented mapping. A failed transfer result is central evidence, not a nuisance.

Each setting must have a frozen confirmation test set. Hyperparameters, thresholds, calibration choices, and feature decisions are frozen before it is opened. Repeated tuning against the external test set is prohibited.

## Evaluation and Anti-Leakage Protocol

The protocol is the principal contribution. Every experiment should begin with a data lineage record: source version, download checksum, time zone or timestamp handling, channel mapping, unit conversion, resampling, gap policy, label source, event boundary, and intervention or maintenance knowledge. The PDS standards distinction between raw bits, physical units, and derived products is a useful template for preserving provenance. [[pds-standards-reference-120-2014-03-27]]

### Splitting rules

Use chronological splits at the mission, spacecraft, and event level. No window from the same event may appear in both training and test. If an event has a precursor region, place the entire precursor and post-event buffer on one side. If maintenance or command sequences reset the data-generating process, record them as boundaries and run an ablation that excludes or stratifies them. Do not shuffle fragments unless reproducing a legacy result, and never present a random fragment split as operational evidence.

### Preprocessing rules

Fit normalization, imputation, feature selection, dimensionality reduction, and calibration only inside the training or calibration partition. Missingness is a feature, not merely a nuisance: the model should distinguish a physical sensor value from an absent readout, communication gap, stale value, and imputed value. A preprocessing pipeline that fills gaps with future information is a hidden forecaster and must be prohibited.

### Leakage canaries

The study should include tests designed to make leakage visible:

- label-shuffle tests, which should remove event-level skill;
- time-shift tests, which should eliminate a genuine pre-event signal when commands or labels are shifted beyond the forecast origin;
- future-feature canaries, which should produce suspiciously high results if the split is contaminated;
- event-identity and neighboring-window checks, which should detect repeated fragments;
- command shuffling and command time shifts, which should remove any valid incremental command signal;
- mission-identity masking, which should reveal whether transfer depends on a domain shortcut;
- metadata removal, which should distinguish physical telemetry signal from channel or mission identifiers.

Any positive detector that also performs well on a label-shuffle or future-feature canary is invalid. Any command gain that survives true command removal but not time shift is likely a timestamp or sequence artifact. These tests should be automated and reported before model comparisons.

### Alert policy and metrics

Set the operational alert budget before model selection, such as a maximum number of alerts per mission-day or per 30-day evaluation period. The exact value should be sensitivity-analyzed, not optimized after seeing test results. Report event-level precision-recall, missed-event rate, false alarms per mission-day, median and distribution of time-to-warning, alert persistence, coverage, interval width, selective risk, and abstention rate. Include confidence intervals from event- or mission-level resampling, not only point estimates over telemetry rows.

Calibration must be reported globally and conditionally: by operating mode, missingness quartile, mission phase, channel family, event class, and held-out domain. A model with 90% pooled coverage but 50% coverage on an unseen mode is not reliable for the intended use. Similarly, a risk score with good calibration on abundant nominal events but no calibration information for rare anomalies should be described as unstable.

The primary comparison should use a fixed alert budget and a fixed warning horizon. Secondary analyses can show threshold curves. This avoids selecting a threshold that looks good only because the test base rate is unrealistically high, as in a fragment dataset with an approximately 20% anomaly proportion. [[the-ops-sat-benchmark-for-detecting-anomalies-in]]

### Baselines

The baseline suite should include out-of-limits thresholds, persistence rules, last-value and seasonal persistence, robust rolling statistics, ARIMA or state-space forecasting where feasible, logistic regression or a tree model on residual and missingness features, a Telemanom-style LSTM residual detector, a quantile forecaster, a conformalized interval method, and one compact sequence model. The point is not to create a large leaderboard. It is to determine which added component changes the operational curve.

The compact sequence model must be resource-profiled: parameter count, memory, inference latency, arithmetic cost, and whether it can run on a representative ground or onboard-like environment. Resource constraints are an explicit NASA prognostics research area, but a desktop inference time is not evidence of onboard suitability. [[diagnostics-prognostics-group-nasa]]

### Required ablations

At minimum, report telemetry-only; telemetry plus missingness; telemetry plus inferred mode; telemetry plus actual command context; commands or mode alone; commands shuffled; commands time-shifted; context masked after the prediction origin; no mission identity; no metadata; no conformalization; global conformalization; mode-conditional conformalization; recency-weighted conformalization; and no-abstention versus selective abstention. Also ablate gap imputation, resampling, event-buffer length, and forecast horizon.

The ablation logic separates three claims that are often conflated. First, does context improve prediction? Second, does conformalization improve interval honesty or alert selection? Third, does either component transfer? A component can answer yes to the first and no to the third. That is a scientifically important boundary condition.

## Risks, Threats to Validity, and Stop Conditions

The largest risk is target inflation. Calling anomaly onset “degradation” or “failure” would exceed the labels. The stop condition is simple: if no dataset supplies an auditable endpoint, censoring rule, and precursor relation, the report must use anomaly-onset language throughout. [[interim-prognostic-labels-and-public-spacecraft-telemetry]]

The second risk is inadequate domain support. The public corpus may contain multiple missions but too few events per mission for stable calibration. If mission-level confidence intervals are unusably wide, the study should report transfer as exploratory and pivot its primary contribution to benchmark validity and uncertainty diagnostics. It should not average away a mission that fails.

The third risk is semantic mismatch. ESA anonymization protects sensitive information but removes channel names, timelines, measured-value types, and mission-specific matching. A model can be evaluated on portable numerical behavior but cannot make strong physical or causal claims. The dataset card must state which features are semantically meaningful and which are anonymous identifiers. [[research-article]]

The fourth risk is command confounding. Commands can be issued in response to operator suspicion, can define the mission phase, or can create the expected transient that the detector flags. The stop condition for the command sub-hypothesis is failure of prediction-time availability, disappearance of gain under time-shift and held-out-domain controls, or degradation of calibration at unseen modes. In that case, retain the telemetry-only benchmark and report commands as an unavailable or nonportable feature.

The fifth risk is vacuous uncertainty. A conformal interval can achieve nominal coverage by becoming so wide that it gives no useful information. Stop or narrow the claim if groupwise coverage is poor, if intervals expand beyond mission-useful ranges, if abstention dominates all alerts, or if calibration is obtained only on the same regime used to tune the threshold. The conformal literature’s assumptions about exchangeability or weak dependence must be treated as assumptions to test, not guarantees to quote out of context. [[conformal-prediction-beyond-exchangeability]]

The sixth risk is false operational realism. A one-day warning on a decommissioned satellite case study is not a mission operations demonstration. Offline evaluation is acceptable and necessary, but it must be described as offline. No result should imply NASA endorsement, clinical or safety validity, or flight readiness. [[satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data]]

Security and ethics risks are modest but real. Public telemetry may reveal mission-specific operations, and command logs can be sensitive even when anonymized. Do not attempt re-identification, reverse engineer protected mission semantics, or publish operationally sensitive command sequences. The benchmark should prefer released data, respect licenses, and include a statement that the model is a research aid rather than an authority for spacecraft control.

## Execution and Reproducibility Plan

### First 30 days: freeze the question and rebuild the baselines

Week 1 should produce the data card, target definition, event taxonomy, split specification, and a table of which fields are available at prediction time. The team should register the exact versions of Telemanom/SMAP/MSL, OPS-SAT-AD, and ESA-AD/ESA-ADB used in the study. It should decide the native horizons and document any resampling.

Weeks 2–3 should implement chronological and event-separated split generators; persistence, out-of-limits, robust statistical, logistic/tree, ARIMA or state-space, and Telemanom-style baselines; and automated leakage canaries. Reproduce one or two legacy results only to confirm that the data were interpreted correctly. Do not tune the new protocol to match the legacy score.

Week 4 should produce a first baseline report with event counts, base rates, missingness, mode or command availability, false alarms per mission-day where possible, and calibration plots. The go/no-go checkpoint is data validity, not model performance: if the events cannot be separated from the forecast origin or if the test domains are not identifiable, revise the target immediately.

### Days 31–90: run the conditional benchmark

Days 31–45 should implement the telemetry-only and command/mode-conditioned variants, with all preprocessing fit inside training data. Include shuffled and time-shifted context controls from the beginning. Use a frozen validation domain for design choices and hold back the confirmation domain.

Days 46–60 should implement conformal and quantile uncertainty layers. Compare global, recency-weighted, and mode-conditional calibration, and measure coverage and interval width by mode, missingness, and domain. Add selective prediction and abstention. Do not describe nominal coverage as a guarantee if the deployment distribution is non-exchangeable.

Days 61–75 should run the four evaluation settings. Use mission-level resampling and record failures rather than excluding them. If the external transfer sample is too small, present it as a stress test with uncertainty, not as a universal estimate.

Days 76–90 should open the frozen confirmation set, compute the pre-registered metrics, and write the negative-result map. The primary paper figures should be an evaluation ladder, alert-budget curves, conditional calibration plots, and an ablation table. A model leaderboard should be secondary.

### Six to twelve months

Months 4–6 should extend the best-supported target to one additional physically documented telemetry source if available, or build the metadata/data-quality benchmark if semantic weakness dominates. A mission collaborator could validate event definitions and intervention boundaries, but collaboration is not required for the initial public benchmark.

Months 7–9 should study robustness to drift and missingness more deeply, including simulated but clearly labeled missingness patterns derived from observed gaps. Synthetic anomalies may be used only as a controlled robustness experiment, never as evidence of real-fault performance.

Months 10–12 should package the code, download scripts, dataset cards, model cards, experiment registry, split manifests, checksums, environment lockfile, results tables, uncertainty report, and limitation statement. The final artifact should make it easy for another researcher to reproduce both the strongest result and the failure cases.

## Evidence That Would Change the Recommendation

The recommendation would become stronger—moving toward GO for a broader prognostic claim—if an independently curated public corpus provided stable spacecraft and subsystem identity, physical units, synchronized telemetry and commands, documented interventions, a real degradation or failure endpoint, censoring rules, precursor timing, enough independent events, and a frozen mission-held-out test. An independent team would need to reproduce the result without access to the original tuning process.

The command-conditioned component would gain support if its features were demonstrably available before the alert, if the gain persisted after telemetry history and missingness were controlled, if shuffled and time-shifted commands removed the gain, if held-out modes or spacecraft benefited, and if the advantage reduced false alarms at the same warning recall. It would lose support if gains appeared only in random fragment splits, required mission identity, or vanished on external transfer.

The conformal component would gain support if groupwise coverage remained near target across operating modes, missingness regimes, mission phases, and at least one unseen domain while intervals stayed narrow enough to support an alert policy. It would lose support if first unseen modes caused severe undercoverage, if intervals became operationally vacuous, or if calibration was achieved only by using future or test-domain information.

The entire telemetry recommendation would change to NO-GO if every public dataset failed to support a bounded anomaly-onset target, if all held-out-domain results were indistinguishable from a trivial baseline with unacceptable alert burden, or if event counts made uncertainty reporting meaningless. In that case the best next candidate would likely be mission telemetry metadata and data-quality interpretation, where PDS provenance and semantic labels are themselves the research object.

## Final Verdict

**NARROW — proceed only after changing the scope to calibrated, anomaly-onset warning under chronological, event-separated, mode/missingness-shift, and mission-held-out evaluation.** Treat command conditioning as a falsifiable ablation and conformalization as a conditional uncertainty layer. Do not claim degradation prediction, physical-failure probability, NASA endorsement, operational readiness, or safety validity without new labels and mission-level validation.
