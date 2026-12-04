# Step 8 targeted gap-fill results

Vault: `nasa-telemetry-ml-6cb84e`

## cc-5 — real-spacecraft conformal/calibration under shift

Fetched and reviewed the ESA OPS-SAT benchmark and a 2026 IEEE Access real-spacecraft forecasting study. OPS-SAT supplies real telemetry, expert anomaly annotations, missing-data features, and operationally motivated metrics, but uses a stratified random fragment split. The IEEE study reports one-day advance warning for one documented DTG anomaly using forecast residuals and ±3-sigma control limits, but no conformal coverage, mode-stratified calibration, missingness/drift stress test, or cross-mission transfer. No fetched source established conformalized intervals or calibrated event risk under real spacecraft operating-mode shift. Gap remains open; the evidence supports a narrower calibration-audit study, not a claim of operational conformal validity.

## cc-6 — official telemetry archives with units/metadata

Fetched NASA/JPL PDS Standards Reference 1.2.0 and the Mars Global Surveyor PDS dataset profile. The standards explicitly define labels, units, processing levels, and the distinction between telemetry, physical-unit conversions, and derived products. The MGS profile demonstrates a real, well-described archive with sampling rates, bit-level labels, status flags, calibration values, and ancillary files. However, it is primarily a radio-science/DSN archive, not a public multi-mission spacecraft-health corpus with synchronized operating modes, intervention history, failure endpoints, and anomaly labels. Thus cc-6 is partially strengthened for archive design and candidate data sources, but the desired ready-to-use benchmark remains absent.

## cc-7 — operational false-alarm / alert-burden reports

Fetched a CNES/TeSA operational-monitoring report, the OPS-SAT benchmark, and a real-spacecraft forecasting study. The CNES/TeSA report confirms operator-facing out-of-limits monitoring and discusses operational lessons; the OPS-SAT paper reports seven operationally motivated metrics; the forecasting paper reports one-day lead time for one anomaly. None provides an independently validated acceptable false-alarm-per-mission-day threshold, abstention policy, human-review cost, or shadow-mode alert workload. An AIAA source on spacecraft telemetry fault detection was identified but blocked by Cloudflare and queued for browser escalation (#7). cc-7 therefore remains materially open.

## Search limitations and absent evidence

- Scholar searches for the exact conformal-spacecraft and operational-alert queries returned no indexed records in the configured providers.
- The AIAA operational source could not be fetched because of a Cloudflare challenge; it is queued for browser-lane escalation.
- No source found in this targeted wave overturns the existing NARROW recommendation. The strongest additions are a real-spacecraft one-event warning example and authoritative PDS metadata/units requirements.
