# Public refinery-source scientific suitability review — 2026-12-19

**Purpose.** Reassess the public-source candidates discussed for replacing inaccessible author-supplied refinery historian files. This is a source-fit review, not a claim that new raw plant data have been acquired. The review uses primary publications and the repository's existing source-lineage, transcription and QA records.

## Executive decision

No candidate reviewed here provides a complete, openly downloadable, timestamped refinery historian dataset with exchanger tags, temperature/flow/pressure channels, tag crosswalk and cleaning/maintenance event log.

The most useful public evidence is complementary:

1. **EORC / Esfahan** is the strongest published industrial fouling case. It supplies field-study evidence for 24 CDU preheaters, an eight-year investigation, a detailed 1,256-day E155AB operating interval, temperature/flow/tube-side pressure-drop measurements and end-of-run deposit chemistry. The complete timestamped measurement file is not publicly linked. The 1,256-day analysis is filtered/reconciled, not an untouched historian export.
2. **Preem LYR / Chalmers** is the strongest public refinery HEN source family. The 2013 report describes a full-site stream inventory across 18 process units, but its detailed workbook is not public. The 2014 Part II report publishes 31 stream rows (19 ICR 810 + 12 MHC 240), a usable but narrow source-table subset. The 2020 Swedish refinery article reports 212 streams (122 hot, 90 cold) and site-level energy data, but does not publish the complete row-level 212-stream table in a machine-readable supplement. Exact row identity between the 2008 and 2010 source snapshots is unproven.
3. **EPA Refinery ICR** is genuinely public and valuable for refinery/facility/process-unit and feed/emissions context, but it is not an exchanger-level HEN or fouling time series.
4. **Algiers refinery** provides an open-access industrial fouling case for two exchanger cells and deposit/fouling trends; useful as corroborating evidence, not a broad multi-exchanger historian cohort.
5. **FCCU/OIL-019 synthetic data** are suitable only for software/pipeline tests. They are not industrial validation evidence.

The appropriate manuscript design is therefore a multi-evidence study with separate validation gates: EORC for published fouling-behaviour comparison; Preem stream subset and Swedish aggregate targets for HEN/energy-targeting checks; EPA for context only; synthetic data only for software tests. Do not combine these into one artificial "raw refinery dataset".

## Candidate-by-candidate assessment

### A. EORC / Esfahan CDU preheat train — highest value for fouling

**Source family**
- Mozdianfard & Behranvand (2013), “A field study of fouling in CDU preheaters at Esfahan refinery”, *Applied Thermal Engineering* 50(1), 908–917. DOI: https://doi.org/10.1016/j.applthermaleng.2012.08.025
- Mozdianfard & Behranvand (2015), “Fouling at post desalter and preflash drum heat exchangers of CDU preheat train”, *Applied Thermal Engineering* 89, 783–794. DOI: https://doi.org/10.1016/j.applthermaleng.2015.06.045
- Diaz-Bejarano et al. (2017), “Organic and inorganic fouling in heat exchangers – Industrial case study: Analysis of fouling state”, *Applied Energy* 206, 1250–1266. DOI: https://doi.org/10.1016/j.apenergy.2017.10.018. Public author manuscript: https://bura.brunel.ac.uk/bitstream/2438/18832/1/FullText.pdf
- Diaz-Bejarano et al. (2019), “Organic and Inorganic Fouling in Heat Exchangers: Industrial Case Study Analysis of Fouling Rate”, *Industrial & Engineering Chemistry Research* 58, 228–246. DOI: https://doi.org/10.1021/acs.iecr.8b05810
- Behranvand et al. (2018), “A comprehensive investigation of refinery preheaters foulant samples originated by heavy crude oil fractions as heating fluids”, *Fuel* 224, 529–536. DOI: https://doi.org/10.1016/j.fuel.2018.03.077

**What the sources establish**
- The 2013 field study covers 24 crude preheaters and reports that operating/mechanical records were scattered. Available variables include flow rates, inlet/outlet temperatures, physical properties, exchanger mechanical data, tube-side temperature and pressure differences, furnace/desalter/flash-drum inlet temperatures, and fouling-resistance trends. It explicitly notes limitations in the historical data and does not establish a uniform historian cadence.
- The 2015 paper describes an eight-year field investigation, two major shutdowns, visual inspection, operating data, fouling resistance and foulant chemistry. It focuses on severe post-desalter/pre-flash-drum (PDPF) fouling and proposes a six-step mechanism involving water/brine, salts, asphaltenes and iron sulfides. It reports more than 50 wt% inorganic material in samples from two shutdowns.
- The 2017 paper studies 1,256 operating days for E155AB between two major shutdowns. Measured primary variables include tube-side pressure drop, tube-side inlet/outlet temperature and flow, shell-side flow, and intermittent shell-side outlet temperature. About 9% gross-error measurements were excluded; shell-side outlet temperature was interpolated and shell-side inlet temperature reconciled by heat balance. Duty falls from approximately 30 MW to 9–10 MW by about day 700, while tube-side pressure drop rises from approximately 1.7 bar to nearly 4.5 bar. These are source-reported trend summaries, not a public row-level CSV.
- End-of-run E155AB tube-side deposit had an average measured inorganic content of 58.6 wt%. The paper's 52 wt% co-continuous estimate is model-inferred and must not be presented as a second independent measurement.
- E155X is a separate exchanger in a parallel preheat train at the same refinery. Its four-year tube/deposit study and SEM-EDX profiles are related evidence, not E155AB time-series rows.
- The 2018 Fuel study reports seven deposit samples (five VGO, two VB). These are chemistry/sample-context records, not process historian observations. Conflicting VB sample labels across source tables remain unresolved.

**Use in this paper**
- Strong for physical interpretation and comparison against published thermal/hydraulic trends.
- Strong for fouling mechanism, pressure-drop/thermal co-evolution and deposit chemistry.
- Not acceptable as a raw time-series training/holdout dataset unless original timestamped rows are separately obtained.
- Do not infer cadence or timestamps from plots. Do not merge E155AB, E155X and the seven sample records without an asset/date/sample crosswalk.

**Existing repository assets**
- `datasets/industrial-refinery-fouling/EORC-ESFAHAN/README.md`
- `datasets/industrial-refinery-fouling/EORC-ESFAHAN/QA-REPORT.md`
- `datasets/industrial-refinery-fouling/EORC-ESFAHAN/source-evidence.csv`
- `datasets/industrial-refinery-fouling/EORC-ESFAHAN/eorc-foulant-sample-operating-context.csv`
- `datasets/industrial-refinery-fouling/EORC-ESFAHAN/eorc-foulant-solvent-fractions.csv`
- `datasets/industrial-refinery-fouling/EORC-ESFAHAN/eorc-foulant-elemental-analysis.csv`
- `literature/ESFAHAN-REFINERY-CRUDE-PREHEATER-FOULING-DATA-LINEAGE-AUDIT-2013-2017-2026-12-17.md`

**Disposition: ACCEPT for published industrial fouling evidence; REJECT as a raw historian acquisition.**

### B. Preem LYR (2013) and Part II (2014) — highest value for refinery HEN stream data

**Sources**
- Andersson et al. (2013), *Pinch analysis at Preem LYR*. Chalmers record: https://research.chalmers.se/en/publication/193621 ; PDF: https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf
- Åsblad et al. (2014), *Pinch analysis at Preem LYR II — Modifications*. Chalmers record: https://research.chalmers.se/en/publication/198580 ; PDF: https://publications.lib.chalmers.se/records/fulltext/198580/198580.pdf

**What the sources establish**
- Part I inventories streams identified on PFDs across 18 refinery process units (service areas and tank farm excluded). Inputs include PFDs, process-computer screen dumps, internal studies, historical process-system data and process-engineer input. Some unavailable values were estimated. The report states that the detailed extraction/calculation workbook exists separately as “Pinch Analysis at LYR-Data” and is administered by CIT; it is not included in the public PDF.
- Part I reports 409 MW net heat demand for the studied operating case, 199 MW minimum demand in the unrestricted case, and scenario-dependent practical savings after process constraints. These are one operating-case energy inventory, not a time series.
- Part II explicitly builds on Part I. Its Table 5 contains 19 ICR 810 stream rows and Table 6 contains 12 MHC 240 stream rows: 31 published steady-state rows in total. These are a subset of the same inventory, not a second independent refinery dataset.
- Part II also documents imperfect instrumentation and estimated thermochemical properties; heat loads around existing exchangers do not always reconcile. The report says the stream data are a steady-state snapshot and start-up demand is outside scope.
- One MHC flue-gas row is an assumed/fictional cooler for screening, not an observed process stream. The literal source identifier “R-1802” is retained even though the narrative uses “R-8102”.

**Use in this paper**
- Suitable for source-preserving HEN stream-data reproduction on the 31-row ICR/MHC subset, after respecting source flags and checking heat-duty arithmetic.
- Suitable for testing stream preprocessing, pinch targeting, process-unit restrictions and retrofit alternatives.
- Not suitable for fouling-rate prediction, temporal validation or claims of complete refinery stream coverage.
- Do not claim the full Part I workbook or full-site raw stream inventory has been acquired.

**Existing repository assets**
- `datasets/Preem-LYR-2013/`
- `datasets/Preem-LYR-2013/part-ii-2014/`
- `datasets/Preem-LYR-2013/part-ii-2014/QA-REPORT.md`
- `datasets/Preem-LYR-HCU-2015-transcription/`
- `requests/01_PREEM_LYR_STREAM_DATA_REQUEST.md`

**Disposition: ACCEPT the 31 published stream rows as a limited HEN source-table benchmark; full-site workbook NOT ACQUIRED.**

### C. Swedish refinery site-wide study (2020) — aggregate HEN validation only

**Source:** Svensson et al. (2020), “Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery”, *Energies* 13(4), 958. DOI: https://doi.org/10.3390/en13040958

**What the source establishes**
- 16 process units in seven process areas; 212 thermal streams (122 hot, 90 cold).
- Most exchanger temperatures and heat loads were collected in 2008 with process-engineer support.
- Published aggregate values include 1,226 MW cold-stream heat demand, 1,372 MW hot-stream cooling demand, 434 MW current hot utility (409 MW furnace + 25 MW high-pressure steam boiler input), 167 MW steam delivered to process heating and 650 MW direct process-to-process recovery.
- The accessible paper does not supply the complete 212-row stream table as a machine-readable supplement.
- The paper cites the Preem 2013/2014 work, but its 2008 data collection and the Part II account of 2010-04-23 screenshots do not prove row-level identity. Treat as a linked source family / possible same-site relationship, not an exact duplicate or independent plant without a crosswalk.

**Use in this paper**
- Good for aggregate heat-targeting and system-aggregation comparisons.
- Not enough for stream-by-stream HEN synthesis or raw historian validation.
- Keep the 212-stream count and site totals separate from the 31 Preem Part II rows.

**Existing repository assets**
- `datasets/Swedish-refinery-2020/` including aggregate evidence, target table and QA report.
- Cross-reference: `datasets/Preem-LYR-2013/part-ii-2014/`.

**Disposition: ACCEPT for aggregate HEN/energy-targeting checks; NOT ACCEPTED as a 212-row downloadable stream dataset.**

### D. EPA Petroleum Refining ICR — public context, not HEN/fouling data

**Primary source:** https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector

- Component 1 non-CBI database and Components 2–4 files are public. Component 1 schema has been inventoried in the repository (209 tables / 1,010 fields); Component 2 is emissions-oriented (one table / 350,743 rows / 66 fields).
- Component 3 contains distillation-feed composition submissions; EPA's technical memorandum describes 130 submissions, 30 CBI submissions and aggregate-only representation for CBI records.
- Component 4 contains unit-specific emissions test reports/spreadsheets.
- These files can support refinery identity, facility/unit context, feed composition or emissions-side covariates, depending on field coverage and facility linkage. They do not provide the exchanger-level temperature/flow/pressure histories or complete hot/cold stream tables needed for HEN/fouling validation.

**Existing repository assets:** `datasets/EPA-2011-Refinery-ICR/` and the public acquisition register.

**Disposition: ACCEPT for contextual covariates and facility/process metadata after field-level review; REJECT as the primary HEN/fouling dataset.**

### E. Algiers refinery fouling papers — useful secondary industrial case

**Open-access source:** Harche, Absi & Mouheb (2014), “Study of the fouling deposit in the heat exchangers of Algiers refinery”, *International Journal of Industrial Chemistry* 5:16. DOI: https://doi.org/10.1007/s40090-014-0016-6 ; PDF: https://link.springer.com/content/pdf/10.1007/s40090-014-0016-6.pdf

- The paper follows fouling resistance/deposit growth in two exchanger cells and reports increasing resistance/deposit over time with fluctuations related to flow instability.
- This is industrial refinery evidence, but narrow in equipment coverage and not a broad raw historian file.
- Use as a secondary comparison for fouling-resistance trends and limitations; do not inflate it into a multi-exchanger network dataset.

**Existing repository assets:** `datasets/industrial-refinery-fouling/ALGIERS-REFINERY/` and its source-lineage review.

**Disposition: ACCEPT as a secondary published industrial fouling case; limited for independent temporal validation.**

### F. FCCU / OIL-019 synthetic sample — software tests only

- The OIL-019 sample is explicitly synthetic. It can exercise ingestion, schema validation, missing-value handling and model-pipeline code.
- It cannot support an industrial claim, external validation or refinery-specific fouling accuracy.
- Keep it in a synthetic/test-only namespace and keep its licence conditions visible.

**Disposition: ACCEPT only for software QA; EXCLUDE from industrial evidence and manuscript validation results.**

## Final suitability matrix

| Source | HEN / Pinch | Fouling physics | Temporal raw-data validation | Independent refinery validation | Manuscript role |
|---|---|---|---|---|---|
| EORC / Esfahan | Low–medium | Very high | No (raw rows unavailable) | No (same site / published summaries) | Primary published fouling case |
| Preem LYR Part II 31 rows | High on subset | None | No | No | Primary limited HEN stream benchmark |
| Swedish refinery 2020 | High at aggregate level | None | No | No (possible same-site lineage) | Aggregate HEN/energy-targeting benchmark |
| EPA ICR | Low | Low | No | No | Context / feed / emissions covariates |
| Algiers refinery | Low | Medium | No | No | Secondary fouling comparison |
| OIL-019 synthetic | Software only | Software only | Synthetic only | No | Pipeline/unit tests |

## What should be stored in GitHub

- Keep source PDFs at their official landing pages unless an explicit redistribution licence permits mirroring. The Chalmers reports and paywalled Elsevier/ACS sources should not be copied into this repository merely because they are publicly reachable.
- Preserve existing source-attributed CSVs and QA reports. Do not create timestamped rows from charts or fill missing data.
- The open 2017 author manuscript may be linked and cited; do not assume repository hosting alone grants a redistribution licence.
- The open Springer Algiers paper is CC/open access; verify the exact licence terms on the article record before mirroring or adapting figures.
- Store retrieval dates, source DOI/URL, exact table/figure/page, evidence class, units, missingness and transformation code for every new transcription.

## Action plan

1. **Closed in this review:** source-fit decisions for EORC, Preem, Swedish 2020, EPA, Algiers and synthetic FCCU/OIL-019 are documented.
2. **Next technical task:** independently re-audit the existing EORC CSVs and Preem 31-row CSVs against their source tables; keep source transcription and calculated fields separate.
3. **Next acquisition task without external emails:** complete the EPA Component 1/3 public-file inspection already staged by `scripts/acquire_public_refinery_datasets.sh`; Component 3 exact workbook download must be verified before scripting.
4. **Do not claim:** any raw refinery historian has been acquired; any 1,256-day EORC or 212-stream Swedish row-level dataset is present; any synthetic sample validates refinery performance.
5. **Research design recommendation:** use EORC published summaries for mechanism-level comparison, Preem's 31 source rows for a limited HEN reproduction, and Swedish 2020 aggregate targets for a system-level check. These are complementary evidence layers, not a unified raw dataset.
