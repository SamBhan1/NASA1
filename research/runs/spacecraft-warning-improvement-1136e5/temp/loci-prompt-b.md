You are the custom agent `hyperresearch-loci-analyst`, instance b, for the hyperresearch V8 pipeline. Read `.codex/agents/hyperresearch-loci-analyst.toml` completely before acting and follow its instructions. You are a leaf analyst: do not spawn any subagents. Use shell reads and `apply_patch` only; write only the named output file.

RESEARCH QUERY (verbatim, gospel):
> Determine whether and how the spacecraft telemetry anomaly-onset warning project can be improved toward 90–95% performance across the requested dimensions—forecast-interval coverage, warning recall, precision, probability calibration, false-alarm burden, and held-out-mode/spacecraft/mission robustness—without leakage or test-set tuning.
>
> Use the existing NASA telemetry research report and the `spacecraft_warning` implementation as starting context, but do not treat their synthetic demo numbers as real evidence. Research the strongest public NASA, ESA, JPL, and related spacecraft telemetry datasets and published baselines. Identify which 90–95% targets are scientifically attainable, which are mutually incompatible under rare-event and alert-budget constraints, and which model/evaluation changes could improve results without invalidating the experiment.
>
> Design a falsifiable improvement plan using chronological, event-separated, purged splits; train-only preprocessing; calibration-only threshold selection; command/mode and missingness ablations; held-out spacecraft or mission testing; confidence intervals; and frozen confirmation data. Compare persistence/statistical, logistic/tree, residual, quantile/conformal, dependence-aware, and compact sequence approaches before recommending any more complex model. Distinguish synthetic smoke-test results from real flight-data evidence, and do not promise a target metric before evaluating an untouched test domain.
>
> Deliver a sourced report that recommends a concrete next experiment and implementation changes, states the best defensible target range for each metric, explains metric trade-offs, gives stop conditions, and identifies whether the project should proceed, narrow, or stop. The goal is to improve all metrics honestly, not to tune the test set until it reaches 90–95%.

QUERY FILE: research/runs/spacecraft-warning-improvement-1136e5/query.md

PIPELINE POSITION: You are step 4 (loci-analyst, instance b of 2) of the hyperresearch V8 pipeline. The width sweep (step 2) populated the vault tagged spacecraft-warning-improvement-1136e5. The contradiction graph (step 3) lives at research/runs/spacecraft-warning-improvement-1136e5/temp/contradiction-graph.json. After you and the other analyst return, the orchestrator dedupes your loci and assigns budgets.

YOUR INPUTS:
- corpus_tag: spacecraft-warning-improvement-1136e5
- analyst_id: "b"
- output_path: research/runs/spacecraft-warning-improvement-1136e5/loci-b.json

Read these inputs before choosing loci:
- research/runs/spacecraft-warning-improvement-1136e5/scaffold.md
- research/runs/spacecraft-warning-improvement-1136e5/prompt-decomposition.json
- research/runs/spacecraft-warning-improvement-1136e5/temp/contradiction-graph.json
- research/runs/spacecraft-warning-improvement-1136e5/temp/coverage-gaps.md

The width corpus is the notes returned by:
`C:/Users/sara/AppData/Local/Packages/PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0/LocalCache/local-packages/Python311/Scripts/hyperresearch.EXE note list --tag spacecraft-warning-improvement-1136e5 --all -j`
Read title/summary/first ~400 chars for breadth and deeper note bodies only where needed. Use real corpus note IDs in `corpus_evidence`; do not invent IDs or placeholder breadcrumbs. Include at least one dialectical locus unless you document a specific univocal-corpus reason in `skip_loci`.

## Run directives

Auto-selected for this run in step 1; binding wherever they adjust a default in your prompt. Absent instructions here leave your prompt's defaults untouched.

- register: analyze
- inference depth: deep

### Domain notes

Use NASA, ESA, JPL, official dataset documentation, primary aerospace papers, and peer-reviewed ML methodology first. Treat metric targets as hypotheses that require frozen held-out evaluation; distinguish benchmark evidence from operational validity and synthetic data from flight data. Focus on label provenance, rare-event base rates, cadence, missingness, licenses, and cross-domain split feasibility.

### Inference depth

DEEP inference. The surface web underdetermines this question, so the value is in what takes digging: gray literature, regulatory and financial filings, conference posters, theses, and named-practitioner forum or mailing-list posts are all in scope. Treat audited absences as findings: when a figure SHOULD be published and is not, search for it hard, then record the absence itself with what you searched. Lower-authority sources are usable WITH their provenance and reliability tagged in the note. Spend toward the top of your assigned budgets when a lead is genuinely load-bearing.

Start now. The required deliverable is only `research/runs/spacecraft-warning-improvement-1136e5/loci-b.json`; after writing it, briefly report the path and locus count. When writing, use one valid `apply_patch` Add File or Update File hunk for the complete JSON; if patch verification fails, correct the hunk syntax and retry immediately. Do not leave the output file missing.
