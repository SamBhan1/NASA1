# HyperResearch Scaffold

## User Prompt

The verbatim canonical query is stored in `research/runs/nasa-telemetry-ml-6cb84e/query.md`.

## Run config

- vault_tag: `nasa-telemetry-ml-6cb84e`
- query_file_path: `research/runs/nasa-telemetry-ml-6cb84e/query.md`
- modality: compare + synthesize
- profile: full
- wrapper requirements: produce the final cited report at `research/notes/final_report_nasa-telemetry-ml-6cb84e.md`; preserve source provenance; end with a clear GO/NARROW/NO-GO decision.

## Modality rationale

The investigation compares multiple NASA ML opportunity areas, then synthesizes evidence into one narrowly testable recommendation.

## Tier rationale

Use the full adversarial pipeline because the prompt asks for literature coverage, novelty verification, dataset feasibility, contradiction analysis, and a reproducible experimental design.

The full tier is appropriate because the query requires a defended recommendation across multiple candidate problems, citation-chain novelty testing, public-data assessment, and adversarial evaluation safeguards rather than a bounded factual answer.

## Wrapper requirements

- Use primary NASA, mission, peer-reviewed, and dataset sources where available.
- Separate facts, interpretations, and recommendations.
- Do not claim NASA endorsement, flight readiness, or safety validation.
- Include queued browser-fetch escalations at the end if any remain.
