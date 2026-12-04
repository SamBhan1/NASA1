# Cross-locus comparisons

## Tension 1: Benchmark reproducibility versus operational validity

- **Locus A** ([[interim-depth-investigation-benchmark-validity]]) commits: public benchmarks support reproducible robustness and transfer studies, but not an unqualified cross-mission early-warning claim; confidence high.
- **Locus B** ([[interim-prognostic-labels-and-public-spacecraft-telemetry]]) commits: public labels support anomaly detection and bounded anomaly-onset warning, not unqualified degradation or failure forecasting; confidence high (0.88).
- **The cross-locus dynamic:** Both positions narrow the original claim, but the label analysis is stricter: even a valid benchmark split cannot create a prognostic target that the labels do not encode. Benchmark rigor is necessary but not sufficient for failure prediction.
- **How the draft should engage this:** Frame the contribution as calibrated anomaly-onset warning and evaluation governance, explicitly refusing degradation or physical-failure claims.
- **Calibration:** Both positions would change only if public data provide reliable precursor timing, intervention/censoring information, and mission-held-out labels.

## Tension 2: Command context as signal versus command context as confounding

- **Locus A** ([[command-conditioned-mode-aware-modeling]]) commits: commands and modes likely add signal, but only under leakage-safe held-out-domain tests; narrow GO, confidence 0.72.
- **Locus B** ([[interim-depth-investigation-benchmark-validity]]) commits: anonymization, weak command correlation, and distribution shift limit transfer claims.
- **The cross-locus dynamic:** Command conditioning is promising precisely where benchmark validity is weakest. It may reduce false alarms during expected transitions, but it may also encode mission-specific shortcuts or use information unavailable at prediction time.
- **How the draft should engage this:** Make command/mode conditioning an ablation and falsifiable sub-hypothesis, not a guaranteed feature or core assumption.
- **Calibration:** The command-mode investigator would change position if metadata-removal and shuffled-command tests show no portable benefit; benchmark evidence would strengthen if held-out-mode performance improves without leakage.

## Tension 3: Conformal guarantees versus non-exchangeable spacecraft operations

- **Locus A** ([[conformal-calibration-under-operating-mode-shifts-and-missingness]]) commits: conformalized uncertainty is a conditional yes only with shift-aware and missingness-aware evaluation.
- **Locus B** ([[interim-prognostic-labels-and-public-spacecraft-telemetry]]) commits: anomaly intervals do not establish calibrated failure probabilities or time-to-failure.
- **The cross-locus dynamic:** Calibration can make forecast uncertainty more honest, but it cannot solve target ambiguity. Prediction-interval coverage and event-risk calibration must be reported separately.
- **How the draft should engage this:** Evaluate interval coverage, sharpness, selective abstention, and event-level warning metrics while avoiding the phrase “failure probability” unless labels support it.
- **Calibration:** Both positions would change with evidence that mode-conditional conformal methods preserve coverage and that event labels map to a defined, pre-specified warning target.

## Tension 4: A publishable research contribution versus a data-curation contribution

- **Locus A** ([[interim-depth-investigation-benchmark-validity]]) supports rigorous robustness and transfer studies.
- **Locus B** ([[interim-prognostic-labels-and-public-spacecraft-telemetry]]) indicates that the strongest limitation may be labels, event definitions, and censoring rather than model architecture.
- **The cross-locus dynamic:** The project may be more scientifically valuable as a leakage-resistant benchmark and evaluation protocol than as a new forecasting model. A modest model that exposes failure modes could be a stronger result than a complex model with inflated metrics.
- **How the draft should engage this:** Define success as a trustworthy benchmark, calibrated warning protocol, and negative-result map, with model improvement as secondary.
- **Calibration:** The recommendation should change toward NO-GO only if no public dataset can support a bounded anomaly-onset target or reproducible held-out evaluation.

## Step 8 targeted gap-fill: cc-1 and cc-2

The adversarial search for a public failure/degradation-labeled telemetry corpus (cc-1) and for NASA-primary mission records with auditable precursor, intervention, recovery, censoring, and loss-of-function timelines (cc-2) found no qualifying source. Accessible NTRS API results were broad telemetry/anomaly records or metadata, while targeted NTRS search pages were login-redirected; NASA PDS material did not supply the requested event linkage. This strengthens, rather than overturns, the high-confidence position that the public evidence supports bounded anomaly-onset warning and benchmark governance, not unqualified degradation/failure forecasting.

## Step 8 targeted gap-fill: cc-3 and cc-4

- **cc-3 independent verification:** The 2024 spacecraft-telemetry re-evaluation strengthens the leakage concern: reported deep-model scores can be overstated, simpler methods can win, and pre-split/leakage-resistant evaluation is needed. ESA-ADB supplies a substantial multi-mission corpus and operationally motivated evaluation, but its published results do not establish leave-one-mission-out transfer. OPS-SAT uses a stratified random fragment split (1,494/529), so it cannot serve as chronological or mission-held-out evidence.
- **cc-4 command/mode verification:** ESA-ADB contains many telecommands and rare nominal commanded events, but anonymization removes mission-specific semantics and the paper does not establish prediction-time command availability or portable command-conditioned gains. OPS-SAT does not provide a comparable command/mode protocol and notes weak command-channel correlation in SMAP/MSL.
- **Updated confidence:** No overturning source was found. The benchmark-validity position is strengthened for a leakage-resistant held-out-mission study; command/mode conditioning remains a narrow, falsifiable ablation requiring shuffled-command, time-shift, held-out-mode/spacecraft, and external-mission tests.
