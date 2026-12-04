# NASA1: machine-learning research for spacecraft and lunar missions

A research workspace for finding and testing machine-learning problems that NASA missions actually need and that one person can study reproducibly with public data. It holds two evidence-reviewed research reports and one working prototype. Each project ships with a written boundary on what it does and does not claim.

> **Research only.** Nothing here is flight software, a certification tool, or connected to any operational system. Results are labelled by where they came from: synthetic data, public data, or literature review.

## What's in it

| Path | What it is |
|---|---|
| [`lunar_terrain_risk/`](lunar_terrain_risk/) | **Prototype.** Hazard maps for lunar landing built from one orbital image, with a conformal bound on the *false-safe* rate (calling hazardous ground safe) that is meant to hold at low sun (≤ 10°). Includes the code, tests, preregistration, claim ledger and a paper outline. Results so far are synthetic. |
| [`research/notes/final_report_nasa-telemetry-ml-6cb84e.md`](research/notes/final_report_nasa-telemetry-ml-6cb84e.md) | **Report.** Is "predict spacecraft subsystem degradation from telemetry" a credible public-data project? Verdict: *narrow it*. Public datasets label anomaly intervals, not degradation or failure, so the defensible study is calibrated warning of a defined anomaly onset under chronological, mode-shift and mission-held-out evaluation. |
| [`research/notes/final_report_spacecraft-warning-improvement-1136e5.md`](research/notes/final_report_spacecraft-warning-improvement-1136e5.md) | **Report.** An audit of the spacecraft-warning prototype and a plan to make it leakage-resistant. It explains what a "90–95%" target can mean (interval coverage, recall, precision, calibration, false-alarm burden, held-out robustness) and lays out a frozen scorecard with ESA-AD as the main benchmark and OPS-SAT-AD as a secondary one. |
| [`research/notes/`](research/notes/) (other files) | Interim analyses behind the reports: benchmark validity, prognostic vs anomaly labels, conformal coverage under mode shift and missing data, and command-context leakage. |
| [`research/runs/`](research/runs/) | Per-run records from the research pipeline: query decomposition, critic findings, citation checks, and patch and polish logs. |
| [`prompts/END_TO_END_RESEARCH_PROMPTS.md`](prompts/END_TO_END_RESEARCH_PROMPTS.md) | The project prompts and the shared standard that every project follows: citation method, safe practices and approval gates. |
| [`NASA_ML_HyperResearch_Prompt.md`](NASA_ML_HyperResearch_Prompt.md) | The original prompt behind the telemetry report. |

The spacecraft-warning benchmark code is a separate repository: **[SamBhan1/spacecraft-warning-benchmark](https://github.com/SamBhan1/spacecraft-warning-benchmark)**.

## Run the lunar terrain prototype

Requires Python 3.10+, NumPy, SciPy, pandas and scikit-learn. See [`lunar_terrain_risk/pyproject.toml`](lunar_terrain_risk/pyproject.toml).

```powershell
cd lunar_terrain_risk
$env:PYTHONPATH = "src"; python -m pytest -q
$env:PYTHONPATH = "src"; python -m lunar_terrain_risk.demo --config configs/v2_full.json
```

The full benchmark takes about 5 minutes on 12 cores and writes its output to `lunar_terrain_risk/results/`. That folder is not committed, so you get fresh results by running it. The current synthetic numbers are written up in [`RESULTS_SYNTHETIC.md`](lunar_terrain_risk/RESULTS_SYNTHETIC.md).

## About the sources

The reports were produced with an evidence pipeline that fetches papers and web pages, analyses them, then drafts, critiques and citation-checks the result. The fetched papers and saved page copies are **not** included here because they belong to their authors and publishers. Citations in the reports use the `[[note-name]]` form. Each name is the source's title, and the report's evidence tables say what each source supports, so you can look the original up. Those links won't open on GitHub.
