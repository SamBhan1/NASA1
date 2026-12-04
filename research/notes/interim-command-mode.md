---
title: Interim locus note — command and mode conditioning
id: interim-command-mode
tags:
- nasa-telemetry-ml-6cb84e
- locus-command-mode
- locus-Does command-conditioned, mode-aware modeling add real predictive signal beyond telemetry-only baselines?
tag: locus-Does command-conditioned, mode-aware modeling add real predictive signal beyond telemetry-only baselines?
type: interim
status: evergreen
source: research/runs/nasa-telemetry-ml-6cb84e/query.md
summary: Command context is plausible but must survive availability, shuffle, time-shift, and held-out-domain controls.
---

# Interim locus note: command and mode conditioning

The command/mode locus is covered by [interim-command-mode](../runs/nasa-telemetry-ml-6cb84e/temp/interim-command-mode.md). NASA fault-detection practice makes commanded state a plausible conditioning variable, but command-policy confounding and unavailable or delayed metadata are serious alternatives. The decisive design is a nested telemetry-only, commands-only, inferred-mode-only, telemetry-plus-mode, and telemetry-plus-command comparison with command shuffles, time shifts, availability masking, and held-out modes or spacecraft.
