# Cross-locus comparisons

## Tension 1: Detection targets versus the alert-budget frontier

- **Locus A** ([[interim-report-simultaneous-targets-vs-alert-budget]]) commits: 90–95% precision and recall are plausible only for a narrow, stable event family; they are not a defensible general target under realistic prevalence, early-warning timing, fixed alert budgets, and held-out transfer.
- **Locus B** ([[interim-report-prognostic-labels-vs-retrospective-anomaly-labels]]) commits: public datasets support retrospective anomaly detection, not general prognostic onset forecasting without independently timestamped mission events and a declared proxy-label protocol.
- **The cross-locus dynamic:** The alert-budget trade-off is even less identifiable when labels are retrospective fragments rather than true onset events. A high event-wise precision/recall result can describe detection of already-labeled abnormal segments while saying nothing about the lead-time and false-alarm burden of a warning system. Both investigators have medium-to-high confidence and would change position only with a large, independently labeled chronological dataset containing confirmed onset times and censored nominal exposure.
- **How the draft should engage this:** Define the alert unit and onset label before quoting any 90–95% target, and separate retrospective detection metrics from mission-level early-warning metrics in every table.

## Tension 2: Marginal conformal coverage versus held-out-domain validity

- **Locus A** ([[interim-report-conformal-coverage-under-mode-shift]]) commits: use dependence-aware conformalization for marginal chronological coverage, but do not claim 90–95% conditional cross-mode or cross-mission coverage without frozen data and an acceptable width budget.
- **Locus B** ([[interim-report-benchmark-validity-and-cross-mission-transfer]]) commits: public telemetry supports within-benchmark reproducibility and a feasible ESA-ADB mission-rotation experiment, but not a 90–95% held-out spacecraft/mission claim from published scores alone.
- **The cross-locus dynamic:** Conformal calibration can make a within-domain interval claim more honest, but it cannot manufacture the missing held-out mission, comparable onset labels, or representative mode/missingness episodes. The high-confidence transfer limitation therefore bounds the medium/high-confidence interval claim: 90–95% marginal coverage may be testable, while conditional cross-mission coverage is a separate hypothesis requiring an untouched domain and width constraint.
- **How the draft should engage this:** Recommend split, recency-weighted, and EnbPI-like methods as a calibration comparison, but gate any stronger claim on subgroup lower confidence bounds and normalized interval width on a frozen mission-level test.

## Tension 3: Context can reduce false alarms, but transfer requires causal timing

- **Locus A** ([[interim-report-command-context-transferability-and-leakage]]) commits: retain timestamped pre-warning command/mode/phase context as a controlled covariate, while excluding post-event or semantically opaque context until it survives latency shifts, ablations, permutation controls, and held-out testing.
- **Locus B** ([[interim-report-benchmark-validity-and-cross-mission-transfer]]) commits: mission-held-out robustness is not established because public resources lack a simultaneous untouched domain, representative event prevalence, and comparable operational semantics.
- **The cross-locus dynamic:** Context is the most plausible route to lower false alarms, yet it is also the feature family most dependent on mission semantics and prediction-time availability. Thus a context gain on OPS-SAT or ESA-ADB cannot be promoted to a transfer claim merely because it improves an in-domain score; the same missing semantics that block transfer also create leakage risk.
- **How the draft should engage this:** Make telemetry-only the primary result, define the feature clock, and treat context gains as secondary unless they survive one-cadence or operational-latency shifts and held-out-spacecraft evaluation.

## Tension 4: Calibration sophistication versus interval width and operational usefulness

- **Locus A** ([[interim-report-conformal-coverage-under-mode-shift]]) commits: proceed with conformal or dependence-aware calibration, accepting only methods whose frozen lower confidence bound reaches the target while high-risk subgroup coverage and median normalized width meet prespecified floors/budgets.
- **Locus B** ([[interim-report-simultaneous-targets-vs-alert-budget]]) commits: a Pareto frontier between precision, recall, and alert burden must be preregistered; the project should not tune toward 90–95% after seeing confirmation results.
- **The cross-locus dynamic:** Increasing interval coverage or warning recall can widen intervals or increase alerts, so a nominal 90–95% calibration number may worsen the operational burden that the alert-budget locus treats as decisive. The investigators converge on frozen threshold/calibration selection and confidence intervals, but the exact acceptable width and alert budgets remain open empirical quantities.
- **How the draft should engage this:** Evaluate coverage, interval width, recall, precision, and false alarms jointly on a predeclared Pareto frontier; never select a conformal decay, threshold, or cooldown using the confirmation set.

## Tension 5: Architecture complexity versus evidence quality

- **Locus A** ([[interim-report-evaluation-controls-before-architecture]]) commits: compact sequence models should remain preregistered challengers and not the next architectural bet until simple baselines win or lose on a frozen held-out domain with calibration and false-alarm controls.
- **Locus B** ([[interim-report-command-context-transferability-and-leakage]]) commits: context-conditioned models may materially reduce false alarms, but only prediction-time, semantically valid context should enter the primary result.
- **The cross-locus dynamic:** A complex sequence model may appear to add temporal/contextual value when the real improvement comes from a command proxy, preprocessing leakage, or a contaminated split. Conversely, a genuinely useful compact model could be missed if context is excluded entirely. The correct ordering is therefore not “deep model versus no context,” but a baseline ladder with telemetry-only and leakage-audited context variants before one compact sequence challenger.
- **How the draft should engage this:** Specify persistence/statistical, logistic/tree, residual, and calibrated interval baselines first; add one compact sequence model only after the feature clock, purging, and confirmation domain are frozen, and require paired event-level gains without calibration or alert-budget regression.

## Calibration synthesis

The strongest convergence is methodological: every investigator conditions a positive result on chronological/event-separated evaluation, prediction-time feature availability, frozen confirmation data, and explicit uncertainty. The most important unresolved variables are independent onset-event counts, mission-day exposure, synchronized mode/command semantics, and acceptable interval-width and alert budgets. The final draft should therefore recommend proceeding with a narrowed research claim and a preregistered benchmark—not promising a universal 90–95% result.

## Corpus-critic update

Adversarial searches did not find a public fleet-scale source with independently timestamped onset events, mission-day false-alarm exposure, and a held-out mission that would overturn the committed limitations. A new ESA-ADB preprint and an independent OPS-SAT held-out scorecard strengthen the baseline-first position: results vary sharply by mission and channel set, and event-wise false-alarm reporting exposes degenerate mission-spanning alerts. The narrow recommendation is therefore high confidence, while exact target ranges remain provisional until a frozen real-flight experiment is run. The official ESA on-board report was not counted because its public URL redirected to an authentication page.
