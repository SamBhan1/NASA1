## Coverage gaps and source audit

The run has 55 tagged source notes after reusing the prior NASA telemetry corpus
and attaching the new run tag, plus seven newly fetched or refreshed sources.
The count includes discovery notes and some off-topic corpus material; drafting
must rank primary/relevant notes rather than treat the raw count as independent
evidence. The configured academic providers returned zero records, so academic
coverage relies on already vaulted papers plus direct open-access discovery.

| Atomic item | Relevant independent support | Status | Gap handling |
|---|---:|---|---|
| Forecast-interval coverage | 5+ | Adequate | Conformal, nonexchangeable, EnbPI, and spacecraft missingness sources |
| Warning recall | 5+ | Adequate | One-day warning study, Telemanom, ESA/OPS-SAT benchmark, re-evaluation |
| Precision | 5+ | Adequate | NASA software baseline, Telemanom, OPS-SAT, metric re-evaluation |
| Probability calibration | 4+ | Adequate | Conformal methods and calibration methodology; direct spacecraft calibration remains thin |
| False-alarm burden | 4+ | Adequate | NASA operational context and benchmark metric sources; mission-day reporting remains an inference |
| Held-out modes/spacecraft/missions | 4+ | Adequate | ESA-ADB, cross-domain methodology, re-evaluation, dataset comparisons |
| NASA/ESA/JPL public datasets | 8+ | Well-covered | SMAP/MSL, OPS-SAT, ESA-AD/ADB, Mars Express, PDS and NASA sources |
| Implementation and leakage controls | 5+ | Adequate | Re-evaluation, conformal assumptions, purged split and event-separation methods |
| Model families and baselines | 8+ | Well-covered | Persistence/statistical, LSTM/residual, classical and compact onboard sources |
| 90–95% simultaneous target feasibility | 3+ | Thin but decisive | No source can prove a universal target; treat this as an empirical hypothesis and explain trade-offs |

The main genuine gap is not source coverage but direct evidence: no public source
demonstrates simultaneous 90–95% precision, recall, calibration, low alert burden,
and mission-held-out robustness on the same spacecraft benchmark. The final report
must preserve that as the central null result.
