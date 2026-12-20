# Manuscript claim-to-evidence matrix — v1

**Date:** 2026-12-19  
**Status:** WORKING MATRIX — each item must be checked against the exact cited source before final manuscript freeze.  
**Primary method:** constant-CP sensible-heat Problem Table Algorithm (PTA), engine v0.1.0.  
**Reproducibility command:** `python scripts/run_pta_reference_cases.py`.

## 1. Central claim and boundary

**Permitted central claim (provisional):** A source-preserving, provenance- and dependency-aware workflow can distinguish which published refinery stream tables are admissible for steady-state Pinch targeting, identify when arithmetic consistency is not independent measurement validation, and quantify how declared source/operating assumptions affect calculated utility targets.

**Not yet established:** novelty against the full literature; improvement over a competing decision framework; refinery-wide HEN optimum; economic optimum; temporal fouling prediction; independent industrial validation.

## 2. Numerical claims currently traceable to committed outputs

The following values are from `results/pta/CASE-SUMMARY-2026-12-18.csv` and `results/pta/CASE-RUNS-2026-12-18.json`. They are PTA calculations from published/transcribed source tables, not new plant measurements.

| Case / source | Inputs | ΔTmin | QHmin (kW) | QCmin (kW) | Heat recovery (kW) | Permitted interpretation |
|---|---:|---:|---:|---:|---:|---|
| Shiraz distillation 2016, Table I p.1270 | 7 streams | 22.3°C (source-reported optimum) | 0.000 | 0.273 | 25,812.816 | PTA reproduction from a published table; source authors calculated stream duties from operating inputs. |
| Zawia reformer 2026, Table 1 | 7 streams | 10°C | 4,158.104 | 3,640.845 | 4,469.398 | Declared sensitivity-grid scenario; not the source-reported optimum. |
| Zawia reformer 2026, Table 1 | 7 streams | 15°C | 4,255.414 | 3,738.156 | 4,372.088 | Same case, separate ΔTmin scenario. |
| Zawia reformer 2026, Table 1 | 7 streams | 20°C | 4,352.725 | 3,835.466 | 4,274.777 | Same case, separate ΔTmin scenario. |
| Zawia reformer 2026, Table 1 | 7 streams | 25°C | 4,450.035 | 3,932.777 | 4,177.467 | Same case, separate ΔTmin scenario. |
| Zawia reformer 2026, Table 1 | 7 streams | 30°C | 4,547.346 | 4,030.087 | 4,080.156 | Same case, separate ΔTmin scenario. |
| Zawiya CDU 2026, Table 1 pp.157–158 and Table 2 p.163 | 9 streams | 20°C (source-reported TAC optimum) | 23,457.156 | 10,882.814 | 47,800.391 | PTA reproduction from published CDU stream table; one Zawiya publication lineage, not independent refinery replication. |

For Zawia reformer, the 10→30°C grid changes QHmin by +389.242 kW, QCmin by +389.242 kW and heat recovery by −389.242 kW. These are deterministic model responses to the declared ΔTmin grid, not confidence intervals or probabilistic uncertainty.

Energy-identity residuals in the summary are approximately zero (maximum shown at floating-point scale). They demonstrate arithmetic consistency within the PTA implementation and its input representation; they do not demonstrate independent sensor accuracy, process closure from independent measurements or validation against plant historian data.

## 3. Claim map

| ID | Proposed manuscript statement | Evidence / exact repository path | Status | Allowed wording / limitation |
|---|---|---|---|---|
| C-01 | Three refinery case tables were processed through a common constant-CP PTA implementation. | `scripts/run_pta_reference_cases.py`; `results/pta/CASE-RUNS-2026-12-18.json`; `results/pta/CASE-SUMMARY-2026-12-18.csv` | Supported for the three implemented cases | Say “three published/transcribed refinery case tables”; do not say three independent plants/campaigns without lineage review. |
| C-02 | The implementation is versioned and records source/code/output hashes. | `results/pta/PROVENANCE-MANIFEST-2026-12-18.json`; `schema/pta_output_schema.json`; `pta.py`; `tests/test_pta.py` | Supported by manifest; CI must be cited for tested commit/run | Hashes establish byte identity/integrity, not authenticity or correctness of source values. |
| C-03 | Shiraz case has 7 streams, total hot duty 25,813.089 kW and cold duty 25,812.816 kW. | `results/pta/CASE-SUMMARY-2026-12-18.csv`; source: Khorshidi, Zare & Khademi (2016), Table I, printed p.1270; https://zenodo.org/records/1128147/files/10006068.pdf | Supported as source transcription + PTA output | Stream duties are author-calculated from operating inputs; exchanger-side residuals remain in case QA. Not independent measured-duty validation. |
| C-04 | Zawia reformer targets vary monotonically across ΔTmin 10–30°C in the existing five-point grid. | `results/pta/CASE-SUMMARY-2026-12-18.csv`; source: Eltnay et al. (2026), Table 1; https://doi.org/10.26629/jtr.2026.03 | Supported for the five computed grid points | Explicitly label the grid as analyst-declared sensitivity, not a probability distribution or source optimum. |
| C-05 | Zawiya CDU 2026 yields QHmin 23,457.156 kW, QCmin 10,882.814 kW and recovery 47,800.391 kW at ΔTmin 20°C. | `results/pta/CASE-SUMMARY-2026-12-18.csv`; Ali et al. (2026), Tables 1–2; https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181 | Supported as a computed case result | Preserve source enthalpy changes and known source-version issues; do not imply independent measurement validation. |
| C-06 | Zawiya CDU 2022/2024/2026 papers concern one Unit 10 site lineage; the 2024 and 2026 tables match, while 2022 has two material ΔH-column conflicts. | Rahouma et al. (2022), Table 1 p.6/Table 2 p.13; Rashed et al. (2024), Table 1 p.112; Ali et al. (2026), Table 1 pp.157–158 and Table 2 p.163; row-level crosswalk CSV. | Supported by full-text row comparison | Do not count papers as independent refinery datasets or describe 2022 differences as proven operating-condition changes. |
| C-07 | Preem Part II supplies 31 published stream rows from two units, not the full refinery inventory. | `datasets/Preem-LYR-2013/part-ii-2014/QA-REPORT.md`; Åsblad et al. (2014), Table 5 p.18 (19 ICR 810 rows) and Table 6 p.27 (12 MHC 240 rows); Andersson et al. (2013), Section 2.1 pp.4–5. | Supported as a secondary source-table dataset | 31 selected steady-state rows only. Part II builds on Part I; the complete Part I workbook is administered by CIT, not publicly embedded. Source data include estimates and instrument/property uncertainty; no historian or independent validation claim. Copyrighted report; no open redistribution licence identified. |
| C-08 | The 2020 212-stream Swedish refinery case is the Preem LYR site lineage; it supports aggregate energy-target comparisons but not stream-level reconstruction from the accessible paper. | `datasets/Swedish-refinery-2020/QA-REPORT.md`; Svensson et al. (2020), Section 2.2 pp.6–7 and references 44–45 p.28; DOI 10.3390/en13040958. | Supported for site identity and aggregate figures | The 2020 paper cites both Preem LYR Part I/II reports; 90 cold + 122 hot streams. Article states 2008 collection, while Part I says 2010-04-23 screenshots and 2011 inventory. Same site established; exact 212-row overlap with Part I/II unproven. No complete machine-readable 212-row table; do not invent rows or count as a separate site/campaign. |
| C-09 | EORC/Esfahan publications report a 1,256-day E155AB operating-data analysis, but the raw row-level time series is not archived here. | `datasets/industrial-refinery-fouling/EORC-ESFAHAN/QA-REPORT.md`; `research-management/PUBLIC-REFINERY-DATASET-SUITABILITY-REVIEW-2026-12-19.md` | Supported as literature-evidence statement | Do not use plotted summaries as timestamped training/holdout data; do not merge E155AB, E155X and foulant sample chemistry. |
| C-21 | The Preem 2015 HCU thesis provides a 19-row source stream table and 32 temperature variables, but four temperature entries are estimates and it shares the 2014 ICR 810 table lineage. | `datasets/Preem-LYR-2014/` and `datasets/Preem-LYR-2013/part-ii-2014/`; Murcia Mayo (2015), Section 4.1 pp.22–23, Appendix 9.1 Tables 9.1–9.2 pp.59–60. | Supported by full-text review | Not 32 independently measured temperatures: T2/T28/T29/T32 are estimates; repeated readings for T5/T7/T14/T26 are averaged. Table 9.1's printed FCP unit “MJ/Kg” is dimensionally inconsistent with its tabulated Q/ΔT arithmetic. The 2015 HCU data are one apparent lineage with 2014 ICR Table 5, not a second independent dataset; all 19 IDs/temperatures align after rounding, while 18/19 duties match at 0.1 MW and 810-5B remains 23.3 vs 23.36435 MW. |
| C-22 | The 2023 SOPC Suez ADU case is an actual industrial two-mode HEN study, but its stream tables S1/S5 have not been obtained and the source declares the data confidential. | `datasets/Suez-refinery-ADU-2023/QA-REPORT.md`; Abo-mousa et al. (2023), Section 3 pp.3–4, Table 3 p.4, Table 4 p.8, Data Availability p.9, supplementary Tables S1/S5. | Supported for site, scope and published aggregates | No stream-level values may be inferred from aggregate tables. Mode 1 source mismatch retained: 26.0941 vs 25.816 MW cold baseline; 22.86 vs 22.80 MW target. Mode 2 Table 4 gives 28.24/30.3941 MW base utilities and 22.2743/24.412 MW graphical solution. Confidential underlying data; no historian or independent post-retrofit measurement. |
| C-10 | REF-X cannot support exact 1,240-day replay or independent temporal validation from current archived data. | `research-management/REFX-MODEL-INPUT-SUFFICIENCY-AUDIT-2026-12-17.md` | Supported | Published parameters may support bounded scenarios only after equation/initial-state checks; raw series and tags are absent. |
| C-11 | No raw refinery Historian cohort or independent cross-refinery raw validation has been acquired in the audited corpus. | `research-management/PUBLIC-REFINERY-DATASET-SUITABILITY-REVIEW-2026-12-19.md`; `research-management/DATA-ACCESS-BLOCKER-RESOLUTION-PLAN-2026-12-17.md`; validation protocol | Supported for current repository audit | Phrase as “not acquired in this study/repository”; do not claim no such data exist anywhere. |
| C-12 | EXP-21N establishes an LP relaxation lower bound of 24 with 84 fractional binary variables, not a feasible integer HEN. | `results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json`; independently inspected workflow artifact `pta-and-sensitivity-outputs-50508740185` from run 50508740185 | VERIFIED / SUPPORTED as a diagnostic only | Use only as a transparent solver limitation/diagnostic; LP optimality does not prove integer feasibility or infeasibility. |
| C-13 | CDU above-pinch MILP did not produce a primal incumbent within 300 s. | `results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json`; `research-management/server-reports/2026-12-19/`; experiment register | VERIFIED as NOT_SOLVED | Must not be called infeasible, optimal or a completed HEN design. |
| C-15 | The manuscript does not claim novelty for fouling monitoring, cleaning scheduling, real-time HEN monitoring or stream-splitting-aware super-targeting. | `TrafczynskiMarkowskiUrbaniec2023CleaningScheduling`; `MohammedBinShams2025LeakDetection`; `UlyevBoldyryevKuznetsov2023SuperTargeting` in `references/references.bib` and `references/CITATION-MAP.md` | Supported as a prior-art boundary; full-text depth varies by source | Describe the present contribution as evidence-aware reproduction and claim qualification; do not claim first-in-field status for these adjacent methods. |
| C-14 | The proposed provenance-aware workflow is novel. | Initial prior-work map: `research-management/PROVISIONAL-NOVELTY-AND-PRIOR-WORK-MAP-v1.md` | NOT ESTABLISHED | State as a research objective/contribution candidate until multi-database search and closest-work comparison are completed. |

## 4. Important source and method references

- Khorshidi, Zare & Khademi (2016), Shiraz distillation, Table I, printed p.1270: https://zenodo.org/records/1128147/files/10006068.pdf
- Eltnay et al. (2026), Zawia reformer, Table 1, DOI 10.26629/jtr.2026.03: https://doi.org/10.26629/jtr.2026.03
- Ali et al. (2026), Zawiya CDU, Tables 1–2, DOI as displayed by journal 10.5281/bjwzfy38: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181
- Svensson et al. (2020), Swedish refinery aggregate targeting, DOI 10.3390/en13040958: https://doi.org/10.3390/en13040958
- Andersson et al. (2013) and Åsblad et al. (2014), Preem LYR: https://research.chalmers.se/en/publication/193621 and https://research.chalmers.se/en/publication/198580
- REF-X: https://doi.org/10.3390/pr8121623 and https://doi.org/10.1080/01457632.2021.1963537
- EORC/Esfahan E155AB (2017): https://doi.org/10.1016/j.apenergy.2017.10.018

## 5. Items that must be completed before manuscript freeze

- [ ] Re-open the exact EXP-21N/21L JSON, logs and run metadata; cite exact paths and CI run/commit.
- [ ] Verify CI run/commit associated with the PTA manifest and current branch HEAD; do not cite a nearby but different commit.
- [ ] Re-run `python scripts/run_pta_reference_cases.py` on a clean checkout and compare generated JSON/CSV/manifest hashes.
- [ ] Retrieve and inspect the source-version and printed-precision sensitivity CSVs before quoting their results.
- [ ] Confirm the final primary case eligibility list and decide whether Kaduna VDU and Preem remain supplementary.
- [ ] Complete focused literature search and DOI verification for the closest prior studies.
- [ ] Review all figure files and ensure their input CSVs and captions match the manuscript.
- [ ] Add exact source page/table references to every numeric row in the final manuscript.
- [ ] Obtain an independent human technical review if available; otherwise disclose single-reviewer limitations.

## 6. Superseding evidence update — 2026-12-20

This section supersedes the older checklist and snapshot counts above where they conflict with the current branch state. The original matrix remains a historical record of the 2026-12-19 review.

### Added numerical implementation evidence

| ID | Claim | Evidence | Current status | Permitted interpretation |
|---|---|---|---|---|
| C-16 | Xu et al. (2022) Case Study 1 reproduces the published minimum utility targets at ΔTmin=19°C. | `research-management/EXTERNAL-HEN-BENCHMARK-VALIDATION-v1.md`; workflow run `50527925587`; DOI `10.3390/pr10081459`, Table 2. | PASS; QHmin 12,410.1 vs 12,410 kW; QCmin 10,323.3 vs 10,323 kW; differences 0.1 and 0.3 kW, within ±1 kW. | Numerical implementation verification using rounded published inputs; not independent plant validation. |
| C-17 | Xu et al. (2022) Case Study 2 reproduces the published minimum utility targets at ΔTmin=10°C. | `research-management/EXTERNAL-HEN-BENCHMARK-CASE2-VALIDATION-v1.md`; artifact `17326075870`; workflow run `50528173941`; DOI `10.3390/pr10081459`, Table 4. | PASS; QHmin 10,956.8 vs 10,958 kW; QCmin 0 vs 0 kW; differences 1.2 and 0 kW, within ±2 kW. | Second case from the same Xu et al. publication; not a second independent source or refinery. |
| C-18 | Independent shifted-interval implementation agrees with the production PTA engine on the archived case inputs. | `results/validation/INDEPENDENT-PTA-CROSSCHECK-v1.json`; `results/validation/INDEPENDENT-PTA-CROSSCHECK-v1.csv`; workflow run `50527364220`. | PASS; 3 source datasets, 7 executions, maximum absolute difference 0 kW. | Independent implementation, but same transcribed stream inputs; not independent source-data or field validation. |
| C-19 | Four property-based tests cover permutation, uniform temperature translation, CP scaling and split/merge invariance. | Test files and fix commit `3f328c183cf7848470bed93dad084b9cef4ff2c9`; CI run `50531995317`. | PASS; 9 tests passed in 0.06 s. | Software-property checks only; not a substitute for external data validation. |
| C-20 | EXP-21D and EXP-21L use different candidate-edge scopes. | `manuscript/MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md`; `research-management/MANUSCRIPT-NUMERICAL-CROSSCHECK-2026-12-19.md`. | Clarified: EXP-21D has 180 edges across both pinch regions (90+90); EXP-21L has 90 above-pinch edges only. | Do not describe this as a 50% reduction in the same model. |

### Bibliography and manuscript synchronization

- Current central bibliography snapshot: 42 BibTeX records, 42 CSV records and 42 numbered working references in the assembled master. The Xu et al. (2022) record is present in the BibTeX, CSV and citation map.
- The 2022 Case 1 and Case 2 benchmark results are both from the same article. The manuscript abstract, Methods, Results, main text and citation map have been updated accordingly.
- The earlier checklist items to verify the existence of the Xu benchmark cases and the four property tests are superseded by the completed checks above. Other checklist items remain open unless separately evidenced.

### Still open before freeze

- Sentence-by-sentence verification that each substantive manuscript claim is supported by the exact cited page/table; the 42/42 register match is only a key-level/presence check.
- Resolve Shiraz pagination conflict against the canonical journal record; complete NPTEL and Cornell metadata only from verifiable source information.
- Re-run the PTA reference-case command on a clean checkout and compare JSON/CSV/manifest hashes.
- Finish the final case-eligibility decision and exact source-page/table citations for all numeric rows.
- Review all seven SVG figures against their source CSV/JSON and complete grayscale/print-size inspection.
- Obtain independent human technical review if available; otherwise disclose the single-reviewer limitation.
- Regenerate `manuscript/ARTICLE-COMPLETE-HTML-FA.html`: the currently committed HTML predates the 2026-12-20 abstract/benchmark and EXP-21 edge-scope updates and is stale.


## 7. Source-page locator audit — 2026-12-20

The page/table audit below supersedes any less precise locator wording in the working rows above, but does not close the full sentence-level citation audit.

| Claim ID | Verified locator | Qualification |
|---|---|---|
| C-03 Shiraz stream table | Khorshidi et al. (2016), Table I, printed p. 1270 | Five hot + two cold streams. The paper says stream duties are calculated from extracted operating temperatures/flow data; they are source-calculated values, not independent measured duties. |
| C-05 Zawiya CDU 2026 targets | Ali et al. (2026), Table 1, printed pp. 157–158; Table 2, printed p. 163 | Nine-stream input table and reported ΔTmin/utility/recovery values checked in the full publisher PDF. |
| C-06 Zawiya publication lineage | Rahouma et al. (2022), Table 1 p.6; Rashed et al. (2024), Table 1 p.112; Ali et al. (2026), Table 1 pp.157–158. | All nine Ts/Tt/CP values match across the three versions at displayed precision. The 2024/2026 ΔH values match; the 2022 C-1/C-2 ΔH values conflict with CP·|ΔT| by +2,011.296 and −2,385.592 kW. 2022 Table 2 p.13 also reports total utility 34,340 kW although its QHmin+QCmin is 34,714.3 kW. One site lineage; no proof of a new operating campaign. |
| Fouling prior-art: Rijeka 61,170 rows | Ujević Andrijić & Rimac (2025), Table 1, PDF p. 9; data collection and Table 2, PDF p. 10; Data Availability Statement, PDF p. 30 | One exchanger, 5-minute sampling, 61,170 points; data on request, not public raw data. |

Open task: complete page/table and semantic citation audit of every substantive claim in the Supplementary Material. The three Zawiya CDU source tables and Eltnay Table 1 have now been located and cross-checked; see references/CITATION-MAP.md and research-management/ZAWIYA-CDU-SOURCE-VERSION-RECONCILIATION-2026-12-20.md.


| Fouling prior-art: 1,240-day refinery case | Lozano-Santamaria & Macchietto (2020), *Processes* 8(12), 1623, Section 6.1, Figs. 14–16, Appendix A Tables A2–A3; Lozano-Santamaria & Macchietto (2022), *Heat Transfer Engineering* 43(15–16), pp. 1349–1364, Fig. 6, Tables 3–4, Fig. 8 | Five exchanger units/four double-shell units represented as nine; measured inlet flow/temperature histories are daily averages over 1,240 days. The 2020 closed-loop “plant” is simulated with the predictive model under controlled parameter mismatch; the 2022 37-exchanger/eight-HEN comparison also uses Model-A-generated trajectories. Table 3 CSV is an equipment/model specification, not the historian series. Preserve unresolved source wording (“five inlet streams” versus “crude oil and five recycle streams”). One shared refinery lineage; no public row-level raw historian export. |


| Zawiya CDU three-version reconciliation | Rahouma et al. (2022), Table 1 p.6 and Table 2 p.13; Rashed et al. (2024), Table 1 p.112; Ali et al. (2026), Table 1 pp.157–158 | All nine Ts/Tt/CP values match across versions at displayed precision. 2024/2026 ΔH match and satisfy CP·|ΔT| to rounding; 2022 C-1/C-2 ΔH do not. 2022 QHmin exceeds the CP/T-based PTA by 374.344 kW, and its Table 2 total-utility row is 374.3 kW below QHmin+QCmin. One site lineage; preserve versions and avoid claiming a proven operating-data revision. |


| Zawia catalytic reformer source locator | Eltnay et al. (2026), Table 1, printed p.28 | Seven source rows (3 hot, 4 cold); all row-wise CP·|ΔT| checks pass to displayed precision. Source reports QHmin/QCmin 4,450.09/3,932.73 kW at ΔTmin=25°C; repository PTA gives 4,450.035/3,932.777 kW. No raw historian is published. |


## Citation-control addendum — 2026-12-20

The central register and assembled manuscript are aligned at 44 BibTeX keys, 44 CSV records and 44 numbered references (1–44). Automated first-author/year presence was found for all registered references across the main manuscript and supplement; this is not semantic claim verification. Exact numeric/source locators for the three primary refinery cases are recorded in the existing source audit and citation map; supplementary-material claims still require expert sentence-level review.

The HEN-2 discussion now cites Patil et al. (2023) as the inspected source and labels the attribution to Smaïli et al. (2002) as secondary. The original 2002 paper was not independently inspected in this audit, so it is not presented as a directly verified primary source.
