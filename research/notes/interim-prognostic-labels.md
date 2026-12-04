---
title: Interim locus note — prognostic labels
id: interim-prognostic-labels
tags:
- nasa-telemetry-ml-6cb84e
- locus-prognostic-labels
- locus-Do available public labels support degradation or failure forecasting rather than retrospective anomaly detection?
tag: locus-Do available public labels support degradation or failure forecasting rather than retrospective anomaly detection?
type: interim
status: evergreen
source: research/runs/nasa-telemetry-ml-6cb84e/query.md
summary: Public labels mostly support anomaly detection or bounded anomaly-onset warning, not unqualified degradation or failure forecasting.
---

# Interim locus note: prognostic labels

The prognostic-labels locus is covered by [interim-prognostic-labels-and-public-spacecraft-telemetry](interim-prognostic-labels-and-public-spacecraft-telemetry.md). Public SMAP/MSL, OPS-SAT, and ESA anomaly annotations do not consistently encode degradation state, failure time, censoring, intervention, or remaining useful life. The research claim must therefore be narrowed to anomaly-onset warning unless a dataset provides a defensible physical endpoint and prediction horizon.
