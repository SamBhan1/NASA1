# HyperResearch Scaffold

## User Prompt (VERBATIM — gospel)

Determine whether and how the spacecraft telemetry anomaly-onset warning project can be improved toward 90–95% performance across the requested dimensions—forecast-interval coverage, warning recall, precision, probability calibration, false-alarm burden, and held-out-mode/spacecraft/mission robustness—without leakage or test-set tuning.

Use the existing NASA telemetry research report and the `spacecraft_warning` implementation as starting context, but do not treat their synthetic demo numbers as real evidence. Research the strongest public NASA, ESA, JPL, and related spacecraft telemetry datasets and published baselines. Identify which 90–95% targets are scientifically attainable, which are mutually incompatible under rare-event and alert-budget constraints, and which model/evaluation changes could improve results without invalidating the experiment.

Design a falsifiable improvement plan using chronological, event-separated, purged splits; train-only preprocessing; calibration-only threshold selection; command/mode and missingness ablations; held-out spacecraft or mission testing; confidence intervals; and frozen confirmation data. Compare persistence/statistical, logistic/tree, residual, quantile/conformal, dependence-aware, and compact sequence approaches before recommending any more complex model. Distinguish synthetic smoke-test results from real flight-data evidence, and do not promise a target metric before evaluating an untouched test domain.

Deliver a sourced report that recommends a concrete next experiment and implementation changes, states the best defensible target range for each metric, explains metric trade-offs, gives stop conditions, and identifies whether the project should proceed, narrow, or stop. The goal is to improve all metrics honestly, not to tune the test set until it reaches 90–95%.

## Run config

- vault_tag: `spacecraft-warning-improvement-1136e5`
- query_file_path: `research/runs/spacecraft-warning-improvement-1136e5/query.md`
- modality: synthesize / evaluate
- wrapper requirements: cited report with final verdict; distinguish implementation smoke tests from real-dataset evidence

## Tier rationale

This is a full research run because it requires evidence synthesis, competing metric objectives, dataset assessment, and a defended recommendation about attainable performance. The response format is argumentative because the report must resolve whether 90–95% targets are compatible and specify a falsifiable next experiment.
