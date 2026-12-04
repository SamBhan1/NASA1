---
title: Interim locus note — command and mode context versus policy leakage
id: interim-command-mode-context-versus-policy-leakage
tags:
- spacecraft-warning-improvement-1136e5
- locus-command-mode-context-versus-policy-leakage
tag: locus-command-mode-context-versus-policy-leakage
type: interim
status: evergreen
summary: Pre-event command and mode context is admissible only after a feature-clock audit and held-out transfer controls.
---

# Interim locus note: command and mode context versus policy leakage

NASA fault-detection guidance supports conditioning expected behavior on current state, commanded state, and mission phase. That establishes a plausible operational benefit for command and mode features, but not a universal transfer claim.

The main threat is provenance: a command or mode may encode an operator response after symptom recognition, a mission-specific policy, or a state reconstructed with future telemetry. The primary comparison should therefore include telemetry-only, telemetry-plus-mode/phase, pre-warning commands with realistic latency, latency-shifted commands, shuffled context, and omitted context. Use chronological, event-separated, purged splits and hold out a mode or spacecraft where possible.

Retain context in the primary model only when receipt time, latency, semantic meaning, and availability before the forecast origin are documented; when those conditions are missing, keep telemetry-only as the headline. Elevation requires a held-out-domain reduction in false alarms at fixed recall, lead-time, and alert-budget constraints with a confidence interval excluding zero.

Evidence basis: NASA FDIR state-conditioned detection guidance, Telemanom command-conditioned modeling, the OPS-SAT benchmark, and the independent spacecraft-anomaly re-evaluation. This locus does not establish that command or mode features transfer across missions.
