# NASA ML Research Program: End-to-End Prompts

Prepared 2026-12-02 for the `NASA1` workspace. This file contains:

1. **The shared standard** that every project follows: citation method, safe practices and approval gates.
2. **The GitHub repository register.** Every repo was checked to exist with the GitHub API on 2026-12-02. Each one stays `PENDING` until you approve it.
3. **Five end-to-end prompts**, one per project. Each covers the steps from research question to a citable paper and public release.

Paste a project prompt (Section 4) together with Sections 1–2 into a fresh session. You can also run it through hyperresearch (`/hyperresearch`) as the canonical query.

---

## 1. Shared standard (applies to every project)

### 1.1 Citation method: "Stanford STAR", interpreted

No single citation standard goes by the name "Stanford STAR method". This program combines the two established methods that the name most likely refers to:

| Component | Source | What it governs here |
|---|---|---|
| **STORM-style research** (Stanford OVAL) | Shao et al., 2024, *Assisting in Writing Wikipedia-like Articles From Scratch with LLMs*, arXiv:2402.14207; code `stanford-oval/storm` | How the literature review is done. Discover several **perspectives** first (mission operator, ML methodologist, instrument scientist, safety/assurance reviewer, skeptic). Ask grounded questions from each perspective. Build an **outline before writing**, and back every sentence with a retrieved source. |
| **STAR Methods** (Structured, Transparent, Accessible Reporting; Cell Press) | Cell Press / Elsevier STAR Methods + Key Resources Table guidance | How methods and resources are reported. The paper includes a **Key Resources Table (KRT)** listing every dataset, software package and repo, each with: name, version / commit hash, source URL, identifier (DOI, RRID, Zenodo DOI, or `N/A`), and license. Every KRT item is described in the Methods and listed in References. |

**Confirmed by the project owner on 2026-12-02:** this pairing (STORM research method + STAR Methods reporting) is the program's citation standard.

**Citation rules (non-negotiable):**

- **C1. Resolvable.** Every reference must resolve to a DOI, arXiv ID, NTRS ID, PDS DOI/LID, or a permanent URL. Check each one before the draft is final. Remove any reference that cannot be resolved. Never invent or guess a reference.
- **C2. Evidence levels.** Tag each claim with the source tier from the hyperresearch hierarchy:
  1. NASA / mission documentation
  2. Peer-reviewed work
  3. Technical reports
  4. Preprints, labeled as such
  5. News, used as leads only
- **C3. Software and data are cited as first-class objects.** For a repo, use its `CITATION.cff` or the citation in its README. Otherwise use `Author/Org, Title, version, commit <sha>, URL, accessed <date>`. Archive your own code with a Zenodo DOI and ship a `CITATION.cff`.
- **C4. Claim–evidence ledger.** Keep `research/runs/<tag>/claims.csv` with the columns `claim_id, sentence, source_id, tier, quote_or_page, verified_by, date`. Every number in the paper traces back either to this ledger or to an experiment log.
- **C5. Quoting.** Paraphrase. Keep any direct quote under 15 words, and include the page or section.
- **C6. Novelty claims** need a closest-work table, with at least 5 papers per claim, and an explicit sentence stating "what is new and what is not".
- **C7. Style.** Use the citation style of the target venue (AIAA, IEEE, AGU or Elsevier/Icarus). The KRT format stays the same whatever the venue.

### 1.2 Safe practices

**Data and legal**

- **S1.** Use only public, openly licensed data: PDS, NASA Open Data, ESA open releases, NOAA/SWPC, SDO, and similar sources. Do not use ITAR/EAR-controlled, proprietary, embargoed or personal data. Do not use human-subject data unless you have IRB approval.
- **S2.** Record the license and terms of use for every dataset and repo in the KRT before using it.
  - A repo with **no license** (`none` below) may be cited and read, but its code may not be copied into this project.
  - **GPL/LGPL** code stays an isolated dependency. Never vendor it into permissively licensed code.
  - **NOASSERTION** means read the LICENSE file yourself before use. For example, the NASA Open Source Agreement has terms of its own.
- **S3.** Respect the access rules of each archive. Throttle downloads, use the official APIs (PDS, HAPI, JSOC), never bypass logins or CAPTCHAs, and record the access date.

**Code and compute**

- **S4. Approval gate.** Nothing is cloned, installed or downloaded until its row in Section 2 says `APPROVED`. Downloads list the file size and source before they start.
- **S5. Untrusted code.** Pin the commit SHA. Read the setup, install and data-loading code before running anything. Run inside an isolated venv or container with no credentials mounted. Do not `pickle.load` or `torch.load(weights_only=False)` on third-party files. Keep downloaded data in its own folder, separate from your scripts.
- **S6. Secrets.** Never commit API tokens. Keep them in `.env`, which is listed in `.gitignore`. Scrub notebooks before release.

**Scientific integrity**

- **S7. No leakage.** Split chronologically or by held-out region, mission or terrain. Add an embargo or buffer between splits. Freeze the test set before any modeling. Report every configuration you ran, not just the best one.
- **S8. Claim boundaries.** Every README and paper states its TRL, which is about 2–3 for this work. It states that results are not flight-qualified, are not connected to command systems, and do not replace operator or flight-rule decisions. Synthetic results are always labeled synthetic.
- **S9. Uncertainty is mandatory.** Report calibration (ECE or reliability diagrams) and conformal coverage under shift. Report per-group (Mondrian) coverage. Report confidence intervals across held-out units, not across correlated samples.
- **S10. AI-use disclosure.** The paper says which steps used LLM assistance. A human checks every citation and every number.
- **S11. Pre-registration-lite.** Before running test-set experiments, commit `PREREGISTRATION.md` containing the hypotheses, metrics, splits and stop conditions.

### 1.3 Standard end-to-end layout (every project uses it)

```
<project>/
  README.md                 # question, claim boundary, quick start
  RESEARCH_CARD.md          # intended use, limits, TRL, data policy
  PREREGISTRATION.md        # S11
  KEY_RESOURCES.md          # STAR Methods KRT (C3)
  CITATION.cff              # how to cite this code
  LICENSE
  configs/                  # every experiment = one config file
  data/
    DATASET_MANIFEST.md     # source, DOI, license, checksum, access date
    SCHEMA.md
    raw/  (gitignored)      # untouched downloads, checksummed
    processed/ (gitignored)
  src/<pkg>/                # data adapters, splits, models, conformal, metrics
  scripts/                  # download (approval-gated), prepare, run, figures
  tests/                    # leakage tests, metric tests, adapter tests
  results/<run_id>/         # metrics.json, config copy, git sha, env lock
  paper/
    outline.md              # STORM outline before prose
    claims.csv              # C4 ledger
    main.tex / refs.bib
```

### 1.4 Standard phases (every prompt runs these in order)

| Phase | Output | Gate |
|---|---|---|
| P0 Scope | One-paragraph question, falsification criterion, stop conditions | You approve the scope |
| P1 Perspective research (STORM) | ≥5 perspectives, question list, sourced notes, outline | Every outline node has ≥1 tier-1 or tier-2 source |
| P2 Closest-work and gap table | Novelty table (C6) | The gap still exists after an adversarial search ("limitations of X", "X fails") |
| P3 Repo and data approval | Section 2 rows → `APPROVED` / `REJECTED` | Your sign-off (S4) |
| P4 Data adapter and manifest | Checksummed data, schema, leakage tests passing | `pytest` green |
| P5 Baselines first | Trivial, persistence/threshold and classical baselines | Logged in `results/` |
| P6 Proposed method | Model and calibration, with an ablation plan | Preregistered (S11) |
| P7 Evaluation under shift | ID and OOD metrics, coverage, per-group results, CIs | Every number logged |
| P8 Paper draft | IMRaD + STAR Methods + KRT + limitations | Claims ledger 100% verified |
| P9 Release | Zenodo DOI, `CITATION.cff`, model/data cards, release checklist | Checklist complete |

---

## 2. GitHub repository register (approval required)

All repos below were checked on 2026-12-02 with `gh api repos/<name>`. Stars and last-push dates are as of that day. **Status starts at `PENDING`.** Change it to `APPROVED` or `REJECTED`. "Use" means how each repo would be used, chosen from:

- **cite**: reference it only
- **dep**: install as a dependency
- **ref-impl**: read it as a reference implementation; do not copy the code
- **data**: get data from it

### 2.1 Shared / cross-project

| Repo | ★ | License | Last push | Use | Why | Risk notes | Status |
|---|---:|---|---|---|---|---|---|
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | 32000 | MIT | 2025-09-30 | cite, optional dep | The STORM research method itself (§1.1) | Needs LLM and search API keys if run; method can be followed by hand | APPROVED (cite + method only; not installed) |
| [scikit-learn-contrib/MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | 1710 | BSD-3 | 2026-11-30 | dep | Conformal intervals and risk control, sklearn-compatible | Check version-specific API | APPROVED |
| [aangelopoulos/conformal-prediction](https://github.com/aangelopoulos/conformal-prediction) | 1121 | MIT | 2025-11-14 | ref-impl, cite | Clean reference conformal code that goes with the "Gentle Introduction" (arXiv:2107.07511) | — | APPROVED |
| [ml-stat-Sustech/TorchCP](https://github.com/ml-stat-Sustech/TorchCP) | 481 | LGPL-3.0 | 2026-08-05 | dep (isolated) | PyTorch conformal toolbox | LGPL: keep it as an unmodified dependency | PENDING |
| [mzaffran/AdaptiveConformalPredictionsTimeSeries](https://github.com/mzaffran/AdaptiveConformalPredictionsTimeSeries) | 73 | MIT | 2022-04-07 | ref-impl, cite | Adaptive conformal under distribution shift (time series) | Stale; read only | APPROVED |
| [valeman/awesome-conformal-prediction](https://github.com/valeman/awesome-conformal-prediction) | 1350 | none | 2026-11-21 | cite (reading list) | Literature map for conformal prediction | No license: links only | APPROVED (links only) |
| [treeverse/dvc](https://github.com/treeverse/dvc) | 16017 | Apache-2.0 | 2026-12-01 | dep | Data versioning and checksums (S7, P4) | — | PENDING |
| [mlflow/mlflow](https://github.com/mlflow/mlflow) | 29055 | Apache-2.0 | 2026-12-02 | dep (optional) | Experiment tracking | Heavy; a plain `results/` folder may be enough | PENDING |
| [citation-file-format/citation-file-format](https://github.com/citation-file-format/citation-file-format) | 567 | CC-BY-4.0 | 2026-12-02 | cite, spec | `CITATION.cff` standard (C3) | — | APPROVED |
| [mlcommons/croissant](https://github.com/mlcommons/croissant) | 927 | Apache-2.0 | 2026-11-16 | spec | ML dataset metadata for benchmark releases | — | APPROVED (spec) |
| [zenodo/zenodo](https://github.com/zenodo/zenodo) | 1048 | GPL-2.0 | 2026-03-13 | cite (service) | DOI archiving of releases; use the website, not the code | — | APPROVED (service) |


**Approval record (2026-12-02, project owner):** light, permissively licensed or cite-only rows in 2.1 and 2.3 are approved. Heavy installs (ISIS3, Ames Stereo Pipeline, ALE/USGSCSM, TorchCP, DVC, MLflow) and every data download stay PENDING and are asked one by one.

### 2.2 Project A: Telemetry early warning (existing `spacecraft_warning`)

| Repo | ★ | License | Last push | Use | Why | Risk notes | Status |
|---|---:|---|---|---|---|---|---|
| [kplabs-pl/OPS-SAT-AD](https://github.com/kplabs-pl/OPS-SAT-AD) | 42 | MIT | 2025-05-07 | data, cite | Source benchmark already used in `spacecraft_warning` | Confirm the dataset license separately from the code | PENDING |
| [kplabs-pl/ESA-ADB](https://github.com/kplabs-pl/ESA-ADB) | 135 | MIT | 2026-11-29 | data, ref-impl, cite | Multi-mission ESA anomaly benchmark for the cross-mission test | Large; data on Zenodo; anonymized channels | PENDING |
| [khundman/telemanom](https://github.com/khundman/telemanom) | 1209 | NOASSERTION | 2025-01-17 | ref-impl, cite | SMAP/MSL baseline (Hundman et al., KDD 2018) | Read LICENSE; known label/leakage critiques of SMAP/MSL | PENDING |
| [TimeEval/TimeEval](https://github.com/TimeEval/TimeEval) | 175 | MIT | 2026-11-04 | dep (optional) | Standard time-series anomaly-detection evaluation harness | Uses Docker images for algorithms | PENDING |
| [nasa/openmct](https://github.com/nasa/openmct) | 13239 | NOASSERTION (Apache-style) | 2026-11-26 | cite, optional demo | Context for how operators view the warnings | Read LICENSE | PENDING |

### 2.3 Project B: Lunar terrain risk under illumination shift

| Repo | ★ | License | Last push | Use | Why | Risk notes | Status |
|---|---:|---|---|---|---|---|---|
| [NeoGeographyToolkit/StereoPipeline](https://github.com/NeoGeographyToolkit/StereoPipeline) | 631 | Apache-2.0 | 2026-12-02 | dep (binary), cite | NASA Ames Stereo Pipeline: DEMs, orthoimages, **shape-from-shading**; can render a DEM at a given sun angle | Large binary; install the release build, not source | PENDING |
| [DOI-USGS/ISIS3](https://github.com/DOI-USGS/ISIS3) | 248 | NOASSERTION (public domain, USGS) | 2026-11-30 | dep (conda), cite | Calibrating and map-projecting LROC NAC images | Huge install; conda env only | PENDING |
| [DOI-USGS/ale](https://github.com/DOI-USGS/ale) / [DOI-USGS/usgscsm](https://github.com/DOI-USGS/usgscsm) | 19 / 34 | NOASSERTION | 2026-11 | dep (with ISIS/ASP) | Camera models and ephemerides | Pulled in by ISIS/ASP | PENDING |
| [MillionConcepts/pdr](https://github.com/MillionConcepts/pdr) | 74 | NOASSERTION (BSD-style) | 2026-09-17 | dep | Read any PDS3/PDS4 product, including LOLA and NAC DTMs | Read LICENSE | APPROVED (LICENSE read: BSD-3-Clause) |
| [silburt/DeepMoon](https://github.com/silburt/DeepMoon) | 155 | MIT | 2022-11-22 | ref-impl, cite | CNN crater detection on DEMs (Silburt et al., *Icarus* 2019) | Old TF/Keras; read, don't run | APPROVED (read/cite only) |
| [yizuifangxiuyh/Lunar_Crater_Detection_Data](https://github.com/yizuifangxiuyh/Lunar_Crater_Detection_Data) | 15 | GPL-3.0 | 2021-08-08 | data (optional) | About 20k labeled craters, for transfer experiments | GPL: data only, keep it separate | PENDING |
| [lesnikow/jstars-automated-discovery](https://github.com/lesnikow/jstars-automated-discovery) | 10 | none | 2024-08-22 | cite | VAE anomaly discovery over LROC NAC (IEEE JSTARS 2024) | No license: cite only | APPROVED (cite only) |
| [nasa/delta](https://github.com/nasa/delta) | 231 | Apache-2.0 | 2026-09-23 | ref-impl | NASA deep-learning toolkit for large satellite imagery (tiling, training) | Built for Earth imagery | APPROVED (ref-impl) |
| [pytorch/pytorch](https://github.com/pytorch/pytorch) | — | BSD-3 | — | dep | Deep segmentation models (U-Net) for project B | CPU build 2.15.0+cpu from download.pytorch.org (no NVIDIA GPU) | APPROVED (installed 2026-12-02 at owner's request) |

*Gap confirmed by search:* no public repo was found that does **calibrated lunar landing-hazard prediction from images with DEM-derived labels under illumination shift**. That gap is the novelty target. Re-check it in P2.

### 2.4 Project C: Space weather → spacecraft operations impact

| Repo | ★ | License | Last push | Use | Why | Risk notes | Status |
|---|---:|---|---|---|---|---|---|
| [sunpy/sunpy](https://github.com/sunpy/sunpy) | 1054 | BSD-2 | 2026-12-02 | dep | Solar data access and coordinates | — | PENDING |
| [spacepy/spacepy](https://github.com/spacepy/spacepy) | 271 | NOASSERTION (PSF-style) | 2026-12-01 | dep | Superposed-epoch analysis, OMNI data, indices | Read LICENSE | PENDING |
| [pysat/pysat](https://github.com/pysat/pysat) | 172 | BSD-3 | 2026-10-12 | dep (optional) | Uniform satellite data loading | — | PENDING |
| [hapi-server/client-python](https://github.com/hapi-server/client-python) | 23 | BSD-3 | 2026-08-12 | dep | Standard heliophysics time-series API (CDAWeb and others) | — | PENDING |
| [nasa/Kamodo](https://github.com/nasa/Kamodo) | 60 | NOASSERTION | 2026-11-17 | dep (optional), cite | CCMC model-output analysis | Read LICENSE | PENDING |
| [NASA-IMPACT/Surya](https://github.com/NASA-IMPACT/Surya) | 181 | Apache-2.0 | 2026-04-29 | ref-impl, cite | NASA heliophysics foundation model and downstream tasks | GPU-heavy; use as a frozen encoder only if feasible | PENDING |
| [HelioML/HelioML](https://github.com/HelioML/HelioML) | 81 | BSD-3 | 2026-03-26 | cite | Reproducible ML-for-heliophysics examples | — | PENDING |
| [ccsc-tools/Dst-prediction](https://github.com/ccsc-tools/Dst-prediction) | 8 | MIT | 2023-02-07 | ref-impl, cite | Bayesian deep learning Dst forecaster, an uncertainty baseline | Stale | PENDING |
| [i4Ds/SDOBenchmark](https://github.com/i4Ds/SDOBenchmark) | 8 | MIT | 2020-04-20 | data, cite | Flare-prediction benchmark built from SDO | Stale; check the data host is still up | PENDING |
| [keio-smilab25/DeepSWM](https://github.com/keio-smilab25/DeepSWM) | 6 | BSD-3-Clause-Clear | 2026-12-02 | ref-impl, cite | ICCV 2025 long-range flare prediction (state-of-the-art comparison) | Very new; verify the results reproduce | PENDING |

### 2.5 Project D: Mission telemetry metadata and data quality

| Repo | ★ | License | Last push | Use | Why | Risk notes | Status |
|---|---:|---|---|---|---|---|---|
| [NASA-PDS/validate](https://github.com/NASA-PDS/validate) | 23 | Apache-2.0 | 2026-12-01 | dep (Java CLI), cite | Official PDS label and data validator; the reference for audit rules | Java runtime needed | PENDING |
| [NASA-PDS/pds4-information-model](https://github.com/NASA-PDS/pds4-information-model) | 15 | NOASSERTION | 2026-11-19 | cite, spec | Ground-truth schema for semantic checks | Read LICENSE | PENDING |
| [NASA-PDS/transform](https://github.com/NASA-PDS/transform) | 14 | Apache-2.0 | 2026-10-12 | dep (optional) | Convert PDS3/PDS4 products | — | PENDING |
| [NASA-PDS/deep-archive](https://github.com/NASA-PDS/deep-archive) | 11 | NOASSERTION | 2026-12-01 | cite | OAIS archival packaging (provenance) | — | PENDING |
| [Small-Bodies-Node/pds4_tools](https://github.com/Small-Bodies-Node/pds4_tools) | 27 | none on GitHub | 2026-02-14 | dep (via PyPI), cite | Python PDS4 reader | Check the PyPI license before use | PENDING |
| [MillionConcepts/pdr](https://github.com/MillionConcepts/pdr) | 74 | NOASSERTION | 2026-09-17 | dep | Reader for legacy PDS3 products (shared with B) | — | PENDING |
| [fivetran/great_expectations](https://github.com/fivetran/great_expectations) | 11966 | Apache-2.0 | 2026-12-02 | dep (optional) | Declarative data-quality checks (baseline method) | Repo moved from `great-expectations/`; pin the version | PENDING |

### 2.6 Project E: Onboard science-data triage

| Repo | ★ | License | Last push | Use | Why | Risk notes | Status |
|---|---:|---|---|---|---|---|---|
| [lesnikow/jstars-automated-discovery](https://github.com/lesnikow/jstars-automated-discovery) | 10 | none | 2024-08-22 | cite | Novelty discovery in LROC NAC, a stand-in for "interestingness" | Cite only | PENDING |
| [anirudh-chakravarthy/MRSCAtt](https://github.com/anirudh-chakravarthy/MRSCAtt) | 8 | none | 2021-06-12 | cite | Mars rover image captioning (CVPRW 2021) | No license | PENDING |
| [nasa/fprime](https://github.com/nasa/fprime) | 11911 | Apache-2.0 | 2026-12-02 | cite, optional demo | Flight-software framework: shows where a triage component would sit | Integration demo only; no flight claims (S8) | PENDING |
| [nasa/EMIT-Data-Resources](https://github.com/nasa/EMIT-Data-Resources) | 201 | Apache-2.0 | 2025-09-11 | data tutorials | Public imaging spectrometer data for a downlink-budget simulation | Earth data used as a proxy; say so | PENDING |

**Searched and rejected (not listed for approval).** These were low-signal repos: 0–10 stars, student or hackathon projects with no paper, or a production-ready claim with no evidence. Examples are the many `*-smap-msl-anomaly`, `geomagnetic-storm-prediction` and `*hazard_map*` repos. Cite them only if one turns out to be the sole artifact for a published paper.

---

## 3. How to run a project prompt

1. Approve or reject the rows in Section 2.
2. Open a new session in `C:\Users\sara\NASA1`. Paste Section 1 + Section 2 + **one** project prompt from Section 4.
3. Optionally run P1–P2 through `/hyperresearch` with the project prompt as the query. The final report goes to `research/notes/`.
4. The agent stops at every gate in §1.4 and waits for you.

---

## 4. Project prompts

### 4A. Calibrated telemetry early warning under mission shift (extends `spacecraft_warning/`)

> **Role.** You are a research engineer working on reproducible spacecraft-operations ML. Follow the Shared Standard (§1) exactly, including every gate.
>
> **Research question.** Can a compact, command-conditioned telemetry model produce *calibrated* warnings that a defined anomaly event will begin within horizon H? Do those warnings stay calibrated under unseen operating modes, missing data, and a **different mission**? Train on OPS-SAT-AD and test on ESA-ADB missions.
>
> **Falsification.** The method fails if, on held-out missions:
> - Mondrian conformal coverage falls more than 5 points below its target in more than half of the mode groups, **or**
> - event-level recall at a fixed alert budget is no better than persistence or threshold baselines, with 95% CIs computed over events.
>
> **Starting point.** Read `spacecraft_warning/README.md`, `RESEARCH_CARD.md`, `data/SCHEMA.md` and `research/notes/final_report_*.md`. Reuse the existing splits, conformal and metrics modules. Do not rewrite them.
>
> **Steps.**
> 1. **P1 (STORM).** Use these perspectives: flight controller, FDIR engineer, ML methodologist, statistician (calibration), skeptic on benchmark validity (cite the published critiques of SMAP/MSL labels). Produce a sourced outline.
> 2. **P2 closest work.** Compare against telemanom (Hundman 2018), ESA-ADB, OPS-SAT-AD, TimeEval-style evaluations, and adaptive conformal methods for time series. State what is new: the **cross-mission calibration audit**, and the event-level metrics with exposure accounting.
> 3. **P3.** Approve the rows in §2.2 and §2.1.
> 4. **P4.** Write an ESA-ADB adapter to the existing schema. Add leakage tests: no time overlap, an embargo of at least H, and no shared mission between calibration and test in the cross-mission split.
> 5. **P5.** Baselines: persistence, threshold, logistic, telemanom-style LSTM residuals, and an isolation forest.
> 6. **P6.** Proposed method: a compact forecaster plus label-conditional and Mondrian (by mode) conformal warning. Add adaptive conformal for drift. Ablations: no command conditioning, no Mondrian, no adaptivity.
> 7. **P7.** Metrics:
>    - event recall at a fixed false-alarm budget per day
>    - warning lead-time distribution
>    - coverage per mode
>    - ECE and Brier score
>    - CPU latency and parameter count
>
>    Report the in-distribution and cross-mission results side by side.
> 8. **P8 paper.** Title pattern: *"Do Calibrated Telemetry Warnings Transfer Across Missions? An Event-Level Audit."* Candidate venues: AIAA SciTech (Intelligent Systems), IEEE Aerospace Conference, NeurIPS Datasets & Benchmarks (if the benchmark is the main contribution). Include a STAR Methods KRT.
> 9. **P9.** Zenodo DOI, `CITATION.cff`, and the existing `PUBLIC_RELEASE_CHECKLIST.md`.
>
> **Safety.** S1–S11. No claims about failure probability or remaining useful life (the labels are anomaly intervals, not failures).

### 4B. Calibrated lunar landing-hazard prediction under illumination shift (new: `lunar_terrain_risk/`)

> **Role.** Planetary-ML research engineer. Follow §1.
>
> **Research question.** Can a compact model predict lander-scale terrain hazard from a *single orbital image*, with a **certified false-safe rate**? Hazard means slope over the lander baseline above about 10°, or rocks or relief above about 0.5 m. The certificate must hold when the test sun elevation (≤10°, polar or low-sun) differs from training. A related question: can **physics-rendered calibration images** (from a DEM at the planned sun geometry) restore that certificate?
>
> **Key idea.** Labels come from DEMs (LROC NAC DTMs, about 2–5 m/px; LOLA for context). Inputs are orthoimages. Labels do not change with illumination, so illumination shift is isolated from label shift. Label-conditional conformal on the hazard class bounds P(certified safe | hazardous) ≤ α.
>
> **Falsification.** The method fails if, at sun elevation ≤10° on held-out sites:
> - rendered-calibration conformal does not bring the false-safe rate back within α + 2 points, **or**
> - safe-site yield falls below a trivial "shadow-free and low-gradient" rule at the same false-safe rate.
>
> **Steps.**
> 1. **P1 (STORM).** Use these perspectives: landing-site analyst (Artemis/CLPS site selection), photogrammetrist (stereo and shape-from-shading error), illumination modeler, conformal statistician, skeptic ("DTM resolution can't see rocks below 1–2 m"). Primary sources: LROC RDR DTM documentation in PDS, LOLA documentation, published hazard-detection and safe-landing papers, Silburt et al. 2019.
> 2. **P2 closest work.** Compare crater and boulder detectors, hazard-relative-navigation papers (lidar-based), shape-from-shading DEM refinement, and conformal semantic segmentation. The gap search found no public calibrated image→hazard method under illumination shift. Re-verify that.
> 3. **P3.** Approve §2.3. Download list: about 10–20 NAC DTM tiles with orthoimages, spanning mare, highlands and polar regions. Prefer sites with repeat NAC coverage at different sun angles. State the size of each tile before downloading.
> 4. **P4.** Use the already-written synthetic core (`terrain.py`, `render.py`, `hazards.py`) to validate the pipeline. Then add a NAC-DTM adapter (pdr/ISIS/ASP) that outputs image, DEM, sun azimuth/elevation and hazard map. Leakage tests:
>    - no site appears in more than one split
>    - spatial buffer of at least one patch between tiles
>    - one terrain must never appear in both train and test under different illumination
> 5. **P5.** Baselines:
>    - prior rate
>    - shadow-and-gradient rule
>    - logistic regression on hand features
>    - gradient-boosted trees
>    - small U-Net (only if justified)
> 6. **P6.** Calibration variants:
>    - (a) source-sun calibration
>    - (b) **ASP-rendered calibration** at the target sun angle
>    - (c) oracle real images at low sun (from repeat coverage)
>
>    Ablations: Mondrian by sun-elevation bin, illumination augmentation in training, and the photometric model used for rendering.
> 7. **P7.** Metrics:
>    - false-safe rate vs α
>    - safe-site yield
>    - AUROC, Brier score, ECE
>    - per-site variability (CIs over sites, not patches, because patches are spatially correlated)
>    - the sim-to-real gap between rendered and real images at the same sun angle
> 8. **P8 paper.** *"Certifying Lunar Landing-Hazard Maps Under Illumination Shift with DEM-Rendered Conformal Calibration."* Venues: *Planetary Science Journal* or *Icarus* (planetary audience), IEEE JSTARS (remote sensing), AIAA SciTech GN&C (landing). Include a KRT with ASP/ISIS versions, DTM product IDs, and the code DOI.
> 9. **P9.** Release the processed patch benchmark only if the source license allows it. Otherwise release the scripts that rebuild it from PDS.
>
> **Safety.** S1–S11. Explicitly state that this is not a landing-site certification tool and does not replace the official hazard-assessment process.

### 4C. Space-weather drivers of spacecraft operational anomalies

> **Role.** Heliophysics-ML research engineer. Follow §1.
>
> **Research question.** Do calibrated probabilistic forecasts of geomagnetic and particle conditions predict **operational anomaly rates** in public spacecraft telemetry better than climatology? This means Kp, Dst, and >10 MeV proton flux at 1–72 h horizons, used to predict anomaly rates in OPS-SAT and ESA-ADB missions. Does the uncertainty stay valid across solar-cycle phases?
>
> **Falsification.** The work fails if:
> - the conditional anomaly-rate lift over climatology has a 95% CI that includes 1 in every mission, **or**
> - forecast coverage falls more than 5 points below target in the held-out solar-cycle phase.
>
> **Steps.**
> 1. **P1 (STORM).** Use these perspectives: space-weather forecaster (NOAA SWPC), spacecraft anomaly investigator (surface charging, SEUs), heliophysics ML researcher, statistician (rare events, superposed epoch), skeptic (confounding by orbit, season and operations).
> 2. **P2 closest work.** Compare Dst and Kp ML forecasters, flare benchmarks (SDOBenchmark), foundation models (Surya), and the published satellite-anomaly ↔ space-weather association studies.
> 3. **P3.** Approve §2.4. Data:
>    - OMNI via HAPI/CDAWeb
>    - Kp from GFZ
>    - Dst from WDC Kyoto
>    - GOES proton flux from NOAA NCEI
>
>    Record the license and terms for each.
> 4. **P4.** Time-aligned dataset. Every feature must be available before the forecast time, using real-time products rather than definitive indices for honest backtests. Leakage test: definitive Dst must not be used as an input.
> 5. **P5.** Baselines: climatology, persistence, 27-day recurrence, and the SWPC forecast if an archive exists.
> 6. **P6.** Probabilistic forecaster with adaptive conformal. Run a superposed-epoch analysis of anomaly rates around storm onsets. Fit a Poisson or negative-binomial anomaly-rate model conditioned on the forecast, with orbit and season as controls.
> 7. **P7.** Metrics: CRPS, reliability, coverage by solar-cycle phase, anomaly-rate lift with CIs, and a sensitivity analysis on confounders.
> 8. **P8 paper.** *"Calibrated Space-Weather Forecasts as Predictors of Spacecraft Operational Anomalies."* Venues: AGU *Space Weather*, *Journal of Space Weather and Space Climate*, IEEE Aerospace.
>
> **Safety.** S1–S11. Association is not causation. Name the confounders explicitly. Make no operational-forecast claims.

### 4D. Semantic and provenance audit of mission telemetry archives

> **Role.** Data-quality and archive-science engineer. Follow §1.
>
> **Research question.** How often do public mission telemetry and science archives contain issues that silently break ML results? Issues include unit or semantic inconsistencies, time-base errors, gaps, duplicate or overlapping records, and calibration-level mixing. Can an automated, PDS-schema-grounded audit detect these with measured precision and recall?
>
> **Falsification.** The work fails if:
> - audit findings on a stratified sample of at least 300 checked items have precision below 0.8, **or**
> - none of the found issues changes any published-benchmark result when corrected.
>
> **Steps.**
> 1. **P1 (STORM).** Use these perspectives: PDS node data engineer, mission ops data manager, ML benchmark author, archivist (OAIS/provenance), skeptic ("validators already catch this").
> 2. **P2 closest work.** Compare PDS validate rules, data-quality frameworks (Great Expectations), benchmark-flaw papers in time-series anomaly detection, and dataset documentation standards (Croissant, datasheets).
> 3. **P3.** Approve §2.5. Targets: OPS-SAT-AD, ESA-ADB, the SMAP/MSL release, and 3–5 PDS4 bundles.
> 4. **P4.** Audit rules in 4 layers:
>    - schema (`validate`)
>    - temporal (monotonic time, gaps, cadence)
>    - semantic (units, ranges, calibration level)
>    - cross-file provenance (checksums, duplicates)
> 5. **P5.** Baselines: PDS validate alone, and generic Great Expectations profiles.
> 6. **P6.** Rerun one published benchmark before and after the issues are corrected, to measure how much the results move.
> 7. **P7.** Metrics: precision and recall of the audit (human-labeled sample, with inter-rater agreement), the issue taxonomy with counts, and the size of the downstream effect on the benchmark.
> 8. **P8 paper.** *"Silent Data Defects in Public Spacecraft Telemetry Benchmarks: An Audit."* Venues: NeurIPS Datasets & Benchmarks, *Scientific Data*, *Earth and Space Science*.
>
> **Safety.** S1–S11. Report defects to the dataset maintainers *before* publishing (responsible disclosure). Keep the wording neutral, with no blame.

### 4E. Uncertainty-aware onboard science-data triage under a downlink budget

> **Role.** Science-autonomy research engineer. Follow §1.
>
> **Research question.** Given a fixed downlink budget, does an uncertainty-aware novelty and value score recover more scientist-judged "interesting" observations than FIFO, random, or compression-only policies? The score must run on a CPU-class compute budget. Does its ranking stay reliable on a new terrain or instrument?
>
> **Falsification.** The work fails if recall of interesting items at the budget is not better than random plus simple novelty, with CIs over held-out scenes, **or** the ranking does not transfer across instruments.
>
> **Steps.**
> 1. **P1 (STORM).** Use these perspectives: mission scientist, downlink planner, onboard autonomy engineer (JPL AEGIS-type systems), ML novelty-detection researcher, skeptic ("interestingness labels are subjective").
> 2. **P2 closest work.** Compare onboard autonomy literature (AEGIS, EO-1 ASE), novelty detection on planetary imagery (JSTARS 2024 VAE), and active-learning and value-of-information selection.
> 3. **P3.** Approve §2.6. Data: public HiRISE or LROC image sets with existing labels, or a small expert-labeled set with a documented protocol. EMIT can serve as a spectrometer proxy.
> 4. **P4.** Simulator: scene stream, downlink budget, compute budget. Leakage test: no scene overlaps between train and test.
> 5. **P5.** Baselines: FIFO, random, compression-only, and simple novelty (reconstruction error).
> 6. **P6.** Calibrated value score with conformal "send / hold / uncertain" sets. Use expected value of information to rank.
> 7. **P7.** Metrics:
>    - recall of interesting items at the budget
>    - scientist agreement (κ)
>    - CPU latency and memory
>    - transfer across instruments
> 8. **P8 paper.** *"Calibrated Science-Data Triage Under Downlink Constraints."* Venues: IEEE Aerospace, *Planetary Science Journal*, i-SAIRAS.
>
> **Safety.** S1–S11. Make no claims about flight software (fprime is used only to illustrate where the component would sit). Document the labeling protocol and the labelers' consent.

---

## 5. Seed references (verify per C1 before use)

- Shao, Y., Jiang, Y., Kanell, T., Xu, P., Khattab, O., Lam, M. S. (2024). *Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models.* arXiv:2402.14207.
- Hundman, K., et al. (2018). *Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding.* KDD 2018.
- Silburt, A., et al. (2019). *Lunar crater identification via deep learning.* Icarus.
- Angelopoulos, A. N., Bates, S. (2021). *A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification.* arXiv:2107.07511.
- Cell Press / Elsevier. *STAR Methods – Key Resources Table* author guidance.
- OPS-SAT-AD and ESA-ADB: cite them as their repos' `CITATION.cff` or README specifies.
