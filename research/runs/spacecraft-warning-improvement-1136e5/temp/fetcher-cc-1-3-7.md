# Gap-fill fetcher report: cc-1, cc-3, cc-7

## Scope and method

Used the hyperresearch CLI only. No web-browsing tool was used. The assigned notes were checked in the vault, source bodies were read from the fetched notes, summaries/tags were updated with the relevant gap IDs, and structured claims were written under `research/runs/spacecraft-warning-improvement-1136e5/temp/`.

The initial `scholar search` queries returned zero records from the available OpenAlex/Crossref providers. The CLI `research` command could not perform web search because its configured `crawl4ai` provider reported `NO_SEARCH`; therefore, gap-fill evidence came from relevant primary/official notes already present in the vault plus citation-chain leads exposed by those notes.

## cc-1 — timestamped onset and operational alert burden

- `satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data` — good, real satellite telemetry. Mission logs, operator annotations, and anomaly reports timestamp one documented DTG event; the first LSTM alarm was one day before the event. The study uses an 80:20 split and does not establish population recall, mission-day false alarms, calibration, or held-out mission robustness. Long source (>5,000 words).
- `open-archive-toulouse-archive-ouverte-oatao` — good, primary CNES/TeSA operational report. It reports pre-anomaly behavior up to 16 days before one spacecraft reconfiguration and explicitly counts time windows, TP, false alarms, and two non-detection types. Operational use reached about one detection per week per parameter for chaotic parameters, with many false alarms; the paper says the burden was not scalable to thousands of parameters. It is the strongest assigned evidence for an operational alert-budget trade-off, although it reports windows/parameter and weekly workload rather than a normalized false-alarms-per-mission-day. Long source.
- `research-article` — good, primary ESA-ADB paper. Real telemetry from three ESA missions, two benchmarked; anomaly-point density is 0.57–1.80% with 844 annotated events. High event-wise F0.5 values occur on easier/subset settings, while false detections rise with noise, varying sampling, and channel count; nine Mission2 anomalies were not accurately identified and no detector solved both missions. Long source.
- `the-ops-sat-benchmark-for-detecting-anomalies-in` — good, primary OPSSAT-AD paper. It provides expert-reviewed real telemetry and segment metrics, but anomalies are 20% of a selected-fragment dataset and the split is stratified random (1,494 train / 529 test), not continuous mission exposure or chronological/mission-held-out warning evaluation. Long source.
- `fault-detection-and-response-sw-engineering-handbook-ver-d-global-site` — good official NASA guidance. It states that false alarms are inevitable, recommends state/mode-dependent behavior, persistence/filtering, and logs of error time, and allows operator changes to thresholds/persistence. It is design guidance, not a quantitative benchmark.

## cc-3 — true prognostic onset datasets

- `satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data` is the closest public example found: one event has an independent operations-log timestamp and a lead-time definition, but there is no censored nominal exposure or multi-event prognostic cohort.
- `research-article` and `the-ops-sat-benchmark-for-detecting-anomalies-in` provide expert/operations annotations and timestamps for anomaly segments/fragments, not intervention-aware failure onset, maintenance outcome, censoring, or lead-time labels.
- `diagnostics-prognostics-group-nasa` — good official NASA program page. It explicitly lists fault-insertion testbeds, degradation-data collection, uncertainty management, and V&V as research areas, and links PCoE/ProgPy resources. It does not claim that those links are a public spacecraft telemetry corpus with independent failure onset, maintenance logs, or censoring.
- `fault-detection-and-diagnosis-in-spacecraft-electrical` — good primary NASA Glenn/AIAA paper, but its wide array of failures is simulated. It is useful for abrupt/incipient/intermittent fault taxonomy and controlled stress tests, not as a flight-data prognostic dataset.
- `lstm-based-anomaly-detection-system-for-spacecraft-telemetrynpo-50838-1-nasa-sof` — good but thin official catalog entry. It confirms an open-source LSTM anomaly-detection system; it exposes no event schema, maintenance/failure labels, alert burden, calibration, or held-out validation.

Conclusion for cc-3: the search found one narrow timestamped-warning case and several retrospective/segment or simulated-FDD sources, but no public general spacecraft dataset with independently timestamped failure onset, censored nominal exposure, maintenance/intervention logs, and frozen lead-time labels.

## cc-7 — official/operational validation and uncertainty/alert-budget evidence

- NASA FDIR guidance supplies the strongest official operational requirements: tolerate false alarms, avoid hair-trigger persistence, condition behavior on state/mission phase, and log event times. It does not supply calibrated probabilities or mission-day rates.
- CNES/TeSA NOSTRADAMUS supplies the strongest operational empirical evidence: operator review, weekly processing, explicit false-alarm counts, and a documented sensitivity/workload problem.
- ESA-ADB and OPSSAT-AD are real-flight benchmark foundations, but their published scores are anomaly-detection/segment metrics; they do not establish calibrated 90–95% cross-mission warning under rare-event exposure and a fixed alert budget.
- The spacecraft re-evaluation `unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft` — good primary peer-reviewed methodology — documents test-data threshold selection, standard-split leakage risks, inflated point-adjusted scores, and a perfect real-life LSTM result qualified by a simple subsystem and few anomalies. Long source.

## Structured claims written

New claim files (9 files, 57 claims):

- `claims-satellite-anomaly-prediction-using-time-series-analysis-of-telemetry-data.json`
- `claims-open-archive-toulouse-archive-ouverte-oatao.json`
- `claims-research-article.json`
- `claims-the-ops-sat-benchmark-for-detecting-anomalies-in.json`
- `claims-unmasking-overestimation-a-re-evaluation-of-deep-anomaly-detection-in-spacecraft.json`
- `claims-fault-detection-and-response-sw-engineering-handbook-ver-d-global-site.json`
- `claims-diagnostics-prognostics-group-nasa.json`
- `claims-fault-detection-and-diagnosis-in-spacecraft-electrical.json`
- `claims-lstm-based-anomaly-detection-system-for-spacecraft-telemetrynpo-50838-1-nasa-sof.json`

All claim arrays validate as JSON. Existing claims files from other fetcher work were left unchanged.

## Failures and unfetched leads

1. NTRS search metadata in `search-4` identifies the promising JPL/NASA report **“Telemetry Anomaly Detection System using Machine Learning to Streamline Mission Operations”** (submission `20210007857`, Mars Science Laboratory). The metadata abstract is useful as a lead, but its direct citation API fetch (`https://ntrs.nasa.gov/api/citations/20210007857`) failed with CLI `FETCH_ERROR: unable to open database file`; the NTRS record reported no downloadable file. It was not treated as fetched primary evidence.
2. NASA’s Diagnostics & Prognostics page links to `https://nasa.github.io/progpy` and the PCoE data repository. The ProgPy CLI fetch also failed with `FETCH_ERROR: unable to open database file`; it remains an unfetched lead and was not treated as a spacecraft-onset dataset.
3. Broad academic discovery queries returned no records from the available providers. No synthetic demo values were used as evidence.

Vault curation commands completed: draft-note listing, `lint`, and `repair`. Lint reported pre-existing pipeline issues, including one missing interim locus and final-report instruction-coverage warnings; no final report or comparisons file was edited by this fetcher.

The final CLI `sync` completed for the vault but skipped one pre-existing ID collision: `research/notes/interim-report-conformal-coverage-under-mode-shift-and-missingness.md` conflicts with `research/temp/interim-report-conformal-coverage-under-mode-shift.md`. No file was overwritten.
