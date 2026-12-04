## Coverage Matrix — query phrase → atomic item mapping

| Query phrase | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| NASA or NASA-affiliated missions | Candidate comparison; NASA-need evidence | Full agency/mission scope retained | No |
| underexplored ML research problem | Candidate scoring; novelty analysis | Explicitly tested against prior art | No |
| spacecraft telemetry degradation or failure | Telemetry candidate; research specification | Distinguishes degradation, anomaly, fault, and failure | No |
| uncertainty-aware | Calibration, conformal intervals, uncertainty tests | Explicit evaluation requirement | No |
| irregular, noisy, incomplete telemetry | Dataset inventory; robustness tests | Missingness and irregular sampling retained | No |
| cross-mission transfer | Held-out spacecraft/external mission settings | Explicitly required where feasible | No |
| onboard-compute constraints | Candidate comparison; resource metrics | Included as deployment constraint | No |
| SMAP/MSL and Telemanom | Benchmark entity and dataset assessment | Limitations and reuse required | No |
| command- and mode-conditioned forecasting | Preferred narrowed hypothesis | Exact hypothesis retained | No |
| conformalized prediction intervals | Methods and uncertainty evaluation | Explicitly required | No |
| false alarms per mission-day | Operational metrics | Explicitly required | No |
| 30-day, 90-day, 12-month plan | Required formats and execution plan | All horizons retained | No |
| GO / NARROW / NO-GO | Final decision format | Exact terminal decision retained | No |
