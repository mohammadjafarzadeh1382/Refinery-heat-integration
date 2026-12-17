# Industrial refinery fouling dataset selection and validation matrix

**Date:** 2026-12-17  
**Purpose:** Convert the source-lineage audits into a defensible dataset acquisition, modelling and validation plan.  
**Evidence rule:** This is a decision matrix over published evidence, not a claim that any raw refinery historian dataset has been acquired.

## 1. Decision summary

No reviewed refinery case currently provides a complete, licensed, row-level raw Historian export in this repository. Therefore, no industrial training/test split can yet be executed and no independent cross-refinery validation can honestly be claimed.

The highest-value acquisition targets are:

1. **INA/MOL Rijeka 2025** — best disclosed high-frequency sampling specification (61,170 five-minute records, six process channels, one exchanger; raw rows on request).
2. **Algiers E101 CBA 2019** — a defined 290-day campaign and a three-shell exchanger cell; data available on request in one publication, but cross-paper flow-range and RFC-unit conflicts must be resolved first.
3. **Brazil Soares 2025** — broadest reported multi-exchanger scope (25 exchangers, seven branches, 57,225 records over 2014–2021); raw CSV is not public and model-reproduction concerns are material.
4. **EORC/Esfahan E155AB** — strongest published thermo-hydraulic and deposit-chemistry complement, with 1,256 operating days described, but no complete row-level time series.

These priorities refer to the value of pursuing an authorized data request, not the probability that the owner will release data.

## 2. Cross-case evidence and intended role

| Evidence family | Publicly reported scope | Process channels / evidence | Raw row-level data in repository | Best intended role after lawful acquisition | Main blocker |
|---|---|---|---|---|---|
| INA/MOL Rijeka 2025 | 61,170 records; 5-min cadence; >7 months; one AES exchanger | Four temperatures + two mass flows; no ΔP channel | No | High-frequency temporal development and locked future-time test | Raw export on request; exact overlap with 2022 Rijeka lineage; lab assays not time-aligned |
| Algiers E101 CBA 2019 | 290 days; three shells in series | Four temperatures + two flows; calculated U and Rf | No | Single-cell thermal fouling modelling and transferability study | Two 2025 papers likely share campaign but disagree on flow ranges; Rf reciprocal-U unit discrepancy; E101/E102 boundary |
| Brazil Soares 2025 | 25 exchangers; seven branches; 57,225 reported records; 2014–2021 | Temperatures, flows, operational U variables, Rf target | No | Multi-exchanger / leave-one-exchanger-out and branch generalization, if schema is disclosed | Confidential CSV; unknown cadence and row grain; Rf definition absent; preprocessing and temporal split unclear |
| EORC/Esfahan E155AB | 1,256 operating days; related eight-year field investigation | Temperatures, flow, tube-side ΔP; deposit chemistry at shutdown | Published summaries only | Thermo-hydraulic consistency, fouling mechanism and deposit-composition interpretation | Irregular/undisclosed raw cadence; model-derived deposit states; no complete Historian export |
| REF-X / Imperial hot-end PHT | 1,240 daily network averages; separate E04 analysis 445-day estimation + 729-day prediction | Daily flows and temperatures; E04 thermal data | Published summaries only | Daily-resolution temporal benchmark and process-integration response | 1,240/1,174-day exact overlap and row identity unresolved; raw export unavailable |
| Preem Göteborg | Published periods in 2015; several exchanger groups | Temperatures, flow, gauge pressure; inferred Rf/thickness/conductivity | Published summaries/figures only | Deposit ageing and hydraulic/thermal mechanism analysis | No full time series; inferred quantities and pressure uncertainty |
| Unnamed US refinery (Preem/US paper) | Three-year monitoring context; five reported cleaning intervals | Temperatures, flows and cleaning-event summaries | Published event table only | Cleaning-response/event-study design after source logs are obtained | Figure/event boundary conflict; bypass actions incompletely logged; raw historian absent |
| Petrobras FoulingTR | 2011 single-HX: 378 estimation + 77 post-shutdown prediction observations; 2013 35-HX model | PI flow/pressure/temperature inputs; FoulingTR-derived Rf; modelled cleaning | 455-point summary only | Same-exchanger post-shutdown temporal-method reference; network cleaning optimisation | No timestamps/cadence/tags; Rf is calculated; 25-vs-35 HX boundary unresolved; cleaning actions simulated |
| Brazil Apio 2023 | Actual CDU HEN; row count and time span undisclosed | Measured channels plus constrained-EKF estimates and smoothing | No | Missing-data estimation / state-estimation methodology reference | Plant boundary and raw data undisclosed; measured vs estimated values need separate masks |

### Interpretation

- **Best disclosed high-frequency data opportunity:** Rijeka.
- **Best disclosed multi-exchanger scope:** Soares Brazil 2025, but not yet a reproducible benchmark.
- **Best combined thermal/hydraulic evidence:** EORC E155AB and Preem; neither supplies full public raw time series.
- **Best documented temporal prediction examples:** REF-X E04 (445/729 days) and Petrobras 2011 (378/77 observations), but both are same-site/same-exchanger temporal tests, not external refinery validation.
- **Best missing-data methodology reference:** Apio 2023; do not merge its estimates with raw measured records.
- **Independent cross-refinery raw validation:** none currently available.

## 3. Dataset roles: what can and cannot be claimed

| Role | Minimum acceptance requirement | Current eligible families | Current disposition |
|---|---|---|---|
| Model development / training | Original row-level observations, stable asset IDs, timestamps, units, target provenance, lawful use | Rijeka, Algiers, Soares, EORC, REF-X, Preem, Petrobras (conditional) | None accepted yet: raw files not acquired |
| Locked temporal test | Chronological timestamps; no overlap with training; cleaning/shutdown events retained; preprocessing fit on training only | Rijeka, Algiers, Soares, REF-X, Petrobras, EORC (conditional) | Candidate designs only; no test split executed |
| Leave-one-exchanger-out | Multiple exchanger IDs with consistent schema and independent equipment boundaries | Soares; Petrobras 2013 only if raw network data become available | Candidate only; Petrobras 2013 is modelled network data |
| Leave-one-branch-out | Stable branch membership and sufficient observations per branch | Soares | Candidate only; branch-level raw records absent |
| Cross-refinery external validation | Different refinery and independently acquired raw measurements, compatible target definition, rights and calibration metadata | Potentially any pair among Rijeka, Algiers, Soares, EORC, REF-X, Preem, Petrobras | **None presently eligible** |
| Hydraulic validation | Measured pressure drop / differential pressure with known measurement basis | EORC, Preem, Petrobras (2011 case); Algiers E102 only as published evidence | No complete common raw dataset |
| Cleaning-event response | Timestamped actual work orders, exchanger identity, method, downtime and post-clean recovery | US case / EORC / Rijeka / Soares if obtained | Published event summaries are not enough for event-level model training |

## 4. Non-negotiable acceptance gates before modelling

A source is promoted from “evidence lead” to “usable raw dataset” only when all gates below pass:

1. **File integrity:** original files received through an authorized route; filename, byte size, SHA-256, source URL/transfer record and receipt date stored.
2. **Rights:** written research-use permission and separate redistribution permission recorded. Do not infer dataset rights from the paper's open-access license.
3. **Schema:** data dictionary, row grain, exchanger/branch IDs, timestamps, timezone, sampling cadence, units, scale factors and tag mapping.
4. **Measurement quality:** calibration/accuracy, quality flags, bad-quality codes, missingness, duplicate timestamps, sensor replacement and maintenance history.
5. **Target provenance:** exact Rf equation, clean/reference U, area basis, LMTD correction, Cp source, side convention, units and whether target is measured, calculated or model-estimated.
6. **Event alignment:** cleaning, shutdown, bypass, crude/feed changes, desalter upset and process changes aligned to timestamps.
7. **Physical QA:** hot/cold heat-duty reconciliation, sign conventions, energy-balance residuals, plausible temperature approaches, pressure-drop checks and uncertainty propagation.
8. **Leakage-safe split:** partition by time before imputation, scaling, filtering, feature selection or window generation; train transforms on training only.
9. **Generalization tests:** rolling-origin temporal test; leave-one-exchanger/branch-out where structure allows; cross-refinery external test only on a distinct plant.
10. **Reproducibility:** independent script reproduces summary statistics, target values, split indices and baseline metrics from the immutable raw file.

Failure at a gate must be recorded explicitly; do not silently impute, rescale, remove nonpositive Rf, or convert a derived value into a measured channel.

## 5. Recommended experimental design after data acquisition

### Stage A — one-site temporal development
Use the strongest acquired high-frequency or daily time series. Freeze a chronological training period, validation period and final future test period. Keep each exchanger's sequence separate. Do not shuffle overlapping windows across partitions.

### Stage B — multi-exchanger generalization
If the Soares CSV is acquired and contains valid exchanger/branch identifiers, reserve entire exchangers and then entire branches. Report per-exchanger errors and confidence intervals; a row-random split is not sufficient.

### Stage C — physics-constrained audit
For each timestamp, compute hot- and cold-side duties independently. Preserve both estimates and the residual rather than averaging them before checking. Recompute U and Rf from source channels and quantify uncertainty from Cp, area, LMTD correction and sensor accuracy.

### Stage D — independent refinery transfer
Use a second refinery with a separately sourced historian export. First test without recalibration; then, if justified, report a clearly separated transfer-learning or recalibration experiment. Do not call same-refinery, different exchanger validation “cross-refinery validation.”

### Stage E — event and ageing analysis
Only use actual, timestamped cleaning and shutdown logs. Published schedules, simulated cleaning actions and figure-derived trends cannot be treated as plant work orders. Treat deposit age, thickness and conductivity as inferred states unless direct measurements are supplied.

## 6. Acquisition action queue

| Rank | Request target | Required first deliverable | Go/no-go condition |
|---:|---|---|---|
| 1 | Rijeka corresponding authors | Original 61,170-row export, tags, timestamps, quality flags, cleaning/overhaul dates and aligned assay metadata | Confirm exact 2022/2025 overlap and permitted research use |
| 2 | Algiers E101 CBA authors/data owner | 2019 anonymized raw export plus tag/units crosswalk and target equation | Resolve Eng/SAGE flow ranges, SAGE Table 2/Table 3 and reciprocal-U units |
| 3 | Soares Brazil authors | Original CSV/FTR, per-exchanger row counts, timestamp and exact Rf/U definitions | Confirm preprocessing fit scope, split indices and sequence length |
| 4 | EORC authors/refinery R&D | E155AB raw temperature/flow/ΔP series and shutdown inspection/lab links | Establish actual sampling irregularity and distinguish E155AB from E155X |
| 5 | REF-X authors | 1,240-day network and E04 1,174-day source exports with row IDs | Resolve overlap and preserve 445/729 chronological split lineage |
| 6 | Preem / US data owners | Raw temperature/flow/pressure series and actual cleaning/bypass work orders | Resolve US event-E/figure boundary and separate Preem from US |
| 7 | Petrobras authors/CENPES | 2011 455-point source export with original PI tags and FoulingTR calculation chain | Resolve 25/35-HX boundary and whether original records can be shared |
| 8 | Apio 2023 corresponding author | Raw measured channels, missingness masks, EKF estimates, covariance and constraints | Identify plant boundary and preserve observed vs estimated values |

All existing request documents remain drafts unless separately marked sent. This audit does not claim that any request was transmitted.

## 7. Repository changes and source references

This matrix consolidates the existing source-specific audits; it does not duplicate raw data or promote published summaries to raw measurements.

Primary references include:
- Rijeka 2025: https://doi.org/10.3390/s25164936
- Algiers Eng 2025: https://doi.org/10.3390/eng6050085
- Algiers SAGE 2025: https://doi.org/10.1177/16878132251344071
- Soares Brazil 2025: https://doi.org/10.34178/jbth.v8i4.523
- Apio Brazil 2023: https://doi.org/10.1080/00986445.2023.2202316
- EORC 2017: https://doi.org/10.1016/j.apenergy.2017.10.018
- REF-X 2022: https://doi.org/10.1080/01457632.2021.1963537
- Preem/US: https://doi.org/10.1080/01457632.2018.1522072
- Petrobras legacy: https://doi.org/10.1016/j.cherd.2013.06.005

**Final disposition:** the repository has a documented source-selection and validation plan, but no complete raw refinery Historian dataset has been acquired. The next decisive milestone is authorized raw-data receipt and acceptance QA, not additional model fitting on published summary values.
