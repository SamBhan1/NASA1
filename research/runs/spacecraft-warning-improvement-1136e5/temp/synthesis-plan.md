# Synthesis plan

## Core thesis

Proceed, but narrow the project to a frozen, calibrated spacecraft anomaly-warning benchmark. The evidence supports 90–95% marginal interval coverage in a supported chronological domain and possibly 90–95% precision/recall for a narrow stable event family; it does not support a universal 90–95% result across warning skill, alert burden, calibration, and held-out mission robustness.

## The strongest argumentative beats

1. **The denominator is the result** — Draft A/C. Alert unit, event prevalence, exposure, cooldown, and lead time determine whether 90–95% means anything.
2. **Labels precede models** — Draft A/C. Operator-notification segments and one documented early-warning case do not automatically define physical onset or prognostic failure labels.
3. **Real flight data are available but bounded** — Draft B/C. OPS-SAT and ESA-ADB enable reproducible benchmarks; their splits and semantics do not establish cross-mission warning transfer.
4. **Calibration is conditional** — Draft A/C. Conformal methods are a strong layer for marginal chronological coverage, not a cross-mode or cross-mission guarantee.
5. **Baseline-first beats architecture-first** — all drafts. Use persistence, statistical, logistic/tree, residual, quantile/conformal, and one compact sequence challenger under identical frozen controls.
6. **The experiment must be falsifiable** — Draft C. Define pass/fail gates before confirmation; narrow or stop when labels, support, alert burden, coverage, or transfer fail.

## Section structure

Use the nine required H2 headings from `prompt-decomposition.json` in order.

## Per-section commitments

### Executive Recommendation
Commit to GO narrowly, NARROW the universal target, and define the single next experiment.

### What 90–95% Can and Cannot Mean
Separate interval coverage, warning recall, precision, calibration, false alarms, and domain robustness; include rare-event math and estimand definitions.

### Dataset and Evidence Assessment
Compare OPS-SAT, ESA-ADB, DTG, NASA/PDS, and the new held-out scorecard; distinguish real flight evidence from synthetic demo outputs.

### Model and Evaluation Improvements
Specify the baseline ladder, conformal/quantile layer, context ablations, event matching, and held-out domain rotation.

### Metric Trade-offs and Target Ranges
Give predeclared hypothesis ranges, confidence-bound requirements, width/alert budgets, and separate in-domain from transfer targets.

### Falsifiable Experiment Plan
Describe data contract, labels, chronological/purged splits, calibration, frozen confirmation, mission rotation, and analysis order.

### Implementation Changes
Translate the plan into files/modules: exposure time, event manifests, feature clock, missingness mask, calibration, confidence intervals, reporting, and tests.

### Risks and Stop Conditions
Name label, support, leakage, alert-budget, calibration, transfer, safety, and licensing stop conditions.

### Final Verdict
State GO narrowly; explain when to NARROW or NO-GO; emphasize that a truthful sub-90% result can still be valuable.

## Where drafts disagreed

- The contrarian draft treats high OPS-SAT scores as a plausible narrow target; commit to that only as a scoped hypothesis because the official split is selected and stratified-random.
- The drafts differ on Mission 3; commit to descriptive stress use unless label support is demonstrated.
- No draft supports the universal claim after controls; state that conclusion plainly rather than averaging the disagreement.

## Length target

- response_format: argumentative
- Pass 1 target: 7,500 words
- Pass 2 final target: 6,500–8,000 words, with redundancy removed
