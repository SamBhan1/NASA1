# Corpus-critic results

## Method

The critic procedure was run locally after the custom-agent slot remained unavailable because earlier workers were still active. It reviewed `comparisons.md`, the consensus claims, the redundancy audit, the six interim locus reports, and the canonical source notes. Seven adversarial gaps were tested; duplicated OPS-SAT access paths were not counted as independent evidence.

## Gap outcomes

| Gap | Search and result | Effect on committed position |
|---|---|---|
| cc-1 | Searches for mission-day false alarms and independently timestamped onset events found the existing DTG single-anomaly study and operational FDIR material, but no public fleet-scale dataset with both onset labels and mission-day alert exposure. | No overturning evidence. The alert-budget limitation gains confidence. |
| cc-2 | A new third-party OPS-SAT-AD held-out scorecard reports event-wise F-beta and false alarms per channel-day, but only for one CubeSat. A new ESA-ADB preprint evaluates two missions within chronological partitions, not leave-one-mission-out transfer. | Strengthens the need for a true held-out spacecraft/mission experiment; does not establish transfer. |
| cc-3 | The existing DTG study verifies one anomaly time using mission logs, operator annotations, and an anomaly report, but does not provide a general independently labeled prognostic corpus with censoring and lead-time targets. | The label limitation remains; one confirmed case is not a general warning benchmark. |
| cc-4 | The corpus contains conformal time-series and nonexchangeable methodology, but the new aerospace sources do not demonstrate subgroup coverage under mode shifts, missingness, or a bounded interval-width budget. | Marginal chronological coverage remains testable; conditional cross-domain coverage remains unproven. |
| cc-5 | Searches did not find an independent spacecraft study that isolates pre-warning command/mode context under latency shifts and held-out transfer. NASA FDIR guidance supports context conceptually, while public benchmark semantics remain incomplete. | Keep context secondary and require feature-clock, omission, permutation, latency, and held-out tests. |
| cc-6 | The new ESA-ADB preprint reports strong trade-offs, not universal skill: Mission 1 full-channel GAT precision/recall were 0.8318/0.6272; Mission 2 full-channel GCN precision/recall were 0.1676/0.7868. The OPS-SAT scorecard reports F-beta 0.573 and 0.564 with 0.038 and 0.002 false alarms/channel-day for two detectors. | Strengthens baseline-first evaluation and the claim that high precision or recall alone is insufficient. |
| cc-7 | Official ESA on-board report fetch was blocked by an ESA login redirect. Existing NASA catalog, OPS-SAT paper, ESA-ADB records, and FDIR sources still support a narrow benchmark path, but no additional official uncertainty/alert-budget validation was obtained. | Narrow GO remains supported, with an explicit access limitation and no operational validation claim. |

## Confidence update

The adversarial search found no substantive source overturning the five high-relevance committed positions. It did add two useful checks: held-out event-wise scoring can expose degenerate alerts, and even recent large ESA-ADB experiments show precision/recall trade-offs far below a universal 90–95% joint target. Confidence in the narrow recommendation is high; confidence in any exact metric range remains provisional until the proposed frozen experiment is run on a real dataset with sufficient independent events.

## Unresolved leads

The most valuable unresolved lead is a restricted mission-operations dataset containing failure onset, intervention, censored nominal exposure, and alert logs. The ESA on-board report could not be fetched because the public URL redirected to an authentication page; it should not be treated as read evidence.
