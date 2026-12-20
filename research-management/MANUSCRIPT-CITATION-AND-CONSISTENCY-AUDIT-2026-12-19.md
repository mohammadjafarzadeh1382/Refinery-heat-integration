# Manuscript citation and consistency audit — 2026-12-19

**Repository:** `mohammadjafarzadeh1382/Refinery-heat-integration`  
**Branch:** `feature/pta-engine-v0.1`  
**Audit scope:** central BibTeX/CSV/citation map and six manuscript drafts (Introduction, Methods, Results, Discussion, Conclusions, Abstract).  
**Status:** First-pass automated crosswalk plus targeted primary-publisher verification. This is not a full sentence-by-sentence peer review.

## 1. Bibliography register integrity

- BibTeX records: **33**.
- CSV records: **33**.
- BibTeX keys absent from CSV: **0**.
- CSV keys absent from BibTeX: **0**.
- Citation-map keys absent from BibTeX: **0**.
- The register and citation map therefore have complete key-level coverage at this revision.
- The Apio (2020) doctoral dissertation was added as a distinct full-text-reviewed technical source; the 2023 publisher article remains abstract-reviewed because its full-text endpoint was inaccessible.
- This check does not prove that every source is cited in the final manuscript or that every cited claim is supported by the exact source passage.

## 2. Confirmed corrections applied

1. **Introduction — missing source citation for the Rijeka observation count and data-access statement.** The sentence reporting 61,170 five-minute observations and stating that the data are available on request now ends with the explicit citation `(Ujević Andrijić and Rimac, 2025)`.
2. **Methods — software provenance.** The sentence identifying SciPy/HiGHS and PySCIPOpt/SCIP now cites the corresponding software/method records: Virtanen et al. (2020), Huangfu and Hall (2018), Maher et al. (2016), and Hojny et al. (2025).
3. **Methods — two-author citation form.** The short reference list's `Lozano Santamaria et al. (2020)` was corrected to `Lozano Santamaria & Macchietto (2020)`; the source has two authors.
4. **Methods — stale bibliography count.** The editorial note was corrected from 15 to 20 BibTeX records.
5. The four software references were added to the Methods working reference list so the newly explicit software citations have corresponding entries.

## 3. Primary-source verification completed in this pass

### Ujević Andrijić and Rimac (2025)

The publisher full text reports:
- the refinery exchanger series contains **61,170 observations** sampled every **five minutes**, covering slightly more than seven months (publisher full-text lines 374–376);
- the data-availability statement says the data are available **on request from the corresponding authors**, not as a public direct download (lines 637–639);
- the study concerns one industrial heat exchanger in a refinery preheat train (title and Methods section).

This supports the manuscript's narrow claim that the series is described in the literature but is not presently an openly downloadable raw dataset. It does not imply that a request has been made or that the project has acquired the data.

### Apio et al. (2023)

The Taylor & Francis publisher record confirms the article title, five authors, journal, volume/issue, pages, DOI and its application to an actual crude-oil distillation-unit preheating train. The publisher full-text endpoint was inaccessible in this audit, so the 2023 article itself remains abstract-reviewed, not full-text-reviewed. A publicly accessible 2020 doctoral dissertation by the same lead author was then examined in full, particularly Chapter 4 (pp. 53–74), as a detailed technical companion/precursor source. Do not silently transfer every thesis detail to the 2023 article without a direct full-text comparison.

## 4. Remaining bibliography and citation issues

| Severity | Item | Finding / required action |
|---|---|---|
| High | Shiraz 2016 metadata | The CSV explicitly records conflicting pagination: the archived PDF uses 1269–1276 while WASET metadata lists 1277–1284. Resolve against the journal's canonical record before submission; do not silently choose one. |
| Medium | NPTEL benchmark | The BibTeX/CSV record has no publication year or named course author. The manuscript appropriately uses “n.d.” in Results, but the record should be completed from the PDF's own title/metadata if available. |
| Medium | Cornell benchmark | The web teaching resource has no publication date in the register. Retain “n.d.” unless a verifiable page date or named author is established; verify the exact worked-example values and textbook attribution at manuscript freeze. |
| Medium | DOI-less primary sources | DOI is not recorded for the 2016 Shiraz and 2022/2024 Zawiya records. Stable source URLs are present; confirm whether a DOI exists rather than inventing one. |
| Medium | Reference formatting | The manuscript uses author–date citations, while Methods contains a provisional mixed-format reference list and a separate central BibTeX file. At manuscript freeze, choose one journal style and generate one authoritative bibliography; avoid duplicate/partial reference lists. |
| Medium | Software citations | The Methods text now cites the software sources, but the official HiGHS software citation/release reference is not separately represented in the current 20-record register. Add it only after identifying the exact HiGHS release actually used and its recommended citation. |
| Medium | Full-text claim verification | Apio, Ren, Lozano-Santamaria (2020/2022), Dologlu and Patil (2022/2023) are not all marked full-text-reviewed in the CSV. Keep claims at abstract/metadata-supported level until the exact passages and data statements are checked. |
| Low | Author-name typography | Preserve the distinct source spellings “Lozano Santamaria” (2020) and “Lozano-Santamaria” (2022) consistently with the respective source records; do not normalize them into one spelling without publisher evidence. |

## 5. CI and revision-provenance consistency

The Results draft contains historical CI run identifiers and a branch-head SHA in its reproducibility narrative. The current branch HEAD at audit start was `4e01ada14257d74b6fd95d9fc899fac971931f17`, so the older SHA embedded in the Results text must not be presented as the current branch head. The run IDs should be described as historical runs for their respective revisions, not as evidence that the present manuscript-only commits were tested. A fresh workflow run should be requested after the next substantive code change; manuscript-only changes may not trigger the configured workflow path filters.

## 6. Scientific-claim controls retained

- A published industrial data series is not equivalent to project access to raw data.
- The Rijeka data request remains unsent unless a later, separately recorded action confirms otherwise.
- No raw historian acquisition, temporal fouling validation or cross-refinery generalization is claimed.
- The 2022/2024/2026 Zawiya CDU papers remain one case lineage, not independent refinery replications.
- The above-pinch CDU optimization remains **NOT_SOLVED**, not infeasible.
- Software CI is evidence of declared workflow execution, not independent scientific or industrial validation.

## 7. Files changed by this audit

- `manuscript/INTRODUCTION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`: explicit citation added to the Rijeka data-access/observation-count statement.
- `manuscript/METHODS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`: software citations and matching working references added; two-author citation form and bibliography count corrected.
- `research-management/MANUSCRIPT-CITATION-AND-CONSISTENCY-AUDIT-2026-12-19.md`: this audit record.

## 8. Outstanding work

1. Resolve the Shiraz pagination conflict from the journal's canonical metadata.
2. Complete NPTEL and Cornell metadata checks against the source documents/pages.
3. Inspect the full texts and data statements of the remaining fouling references before strengthening any literature claims.
4. Reconcile all manuscript CI descriptions and historical SHAs with the exact workflow-run commit SHAs.
5. At manuscript freeze, generate a single journal-style bibliography and run a final uncited-reference / missing-reference scan.

**No pull request was merged.**


## 9. Follow-up source-metadata resolution — 2026-12-19

A second primary-source pass resolved the three open teaching/primary-source metadata items:

### Shiraz 2016 — pagination and DOI

The WASET article landing page identifies the article and explicitly displays DOI **10.5281/zenodo.1339582**. Its BibTeX export gives publisher pagination **1277–1284**. The archived PDF itself prints page labels **1269–1276**, with Table I on PDF-labelled page 1270. These are two different pagination conventions in the available records. The central bibliography now uses the publisher's bibliographic pagination (1277–1284) and DOI; the PDF page labels are retained in the note solely to locate the transcribed source table. No DOI has been guessed. The earlier statement that no DOI was recorded is superseded.

### NPTEL Tutorial-02

The source PDF itself identifies the title “Tutorial-02: Problem Table Analysis” and the worked Problem 1, but does not state an individual tutorial author or publication year. The associated course syllabus and course catalogue identify course code **103107094**, “Process Integration,” IIT Roorkee; the course catalogue identifies **Prof. B. Mohanty** as instructor. The record now includes this course context but deliberately retains **n.d.** and does not misattribute course authorship to the instructor.

### Cornell Pinch Analysis page

The live Cornell Process Design page identifies **Micah Zuckerman** as author and **2015** as the page date; Jian Gong and Fengqi You are listed as stewards. The bibliography and CSV now record the named author and year rather than treating Cornell as a corporate author with no date.

### Files updated

- `references/references.bib`: Shiraz DOI and publisher pagination corrected; NPTEL course context added; Cornell author/year corrected.
- `references/references.csv`: matching metadata and source-status notes updated.
- `research-management/MANUSCRIPT-CITATION-AND-CONSISTENCY-AUDIT-2026-12-19.md`: this addendum records source evidence and the exact decisions.

### Remaining limitations

- The NPTEL item remains an undated course tutorial PDF; the course instructor is not asserted to be its individual author.
- The Cornell worked example is attributed by the page to Towler and Sinnott; verify the exact textbook edition and page before final journal formatting.
- This resolves bibliographic metadata, not every numerical/source-content claim in the two educational benchmarks.


## 10. Full-text audit — Lozano-Santamaria and Macchietto (2022) — 2026-12-19

The publisher full text and PDF material for *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling* were reviewed (DOI: 10.1080/01457632.2021.1963537). This upgrades the CSV status from abstract-reviewed to full-text-reviewed and materially narrows the permissible novelty claims.

### Model architecture and fouling formulation

- **Model A:** high-fidelity, two-dimensional distributed dynamic shell-and-tube exchanger model, resolving axial and radial effects and including energy balances, heat transfer, fouling/deposit evolution and hydraulic pressure-drop behaviour.
- **Model B:** lower-order dynamic model, radially distributed but axially lumped, intended to be computationally tractable for optimization.
- Both models are embedded in a fixed, known HEN topology and exchanger geometry. Network inputs include inlet temperatures, flow rates, enthalpy and physical-property models; outputs include exchanger/network outlet temperatures, duties and pressure drops.
- The fouling formulation uses the Ebert–Panchal deposition/removal structure: dRf/dt = α Re^(-0.66) Pr^(-0.33) exp[-Ef/(R Tf)] − γτ. The paper explicitly distinguishes fouling resistance from a fouling rate and notes that parameters must be estimated from plant or experimental data. Deposit thickness and hydraulic effects are linked through deposit conductivity/composition assumptions.
- Operational decisions include continuous flow-split profiles and discrete cleaning allocations/timing. The article describes simultaneous optimization of cleaning schedule and branch flow distribution, with a predictive one-year horizon; the simpler-model decisions are subsequently simulated with Model A.

### Evidence and case-study separation

1. The 37-exchanger/eight-network exercise compares Model B against Model A over estimation/prediction horizons of 90, 180, 270 and 365 days. This is a model-comparison exercise; it must not be described as 37 independent plant historian datasets.
2. The separate industrial example is the hot end of a real refinery preheat train. It contains five exchanger units (four double-shell exchangers) and reports plant measurements of flow rates and stream temperatures as daily averages over 1,240 days. It is not equivalent to a public, independently downloadable historian cohort.
3. For the industrial example, the paper reports a 0.31 K average error in crude temperature entering the furnace and a 1.4% difference between Model B's predicted annual operating cost ($13.7 million) and Model A's simulated cost ($13.4 million). These are the paper's model-prediction/simulation comparison results, not results from the present repository.
4. The article material reviewed exposes exchanger/network specifications and operating-property tables, but no public row-level 1,240-day historian export or explicit data-repository link was located. No definitive standalone data-availability statement was identified in the reviewed material. Therefore the correct register wording is “row-level public series not located in reviewed article material”; do not assert that the authors refused access or that the data are categorically unavailable.

### Lineage and novelty implications

- The 2022 article directly establishes prior art for dynamic refinery preheat-train modelling, Ebert–Panchal fouling dynamics, parameter fitting, cleaning scheduling, flow-split optimization and model-based operational assessment.
- The 2020 Lozano Santamaria and Macchietto paper develops closed-loop cleaning-schedule stability metrics and applies them to illustrative and industrial refinery-preheat-train cases. It further bounds any claim of novelty in closed-loop schedule stability.
- Remove or prohibit any “first dynamic refinery fouling model,” “first simultaneous cleaning and flow optimization,” or equivalent first-of-kind claim.
- The defensible scope of the present manuscript remains the evidence-aware reproduction and audit of published steady-state heat-integration cases, explicit source-lineage and arithmetic qualification, restricted HEN allocation experiments, and a transparent statement of what would be required for independent temporal fouling validation. It is complementary to the dynamic-control literature, not a replacement for it.

### Source locations used for this audit

- Taylor & Francis full-text article: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537
- Publisher abstract/metadata and article scope: https://www.tandfonline.com/doi/abs/10.1080/01457632.2021.1963537
- Publisher PDF tables/equations: https://www.tandfonline.com/doi/pdf/10.1080/01457632.2021.1963537
- 2020 companion full text: https://www.mdpi.com/2227-9717/8/12/1623

### Files updated in this pass

- `references/references.csv`: status changed to `full_text_reviewed`; scope and data-access wording qualified.
- `references/CITATION-MAP.md`: detailed prior-art boundary added.
- `manuscript/DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`: full-text-supported comparative paragraph added to Section 5.5.
- This audit report: full-text findings and novelty controls recorded.

This review is a source-level literature audit, not an independent reproduction of the authors' simulation or optimization results.


## 11. Full-text audit — Lozano Santamaria and Macchietto (2020) — 2026-12-19

The full 33-page publisher article, *Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling* (DOI: 10.3390/pr8121623), was reviewed. The CSV status is upgraded from abstract-reviewed to full-text-reviewed.

### Scope and methods

- The paper assumes a closed-loop nonlinear model predictive control (NMPC) setting in which cleaning schedules and flow-distribution controls are repeatedly re-optimized as operating information changes.
- It develops schedule-instability measures for task allocation, task sequence and task starting times, including time-weighted measures that distinguish changes close to execution from changes farther in the future.
- Three mitigation strategies are evaluated: a terminal-cost penalty, fixing a subset of scheduling decisions in the future horizon, and penalizing changes between consecutive schedules.
- The paper includes an illustrative four-exchanger preheat train and a separate industrial refinery case. The industrial case includes nine shell-side exchanger units (E01A/B through E05A/B) and an operating horizon of 1,240 days; the article evaluates economic performance versus schedule instability under alternative penalty settings.

### Relationship to the 2022 paper and evidence lineage

The 2020 industrial case uses the same nine exchanger identifiers and 1,240-day horizon later described in the 2022 assessment as a five-unit network with four double-shell exchangers. The 2022 paper focuses on comparing dynamic model fidelity and using the simpler model for a one-year cleaning/flow-split optimization; the 2020 paper focuses on the stability of successive closed-loop schedules and the trade-off between schedule stability and operating cost. The matching equipment labels and horizon strongly indicate a shared industrial case lineage. For the project's evidence register, these publications must not be counted as two independent refinery datasets or replications.

### Data-access boundary

The article presents case parameters, schedules, metrics and results, but the reviewed material did not reveal a separate publicly downloadable row-level 1,240-day historian export. This is a bounded search finding, not proof that the authors cannot provide the underlying data. Do not describe the 2020/2022 lineage as an acquired raw dataset.

### Novelty implications

- Closed-loop cleaning schedule stability metrics and mitigation strategies are established prior art.
- Online cleaning scheduling and flow-distribution control for refinery preheat trains are established prior art.
- The 2020 and 2022 papers are complementary methodological contributions around what appears to be the same industrial case lineage: schedule stability (2020) and model-fidelity/optimization assessment (2022).
- The present manuscript should not claim a new NMPC fouling-control method, a first schedule-stability framework, or two independent refinery validations from these two publications.

### Source locations

- Publisher full text: https://www.mdpi.com/2227-9717/8/12/1623
- Publisher PDF: https://www.mdpi.com/2227-9717/8/12/1623/pdf?version=1607516110
- Imperial College repository record: https://spiral.imperial.ac.uk/entities/publication/2c5fc14c-b690-404c-8738-8767ad5b91ff

### Files updated

- `references/references.csv`: status changed to `full_text_reviewed`, case lineage and data-access wording qualified.
- `references/CITATION-MAP.md`: schedule-stability methods and shared-case caution added.
- `manuscript/DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`: novelty boundary and case-lineage caveat added to Section 5.5.
- This audit report: full-text findings recorded.

This review is a source-level literature audit, not a reproduction of the closed-loop optimization experiments.


## 12. Full-text technical audit — Apio (2020) dissertation / Apio et al. (2023) article — 2026-12-19

### Source-access distinction

The Taylor & Francis record for Apio et al. (2023), DOI 10.1080/00986445.2023.2202316, verifies the bibliographic metadata and abstract-level scope: constrained Kalman filtering with smoothing is applied to an actual crude-oil distillation-unit preheating train. The publisher full-text endpoint was not accessible in this audit. Therefore the 2023 article remains marked `publisher_abstract_reviewed`, not full-text-reviewed.

A publicly accessible 2020 doctoral dissertation by the same lead author was examined in full: Andressa Apio, *Estimação de parâmetros em tempo real através de filtro de Kalman com janela robusta suavizante e estimadores de estados não lineares*, Universidade Federal do Rio Grande do Sul (2020), Chapter 4, pp. 53–74. This is a detailed technical companion/precursor source for a closely related refinery PHT case. The thesis chapter and 2023 article share the same lead author, estimator family and industrial application; this is a likely shared case lineage, but exact identity of the 2023 article's final dataset is not asserted without direct article full-text comparison.

### Case and data provenance in the dissertation

- The case is a Brazilian refinery crude-distillation preheat train with **five heat exchangers** (HE-1 to HE-5).
- Process measurements were collected from **OSIsoft PI ProcessBook**; exchanger geometry/equipment parameters came from equipment datasheets.
- The chapter describes **255 days** of data at a **10-minute sampling interval**. This implies a nominal cadence, not a verified count of complete observations; do not calculate a row count without the actual exported file and missingness audit.
- The measured variables include hot- and cold-side inlet/outlet temperatures and flow rates. Some temperatures are unavailable, especially around HE-2/HE-4; the estimator reconstructs missing temperatures using the network model and available measurements.
- The dissertation does not provide the raw row-level PI historian export as a public downloadable dataset. A public dissertation PDF is not equivalent to public access to the underlying operating records.

### Model and estimator details

- Each exchanger uses lumped dynamic energy balances for the tube- and shell-side outlet temperatures, using inlet temperatures, mass flow rates, heat capacities, thermal capacitance/holdup, overall heat-transfer coefficient and LMTD.
- The overall heat-transfer relation includes inner/outer convective resistances, wall conduction and combined fouling resistance; the chapter defines Rf = Rf,i + Rf,o.
- **Critical modelling qualification:** the fouling resistance is augmented as a state with **dRf/dt = 0** (Equation 4.14). It is therefore estimated as a quasi-constant/slowly adapting state that absorbs mismatch in the simplified heat-transfer model. It is not a mechanistic deposition/removal kinetic law such as Ebert–Panchal.
- The state vector comprises Rf, tube-side outlet temperature and shell-side outlet temperature for each exchanger. Across the network, the chapter reports 15 equations, 15 states, 8 output measurements and 19 input measurements; observability is assessed using the Popov–Belevitch–Hautus criterion.
- The CEKF uses a constrained quadratic estimation problem with state and output bounds, followed by backward Rauch–Tung–Striebel smoothing. The reported smoothing horizon is N=4. The estimator runs forward through the measurements and the smoother uses later measurements to refine earlier state estimates.
- The chapter states that the implementation was coded in Python 2.7 and the model implemented in JModelica; these are historical software details, not the software stack used in the present repository.

### Assumptions, results and limitations

- Fluid density, viscosity, thermal conductivity and heat capacity are treated as constant for simplification, although the text acknowledges that properties vary with temperature and crude-oil API gravity.
- The fouling resistance is used to absorb model bias arising from the simplified model and uncertain fluid properties. This makes its estimated trajectory not uniquely attributable to deposit growth alone.
- Monitoring is interpreted after an initial convergence period; the reported fouling plots begin around day 20.
- The chapter reports near-zero estimated fouling slopes for HE-3 and HE-4, a slightly positive slope for HE-1, delayed convergence for HE-2 due to missing measurements, and a positive slope for HE-5. For HE-5, the hot-to-cold temperature exchange is reported to decline from about 80 °C to about 60 °C over the 255-day period.
- The authors explicitly note random variations in estimated Rf and identify unmodelled fluid-property changes as a plausible influence. They recommend better fluid-property information to improve monitoring.

### Novelty and data implications for the present study

- Do not claim novelty for applying a constrained Kalman filter/smoother to monitor fouling and reconstruct missing temperatures in a real refinery preheat train.
- Do not describe this work as a deposition/removal-kinetics model or as an optimized cleaning-schedule controller; the thesis chapter uses dRf/dt=0 and does not optimize cleaning.
- Do not claim the 255-day time series is openly downloadable or available to this project. The thesis reports PI ProcessBook as its source but does not publish the row-level historian export.
- Treat the dissertation and the 2023 article as a likely common case lineage, not two independent refinery datasets.
- The remaining defensible distinction for the present paper is still evidence-aware reproduction and audit of published steady-state heat-integration cases, with explicit limitations around the acquisition of independent raw temporal historian data.

### Files updated

- `references/references.bib`: added the 2020 doctoral dissertation as a separate citable source.
- `references/references.csv`: clarified the 2023 article's abstract-only status and added a full-text-reviewed dissertation record with the raw-data limitation.
- `references/CITATION-MAP.md`: distinguished publisher article scope from dissertation technical detail and recorded the likely shared case lineage.
- `manuscript/METHODS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`: added the dissertation to the working reference list.
- `manuscript/DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`: added method, data, assumptions, limitations and novelty-boundary analysis.

### Primary source locations

- Apio et al. (2023), Taylor & Francis publisher record and abstract: https://www.tandfonline.com/doi/abs/10.1080/00986445.2023.2202316
- Apio (2020), UFRGS public doctoral dissertation, Chapter 4, pp. 53–74: https://lume.ufrgs.br/bitstream/10183/218188/1/001122209.pdf

This audit does not reproduce the estimator or independently validate the refinery's process measurements.


## 13. Preliminary source audit — Dologlu et al. (2023) — 2026-12-19

The Elsevier/ScienceDirect chapter record and its indexed content were reviewed for *Data-driven fouling modeling in crude oil heat exchanger* (Computer Aided Chemical Engineering, 52, 685–690; DOI 10.1016/B978-0-443-15274-0.50109-8). The complete chapter PDF was not accessible in this pass; therefore the record is classified as publisher abstract and indexed-section review, not full-text review.

### Confirmed from accessible publisher material

- The target is daily overall heat-transfer-rate prediction for a real-refinery crude-oil preheat exchanger, with a stated forecast horizon of up to 15 days.
- Inputs are described as processed and to-be-processed crude-oil planning data, online sensor data and laboratory-sample data.
- The modeled PHT is described as eight identical parallel multi-pass shell-and-tube heat exchangers, with fouling deposition on both shell and tube sides.
- The study compares XGBoost, multiple linear regression (MLR), random forest, extra trees, gradient boosting, decision tree, LightGBM and multilayer perceptron. The abstract reports MLR as the best-performing predictive model.
- The predictions are described as being actively used to support cleaning scheduling and operating-condition improvements.
- Indexed Results text says eight correlated features were selected, including 15-day-lagged shell-side temperature difference, 15-day-lagged overall heat-transfer rate, 15-day-lagged viscosity, rolling means of viscosity over 1, 3, 7 and 15 days, and a cumulative-sum feature. The indexed excerpt truncates the final feature definition; it must not be completed by inference.

### Unresolved and prohibited extrapolations

- Exact sample count, time span, missing-data handling, preprocessing, train/validation/test split, temporal leakage controls, forecast errors, baseline performance and confidence intervals are not established from the accessible excerpt.
- No public raw dataset repository or row-level data download was identified. The chapter's use of online and laboratory data does not establish that the project can obtain those data.
- The exact definition of the predicted overall heat-transfer-rate target and how it is translated into a fouling-rate decision must be checked in the complete chapter before reproducing the method.
- Do not claim that the paper predicts fouling resistance directly unless the complete methods confirm that target; the accessible text explicitly describes a heat-transfer-rate prediction model.
- Do not make numerical performance comparisons with the present work until the full protocol and metrics are verified.

### Novelty implication

The study is direct prior art for data-driven, multi-source refinery PHT prediction with a 15-day horizon and cleaning-schedule support. The present paper must not claim first use of crude-planning plus online sensor plus laboratory data for refinery fouling prediction, nor first use of data-driven forecasts to inform cleaning. The full chapter is required before stronger technical comparisons can be made.

### Files updated in this preliminary pass

- `references/references.csv`: status explicitly records publisher abstract/indexed-section review and the limits of accessible detail.
- `references/CITATION-MAP.md`: scope and unresolved evidence fields added.
- `manuscript/DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`: novelty boundary added without inventing numerical metrics.
- This audit report: preliminary findings and unresolved questions recorded.

Primary publisher record: https://www.sciencedirect.com/science/article/pii/B9780443152740501098

This is not a full-text replication or a data acquisition record.


## 14. Dologlu et al. (2023) — expanded retrieval attempt and evidence boundary — 2026-12-19

A second targeted retrieval pass searched the publisher chapter record, indexed section excerpts, DOI/title variants, author-profile records and PDF-indexed results. The ScienceDirect record exposes the abstract and selected indexed section snippets, but no independently verifiable complete chapter PDF was obtained. The inspection status therefore remains **publisher abstract and indexed sections reviewed; full chapter not accessible**.

### What can now be stated safely

- The paper's explicitly described predictive target is **overall heat-transfer rate**, not a directly observed fouling-resistance time series.
- Daily predictions are described for a horizon extending 15 days ahead. The predicted heat-transfer rate is calculated using a theoretical heat-transfer model; the accessible text does not fully expose the equations or the precise decision threshold that maps forecasts to cleaning.
- Eight parallel, nominally identical multi-pass shell-and-tube exchangers are described, with fouling on both shell and tube sides. The accessible excerpts do not establish whether the model is trained separately per exchanger, jointly across the eight units, or through an aggregate representation.
- The eight selected inputs include the seven identified lag/rolling viscosity and thermal features already recorded above; the eighth is a cumulative-sum feature whose complete definition is not exposed in the indexed excerpt.
- MLR is reported as the best-performing algorithm in the abstract. No numerical error metric, confidence interval or baseline comparison value can be safely transcribed from the accessible material.

### Still unresolved

Exact raw-data span and row count; sample cadence; preprocessing and missing-value handling; train/validation/test construction; time-order preservation and leakage controls; exact cumulative-sum feature; numerical metrics; target-to-cleaning rule; exchanger-specific versus pooled training; and the formal data-availability statement.

### Retrieval decision

Do not label this source full-text-reviewed. Do not reproduce its model or compare its numerical accuracy with this project until the full chapter is obtained. The current record is sufficient to bound novelty, but not to audit reproducibility.

## 15. Ujević Andrijić and Rimac (2025) — full-text refinery case audit — 2026-12-19

The complete open-access *Sensors* article (25(16), 4936; DOI 10.3390/s25164936) was reviewed at the publisher site.

### Plant data and preprocessing

- One industrial AES-class shell-and-tube exchanger in the INA/MOL Rijeka refinery is studied; this is one exchanger/case, not a refinery-wide multi-exchanger network dataset.
- The historian series covers one production cycle of slightly more than seven months, sampled every five minutes, with 61,170 observations.
- Six process variables are listed: hot- and cold-side inlet/outlet temperatures and both stream mass-flow rates.
- Four crude batches (A–D) and laboratory crude-property measurements are described, including density, BSW, asphaltenes, nitrogen, salt and water.
- Short missing segments are locally mean-imputed; process trends are visually/statistically reviewed. The authors distinguish sustained process events from spurious outliers.
- The early clean period is used to establish baseline models. The first 5,000 observations form the development/initiation phase: 4,000 training and 1,000 validation observations. A further 1,000 immediately following observations are used as a chronological test/deviation-detection period; the test is not used as a conventional accuracy test. The complete remaining cycle is then used for deployment/trend analysis.
- The full data are **not openly downloadable**: the publisher data-availability statement says they are available on request from the corresponding authors.

### Models and target construction

LSTM and XGBoost predict outlet temperatures from clean-operation data; an epsilon-NTU method is also compared. Fouling resistance is then calculated from the difference between clean-baseline and real heat-transfer coefficients. Therefore, this is a virtual-sensing/baseline-deviation method, not a supervised model trained directly against independently measured fouling-resistance labels.

### Findings and limits

The publisher reports an approximately 20% effectiveness decline over the observed cycle and an end-of-period calculated fouling resistance of approximately 0.004 m² K/W (equivalent dimensional notation should be checked against the equation/table before reuse). XGBoost has limited extrapolation under process conditions outside the training range; the LSTM tracks dynamic changes more robustly in the authors' deployment analysis. These are source-reported case findings, not independent validation by this project.

### Novelty boundary

Generic LSTM/XGBoost virtual sensing, clean-baseline outlet-temperature prediction, calculated fouling resistance and refinery PHT monitoring are established prior art. The data are not public raw data, and the study does not by itself establish cross-refinery generalization.

## 16. Patil et al. (2022, 2023) — thermal/hydraulic monitoring lineage — 2026-12-19

The 2022 standalone-exchanger study and 2023 HEN extension were checked against publisher-indexed records.

- Patil, Srinivasan and Srinivasan (2022), *Monitoring fouling in heat exchangers under temperature control based on excess thermal and hydraulic loads*, Chemical Engineering Research and Design 181, 41–54, DOI 10.1016/j.cherd.2022.02.032, addresses the failure of conventional heat-transfer-rate-only monitoring under feedback temperature control. It combines excess pressure-drop and thermal-load indicators and demonstrates monitoring charts on two case studies (a cooler and a heater).
- Patil, Srinivasan and Srinivasan (2023), *Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads*, Chemical Engineering Research and Design 200, 225–243, DOI 10.1016/j.cherd.2023.10.031, extends the excess thermal/hydraulic-load approach to networks and explicitly accounts for interactions between exchangers and changing inputs.

The 2023 publisher record supports the network-level scope and method, but a full-text/data-access audit has not yet been completed. The two papers are a method lineage and must not be counted as two independent industrial datasets. Neither abstract establishes an openly downloadable raw historian series.

## 17. Ren et al. (2025) — hybrid temporal deposition/removal prior art — 2026-12-19

The Elsevier record and indexed section snippets were reviewed for *A deposition–removal-informed hybrid temporal model for online fouling estimation of industrial heat exchangers under parameter variability and nonstationarity*, Energy 337, 138367, DOI 10.1016/j.energy.2025.138367.

- The proposed PI-HTM combines a physics-based deposition–removal mechanism with TCN-BiGRU temporal learning.
- The method includes online adaptation through a state-transition algorithm, sliding-window updates and retraining triggered by cleaning events; a monotonicity constraint is also imposed.
- The abstract reports three real-world fouling datasets (two crude-oil cases and one crystalline-fouling case) and R² values of 0.959, 0.989 and 0.957 using 15% of training data.
- The accessible publisher preview identifies fluid temperature, flow rate and operating time as key process inputs. The first two datasets are attributed to cited prior sources, but the accessible preview does not establish whether they are the same Rijeka/other refinery case lineages already counted in this repository.
- Full-text access, exact dataset identities and sizes, chronological split protocol, leakage controls, uncertainty, and raw-data availability remain unverified.

### Novelty boundary

A claim to be the first physics-informed hybrid temporal model combining deposition/removal dynamics, cleaning discontinuities and online adaptation is not defensible. The current project must distinguish its own contribution by a demonstrable process-integration/energy-balance/optimization question and independently validated data, not by generic fouling-model architecture.

## 18. Updated literature synthesis and action boundary

The audited literature now covers (i) dynamic refinery fouling models and cleaning/flow optimization, (ii) CEKF-based refinery PHT state estimation, (iii) crude-planning/sensor/laboratory-driven 15-day heat-transfer-rate prediction, (iv) clean-baseline virtual sensing with calculated fouling resistance on a 61,170-row Rijeka historian series, (v) excess thermal/hydraulic load monitoring at exchanger and network levels, and (vi) deposition/removal-informed hybrid temporal estimation with cleaning-aware adaptation.

Consequently, broad novelty claims about refinery fouling monitoring, neural-network detection, long-horizon prediction, dynamic fouling models, hybrid temporal estimation, or cleaning scheduling must be removed. The defensible research gap must be narrowed to the exact, reproducible process-integration contribution demonstrated by the present repository, with no claim of independent industrial validation until a permitted raw historian dataset is acquired and audited.


## 19. Patil et al. (2023) — case-study provenance clarification — 2026-12-19

A further publisher-indexed full-record pass exposed an important boundary not explicit in the earlier short abstract audit. The 2023 network-monitoring paper's case studies use **HEN-2 from Smaïli et al. (2002)**, a ten-exchanger network with multiple flow-rate and setpoint scenarios; the indexed case-study excerpt also states that 5% measurement noise is considered. The available record therefore supports a benchmark/network-method demonstration, not a claim that the 2023 paper validates its monitoring charts on a newly acquired refinery historian dataset. Its method accounts for upstream/downstream exchanger interactions and defines normal, alert and alarm regions, but the case-study provenance must remain explicit.

This correction supersedes any loose wording that might imply the 2023 case studies are measured refinery operating data. The 2022 standalone xTH article and 2023 HEN extension remain one methodological lineage; neither is counted as a separate raw industrial dataset for this project.

Publisher record: https://www.sciencedirect.com/science/article/pii/S0263876223006676


## 20. Ren et al. (2025) — dataset-lineage audit from publisher-indexed full record — 2026-12-19

A further examination of the publisher page exposed the simulation-setup section, which narrows but does not resolve the dataset provenance.

### Dataset facts confirmed from the accessible publisher page

- The study evaluates three industrial heat-exchanger fouling datasets.
- The first two are crude-oil fouling datasets attributed to references [39] and [40] in Ren et al.
- The third is a crystalline-fouling dataset collected at an alumina plant in southwest China during sodium-aluminate-solution evaporation.
- The supplied fouling-resistance values are used as targets/labels (the accessible sentence is truncated after this point, so the exact measurement or estimation origin of those labels remains unverified).
- The method inputs explicitly identified in the publisher preview are fluid temperature, flow rate and operating time.
- The abstract reports R² values of 0.959, 0.989 and 0.957 with 15% of the training data.

### Lineage and validation questions that remain open

The publisher preview does not expose the bibliographic identities of Ren et al.'s references [39] and [40], Table 1's dataset-level sample counts/time spans, the train/test chronology, whether tests are independent by site or merely by time/window, leakage controls, exact baseline scores, uncertainty intervals, or a data-availability statement. Therefore, the two crude-oil datasets cannot yet be matched reliably to the Mei (2023), Ujević Andrijić and Rimac (2025), Apio, Rijeka, or other refinery cases already in this repository. Do not count the three datasets as three independent plants or three independent refinery validations. The alumina case is a different fouling mechanism/industrial sector and should not be presented as refinery validation.

### Corrected interpretation

Ren et al. is confirmed prior art for a deposition–removal-informed temporal estimator with cleaning-triggered online adaptation and monotonicity constraints. Its reported three-dataset evaluation is evidence of multi-case evaluation, but not yet evidence of three independent refinery sites, open data, or cross-refinery external validation. Full-text acquisition is required before stronger claims about generalization or reproducibility.

Publisher source: https://www.sciencedirect.com/science/article/abs/pii/S0360544225040095

## 21. Mei et al. (2023) — additional crude-oil HEN soft-sensor prior art — 2026-12-19

The bibliographic record and accessible abstract were checked for *Data-Driven Soft Sensor for Crude Oil Fouling Monitoring in Heat Exchanger Networks* (Xutao Mei, Hikaru Kiyomoto, Shoma Kato and Yasuki Kansha; IEEE Sensors Journal 23(21), 26336–26346; DOI 10.1109/JSEN.2023.3317936).

- The paper describes a data-driven soft sensor using online data from real-world industrial heat-exchanger-network operations to monitor crude-oil fouling and predict future fouling development for cleaning-schedule optimization.
- The abstract reports agreement between predicted and measured fouling levels with R² around 0.90.
- The accessible source does not establish a public row-level download, exact sample count/cadence, plant identity, or whether the underlying historian overlaps with the refinery series used by other papers in this audit.
- This is a separate prior-art publication and must not automatically be counted as an independent refinery dataset without source-level plant and time-window matching.

This source further rules out broad novelty claims for data-driven crude-oil HEN fouling soft sensing and cleaning-schedule support. Its exact dataset lineage remains unresolved.

## 22. Refined source-lineage ledger and implications

The current evidence ledger distinguishes publication count from independent-data count:

1. **Apio 2020 dissertation / Apio et al. 2023:** likely shared case lineage; one five-exchanger refinery case, not two independent datasets.
2. **Patil et al. 2022 / Patil et al. 2023:** one methodological lineage; the 2023 case-study network is HEN-2 from Smaïli et al. (2002), not evidence of a newly acquired refinery historian series.
3. **Ujević Andrijić and Rimac 2025:** one Rijeka exchanger historian series with 61,170 five-minute observations; data on request, not public download.
4. **Mei et al. 2023:** real-world industrial HEN online-data soft sensor; plant/data overlap with other sources not established.
5. **Ren et al. 2025:** three datasets are reported, two crude-oil sources cited as [39] and [40] and one alumina crystalline-fouling case; source identities and overlap are not established from the accessible publisher preview.
6. **Dologlu et al. 2023:** refinery PHT case using planning, online and laboratory inputs; full chapter and data lineage remain inaccessible in this audit.

The project must not sum the number of papers or datasets into a count of independent plants. An independent-data count requires at minimum plant/site identity, exchanger identity, observation period, source citation, and evidence that the underlying time series are not reused. The present evidence is insufficient to compute that count.


## 23. Ren et al. (2025) reference-chain verification — correction and unresolved identity — 2026-12-19

A targeted attempt was made to identify the two crude-oil dataset sources cited as [39] and [40] in the Energy 2025 paper. The publisher preview exposes the statement that the first two datasets are obtained from [39] and [40], but does not expose the corresponding entries in its final reference-list segment or Table 1 dataset metadata. The IDEAS/RePEc record provides only a partial list of references successfully matched to RePEc records; its list is not the complete numbered bibliography of the publisher article and must not be used to infer the identity of the publisher's references [39] and [40]. The two crude-oil dataset sources therefore remain **unidentified**, not matched to Mei, Apio, Dologlu, Rijeka or another specific case.

This is an explicit correction to the scope of the prior lineage exercise: the available source material is not sufficient to map Ren's internal citation numbers [39] and [40]. Do not cite an unrelated item numbered 39 or 40 in a secondary index as if it were the same numbered entry in the Energy paper.

Publisher preview: https://www.sciencedirect.com/science/article/abs/pii/S0360544225040095
IDEAS/RePEc partial reference matching: https://ideas.repec.org/a/eee/energy/v337y2025ics0360544225040095.html

## 24. Related follow-up from the Ren–Han research group — possible dataset lineage, not proven overlap — 2026-12-19

A related paper was identified: Chao Ren, Jie Han, Liang Zhu, Haochuan Zhang, Chunhua Yang and Weihua Gui, *Prior knowledge-driven multi-period fouling prediction with online adaptation triggered by cleaning events in industrial heat exchangers*, Journal of the Taiwan Institute of Chemical Engineers, Volume 180 (March 2026), article 106481, DOI 10.1016/j.jtice.2025.106481.

The accessible publisher abstract reports one industrial heat-exchanger dataset and a cleaning-cycle-aware parallel convolutional-BiLSTM method, with reported R² up to approximately 0.986. The paper shares Chao Ren and Jie Han with the Energy 2025 PI-HTM article and belongs to the same research group. This creates a **plausible dataset-lineage question**: the single industrial dataset in the 2026 study could overlap with one of the two crude-oil datasets used in the 2025 study, but the available abstracts do not identify the plant, exchanger, crude, time window or historian source. Overlap is therefore **possible but unverified**; it must not be stated as fact and the two publications must not be counted as independent industrial replications until the case details are compared.

The 2026 study is separate prior art for multi-period fouling prediction, cleaning-triggered online adaptation, cycle-aligned windows and post-cleaning recovery. It further narrows any claim to novelty in cleaning-aware temporal learning. Full text and dataset provenance remain unaudited.

Publisher record: https://www.sciencedirect.com/science/article/pii/S1876107025005322

## 25. Updated lineage status

- Ren Energy 2025: three datasets reported; the two crude-oil sources are cited internally as [39] and [40], but their bibliographic identities and plant lineage remain unresolved from accessible records.
- Ren et al. JTICE 2026: one industrial exchanger dataset reported; same lead research group as the 2025 paper; overlap with either 2025 crude-oil dataset is plausible but not proven.
- Mei 2023: real-world industrial HEN soft-sensor data; plant/time lineage unresolved.
- Ujević Andrijić and Rimac 2025: Rijeka refinery exchanger series identified; no public row-level download.
- Apio 2020/2023: likely shared five-exchanger case lineage; not two independent plants.
- Dologlu 2023: real-refinery PHT predictive study; full chapter and data lineage unavailable.
- Patil 2022/2023: one method lineage; 2023 network examples use the HEN-2 benchmark rather than a newly acquired refinery historian case.

No defensible count of independent crude-oil refinery datasets can yet be calculated from the public evidence reviewed. The manuscript must report the above as publication/case lineages with explicit uncertainty, not as a count of independent sites.


## 26. Kansha et al. (2022) and Mei et al. (2023) — Japanese refinery HEN data lineage — 2026-12-19

The full six-page article *Fouling Management in Crude Oil Heat Exchangers using Plant Data* (Kansha, Horikoshi, Kiyomoto, Kato and Mei, Chemical Engineering Transactions 94, 937–942, 2022; DOI 10.3303/CET2294156) was reviewed from the publisher-hosted PDF. It explicitly states that historical online operating data were supplied by four Japanese refinery companies: Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil. Four refinery cases are designated A–D. The study examines shell-and-tube exchangers, focusing on the final/high-temperature exchangers before the furnace in crude-oil distillation HENs.

The source reports 14, 12, 3 and 2 data sets for refineries A, B, C and D respectively (31 exchanger/data cases in total, not 31 independent refineries). It describes inputs including inlet/outlet temperatures and flow rate, and uses processed crude volume since the previous cleaning. The fouling target is derived from the overall heat-transfer coefficient: initially as a difference from a cleaned reference, then approximated as R_f ≈ 1/U to avoid uncertainty in the induction-period baseline. A linear relationship between R_f and cumulative processed flow is fitted. The paper's own acknowledgment attributes the historical dataset to member companies of the fouling prevention committee in the Society of Chemical Engineering, Japan.

The 2023 IEEE Sensors Journal paper by Mei, Kiyomoto, Kato and Kansha has substantially overlapping authorship, the same crude-oil HEN subject, and a real-world online refinery-data soft-sensor objective. This establishes a **strong probable common research/data-source lineage** with the 2022 Kansha et al. paper. However, the accessible 2023 abstract and bibliographic record do not explicitly identify the four companies, exchanger IDs, observation windows or reused rows. Therefore, do not claim exact row-level reuse; classify the 2022 and 2023 papers as one probable shared Japanese refinery-data lineage pending full-text matching.

Important correction to prior audit language: the 2022 paper provides identifiable site-source provenance (four Japanese refinery companies) and counts 31 exchanger/data sets across those four refinery cases. This is much stronger than the previously abstract-only status of Mei 2023. It does **not** make the raw historian series public: the article describes historical data supplied by member companies, but no public downloadable row-level data archive is identified.

Methodological distinction: the 2022 paper derives fouling resistance from U and uses cumulative processed volume as the predictor; it is not an independent direct sensor measurement of R_f. Its validation case study is specifically refinery A, while data from A–D are used for broader correlation analysis. Report this distinction accurately.

Source: publisher PDF https://www.cetjournal.it/cet/22/94/156.pdf ; DOI https://doi.org/10.3303/CET2294156.


## 27. Dologlu 2023 technical-boundary refinement; Mei 2023 secondary method cross-check — 2026-12-19

### Dologlu et al. (2023): what the indexed publisher text now establishes

A further targeted retrieval of the Elsevier chapter page confirms the process configuration and selected feature descriptions more precisely. The modeled crude-oil PHT contains eight identical parallel, multi-pass shell-and-tube exchangers; fouling deposition is described on both shell and tube sides. The target used for model selection is explicitly the **overall heat-transfer rate**, not a directly measured fouling resistance. The study generates daily predictions up to 15 days ahead using processed and planned crude-oil information, online sensor data and laboratory samples. The eight selected inputs include 15-day-lagged shell-side temperature difference, 15-day-lagged overall heat-transfer rate, 15-day-lagged viscosity, rolling means of viscosity over 1, 3, 7 and 15 days, and a cumulative-sum feature whose exact variable remains truncated in the accessible indexed excerpt. Eight algorithms are compared (XGBoost, MLR, Random Forest, Extra Trees, Gradient Boosting, Decision Tree, LightGBM and MLP), with MLR reported as best.

Still unavailable: refinery/site name, individual exchanger tags, exact row count and date span, cadence, whether the eight exchanger series are modeled separately or pooled, preprocessing details, exact cumulative-sum variable, numerical forecast errors, chronological split/leakage controls, and a public raw-data statement. Do not infer the refinery identity from author employment/profile material; the plant is **unidentified in the accessible article record**. Do not call the target R_f: the exposed text calls it overall heat-transfer rate and says it is calculated using a theoretical model.

### Mei et al. (2023): limited secondary-source method detail

The ResearchGate record confirms that the full article is not publicly available there and that the abstract reports online real-world HEN data and R² around 0.90. A later 2024 CFD paper's reference discussion cites Kansha et al. (2022) and Mei et al. (2023) consecutively and summarizes Mei's refinery shell-and-tube exchanger method as separating an induction period (t ≤ 100 days) from a crude-oil fouling period (t ≥ 100 days), with separate linear regressions for overall heat-transfer coefficient U. This is **secondary-source evidence only**, not a direct inspection of Mei's methods section; preserve that qualification. The later paper also explicitly references both Kansha 2022 and Mei 2023 as distinct publications, which supports the bibliographic sequence but does not prove that the underlying historian rows are reused.

The 2022/2023 Japanese dataset relationship remains a **probable shared source lineage** because of overlapping authorship, refinery HEN subject and consecutive method development; exact case IDs, time windows and row reuse remain unknown. Do not merge the 2022 and 2023 papers into one confirmed dataset record, but do not count them as two independent site datasets either.

Sources reviewed in this pass:
- Dologlu publisher chapter page: https://www.sciencedirect.com/science/article/pii/B9780443152740501098
- Mei ResearchGate record (full text unavailable): https://www.researchgate.net/publication/374245608_Data-driven_Soft_Sensor_for_Crude_Oil_Fouling_Monitoring_in_Heat_Exchanger_Networks
- Fukumoto et al. (2024) accessible secondary discussion: https://www.researchgate.net/publication/384920306_CFD_simulation_of_crude_oil_fouling_from_laboratory-_to_industrial-scale_heat_exchangers_using_a_weak_coupling_approach



## 28. Rijeka case-lineage consolidation: 2022, 2024 and 2025 publications — 2026-12-19

### 2025 Sensors paper: exact data description confirmed from full text

The complete MDPI article was inspected, including the model-development section, Tables 1–3 and Data Availability Statement. The case is explicitly acknowledged as supported by experts from INA/MOL–Refinery Rijeka. It concerns one AES-class, horizontal shell-and-tube exchanger (207 m²; atmospheric residue on the hot side and reduced crude on the cold side; one shell pass and two tube passes). The plant history database covered one year of production, with an overhaul gap; the selected post-overhaul clean-to-next-shutdown operating cycle contains 61,170 observations at five-minute intervals, slightly more than seven months. Six process channels are tabulated (two mass flows and four inlet/outlet temperatures). Four crude batches A–D are identified, with laboratory density, asphaltenes, BSW, water, nitrogen and salt properties. Short missing segments were locally mean-imputed.

The paper's method trains clean-baseline outlet-temperature models and calculates fouling resistance from the difference between actual and clean-baseline heat-transfer coefficients; R_f is therefore a derived quantity, not an independent measured label. The first 5,000 points are treated as the initiation/development region, the following 1,000 points as a blind test, and the development region is split 80/20 for LSTM training/validation. The article states the data are available **on request from the corresponding authors**, not as a public raw download. The plant is identified through the acknowledgment; no exchanger tag or exact historian date range is disclosed in the accessible text.

### 2024 Petroleum Science and Technology paper: same Rijeka site lineage, data identity unresolved

Rimac and Ujević Andrijić, *Monitoring of heat exchangers in preheat trains using neural networks*, DOI 10.1080/10916466.2024.2399738 (published online 8 September 2024; journal issue 2025), uses continuously measured process data and crude-oil laboratory properties, develops neural-network models for clean outlet temperatures and a moving-window neural network, and calculates fouling resistance/efficiency decline from predicted-vs-actual performance. It reports approximately 97% correlation and an approximately 20% effectiveness decline for a fouled exchanger. Its acknowledgment also explicitly thanks INA/MOL–Refinery Rijeka.

The 2024 and 2025 studies therefore belong to the **same refinery/site and research-group lineage** with high confidence. Their authors overlap completely, both acknowledge the same Rijeka refinery, and both study preheat-train exchanger virtual sensing. However, the accessible 2024 record does not expose exchanger tag, historian period, sample count, sampling interval or row-level data identity. The 2025 paper's single AES exchanger may be the same equipment or a later/expanded data window, but exact exchanger/time-series reuse is **not established**. Do not count the two papers as two independent refinery sites or two proven independent datasets.

### 2022 Ujević Andrijić et al. paper

The earlier *Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models* (Heat Transfer Engineering 43, 1852–1866; DOI 10.1080/01457632.2021.2016149) is another paper from the same first author/research group and acknowledges experts from INA/MOL–Refinery Rijeka. It should be grouped in the same **Rijeka site lineage**. Its exact exchanger, time interval and raw-series relationship to the 2024/2025 papers remain unknown from the accessible record. Do not count it as a new independent site or assume it uses the identical 61,170-row 2025 series.

### Updated case-lineage conclusions

- **Rijeka lineage:** at least three publications (2022, 2024, 2025), same identified refinery site and substantially overlapping author group; exact number of unique exchangers and non-overlapping historian windows unknown. The 2025 paper alone specifies one exchanger and 61,170 five-minute rows.
- **Apio lineage:** 2020 dissertation and 2023 journal article are likely one Brazilian refinery PHT case with five exchangers and 255 days of ten-minute PI ProcessBook data; plant name and relation to Rijeka are distinct/unmatched. Underlying row-level historian file is not publicly provided.
- **Dologlu lineage:** one real-refinery PHT study with eight parallel exchangers, but the refinery identity and raw-data lineage remain undisclosed in accessible sources. It cannot yet be matched to Rijeka, Apio or the Japanese Kansha/Mei lineage.
- **Japanese Kansha/Mei lineage:** four named Japanese refinery companies and 31 exchanger/data cases across A–D in the 2022 paper; Mei 2023 likely shares this research/data-source lineage, exact row reuse unverified.
- **Rijeka and Apio should not be merged:** no evidence of common plant/site or data source; Apio is a Brazilian refinery case and Rijeka is a Croatian refinery case.
- **Publication count is not site count:** 2022/2024/2025 Rijeka publications are one known site lineage, not three sites. The 2020/2023 Apio publications are one likely case lineage, not two. The exact independent-site count across Dologlu and Ren cases remains unresolved.

Sources:
- 2025 full text: https://www.mdpi.com/1424-8220/25/16/4936
- 2024 publisher record: https://www.tandfonline.com/doi/full/10.1080/10916466.2024.2399738
- 2022 publisher record: https://www.tandfonline.com/doi/abs/10.1080/01457632.2021.2016149


## 29. Japanese committee data lineage and Ren cross-paper independence audit — 2026-12-19 (revised after full-text verification)

### Fukumoto et al. (2025): full-text case provenance resolved

The author-uploaded full text was inspected directly. It distinguishes two industrial refinery cases, and the distinction is important:

1. **Tehran oil refinery:** Section 3.2 explicitly states that the simulation is based on previously published data [25], identified in the bibliography as M. Bayat, J. Aminian, M. Bazmi, S. Shahhosseini and K. Sharif, “CFD modeling of fouling in crude oil pre-heaters,” Energy Conversion and Management 64 (2012), 344–350, DOI 10.1016/j.enconman.2012.05.003. Fukumoto et al. reuse the published Tehran pre-heater case and its operating/property information; this is not a new independent historian acquisition by the 2025 authors. The paper describes a 2 m tube-domain simulation and a 0–2500 h fouling-resistance comparison, but this is not a release of the original raw historian series.

2. **An anonymized Japanese refinery:** Section 3.3 states that the source is one member company of the Society of Chemical Engineers, Japan Fouling Prevention Committee. Table 9 gives two pre-heater exchanger cases, labelled Heat Exchanger 1 and 2, and says operating conditions were made based on data from one year. Figure 14 labels the exchanger histories A and B and explicitly says only a small portion of the dataset is plotted. Exact dates, cadence, sample count, refinery/company name, exchanger tags and row-level raw data are not disclosed. The asphaltene and metallic-salt mass fractions for this Japanese crude were **not measured**; the Tehran case values (0.02 and 0.01 mass fraction) were assumed. Reaction kinetic parameters were adjusted by trial and error to fit measured fouling resistance.

The article's own reference list explicitly identifies Kansha et al. (2022) as reference [20] and Mei et al. (2023) as [21]. Its introduction discusses both studies as prior plant-data approaches. This establishes literature/research-network continuity, while the acknowledgement establishes a Japanese committee-member data provider for the anonymized case. It does **not** prove that the anonymized company is one of the four companies named in Kansha 2022, or that its exchanger IDs or raw rows overlap with Kansha/Mei. Keep the relationship as a **shared committee ecosystem / possible source-pool overlap**, not confirmed same-site or same-data reuse.

### Bayat et al. (2012): Tehran refinery source record

Bayat et al. (2012), DOI 10.1016/j.enconman.2012.05.003, is explicitly the source of the previously published Tehran refinery case reused in Fukumoto et al. (2025). Its abstract describes a CFD concept for an industrial crude-oil pre-heater and reports agreement with plant data. The Fukumoto paper's use of the same reference [25] and Tehran case description makes this data lineage direct, not speculative. Bayat 2012 and Fukumoto 2025 Tehran case must be grouped as one Tehran case lineage; the latter is a subsequent CFD re-analysis/model validation, not an independent site or new raw dataset.

### Ren et al. (2025) references [39] and [40]: unresolved

The Energy publisher preview identifies two crude-oil datasets as coming from references [39] and [40], and a third crystalline-fouling dataset from a southwest-China alumina plant. The public preview reports 40 references but exposes only a subset of matched references, ending at [32] in the rendered reference list. The full-text endpoint remains restricted. The two crude-oil source references therefore remain unidentified. No evidence currently connects Ren [39]/[40] to Bayat, Kansha/Mei, the Japanese committee case, Rijeka, Apio or Dologlu. Do not infer identity from thematic similarity.

### Ren et al. (2026): possible research-group continuity, no case match

The 2026 paper reports one industrial heat-exchanger dataset and shares lead authors Chao Ren and Jie Han with the 2025 PI-HTM paper. The accessible publisher sections do not disclose the plant, exchanger, sample count, cadence, time span or source reference. Dataset overlap with one of Ren 2025's crude-oil cases is possible but unverified. Shared authorship establishes research-group continuity only; it is not proof of data reuse.

### Revised lineage classification

- **Tehran/Bayat lineage:** Bayat 2012 is the published source; Fukumoto 2025 reuses this case. Count one known refinery case lineage, not two.
- **Japanese committee lineage:** Kansha 2022 and Mei 2023 have probable shared data-source lineage; Fukumoto 2025 has a separate anonymized two-exchanger case from a committee-member company. Provider-pool connection is established, but same company/equipment/rows remain unverified.
- **Ren 2025:** two crude-oil sources [39]/[40] remain unidentified; third dataset is crystalline fouling from an alumina plant and must not be mixed into crude-oil refinery dataset counts.
- **Ren 2026:** one industrial exchanger dataset, possible overlap with Ren 2025 but no provenance match.
- **Independent-site count:** cannot be stated as a precise number from these papers. Maintain a case-lineage table with uncertainty rather than adding publications or exchanger counts as if they were independent sites.

Sources:
- Ren 2025 publisher preview: https://www.sciencedirect.com/science/article/abs/pii/S0360544225040095
- Ren 2026 publisher page: https://www.sciencedirect.com/science/article/pii/S1876107025005322
- Fukumoto et al. (2025) full text: https://www.researchgate.net/publication/384920306_CFD_simulation_of_crude_oil_fouling_from_laboratory-_to_industrial-scale_heat_exchangers_using_a_weak_coupling_approach
- Bayat et al. (2012): https://doi.org/10.1016/j.enconman.2012.05.003
- Kansha et al. (2022): https://doi.org/10.3303/CET2294156
- Mei et al. (2023): https://doi.org/10.1109/JSEN.2023.3317936


## 30. Bayat et al. (2012) plant-data reconstruction and reproducibility boundary — 2026-12-19

### Primary-source evidence extracted

The publisher's indexed full-text sections and the accessible author-uploaded article text establish the following about the Tehran CDU pre-heater case:

- **Equipment/site:** one industrial shell-and-tube exchanger in the crude distillation unit pre-heat train at Tehran Oil Refinery; 618 tubes, one shell pass and 24 baffles. The CFD model did not simulate the full exchanger: it used a single 0.5 m long, 25 mm diameter tube as a reduced computational domain.
- **Process arrangement:** crude oil flows on the tube side; a hotter iso-feed fraction flows on the shell side.
- **Plant-data variables:** inlet and outlet temperatures on both shell and tube sides; crude tube-side volumetric flow; crude composition; cumulative operating time during the first three months after the last overhaul.
- **Time coverage:** first three months after overhaul. The article does not disclose historian sample count, sampling cadence, exact start/end timestamps, missing-data policy or raw time-series file. A plotted/derived fouling-resistance curve is shown, but digitizing a figure would create an approximate secondary reconstruction, not original raw data.
- **Reported average CFD operating point (Table 2):** crude inlet temperature 490 K; shell-side inlet temperature 538 K; crude velocity 0.79 m/s; shell-side heat-transfer coefficient 455 W m^-2 K^-1; assumed/modelled asphaltene mass fraction 0.02 and salt mass fraction 0.01.
- **Thermophysical-property basis:** the petroleum density, viscosity, thermal conductivity and heat-capacity correlations in Table 1 are stated to be based on laboratory data available at Tehran refinery. Properties for asphaltene, coke and salt species are treated as typical/assumed values; viscosity values are varied as part of the fouling-layer adhesion concept.
- **Fouling-resistance target:** the plant comparison is derived using the equation-based procedure in Figure 3 and combines the effect of fouling on both shell and tube sides. It is not a direct instrument measurement of an independently logged R_f sensor channel. The article does not provide the underlying timestamped values or a tabulated numeric R_f series.
- **CFD calibration/validation:** reaction/diffusion parameters and pseudo-component assumptions are part of the proposed model. The paper reports reasonable agreement between the calculated plant-derived curve and CFD predictions, but the plotted curve alone is insufficient to independently reproduce the numerical validation metrics or exact pointwise errors.

### Reproducibility classification

| Item | Status | What can be reproduced |
|---|---|---|
| Equipment geometry summary | Reported | Nominal shell/tube configuration and reduced single-tube CFD domain |
| Average operating conditions | Reported | Table 2 point values |
| Petroleum property correlations | Partially reported | Table 1 formulas, subject to formula transcription and unit checks |
| Time-resolved historian inputs | Not released | No original rows, timestamps, cadence or missingness metadata |
| Time-resolved R_f target | Not released | Only a plotted/derived curve is available for approximate digitization |
| CFD mesh and solver setup | Partially reported | 2D domain, 62,500 quadrilateral cells and selected model assumptions; full executable case files not supplied |
| Independent pointwise validation | Not reproducible from public files | Requires raw plant inputs and numeric R_f target series |

### Consequences for our evidence and modelling plan

1. Bayat 2012 is a **published industrial case description with derived curve evidence**, not a downloadable raw historian dataset.
2. Fukumoto 2025's Tehran case must be grouped with Bayat 2012; it is not a second independent plant-data acquisition.
3. Do not claim that the Bayat case can independently validate our full time-series model. It can support a bounded literature comparison, geometry/operating-point sanity check, or a separately labelled approximate figure digitization if the graph resolution and axes permit.
4. Any digitized R_f points must be stored as figure_digitized_estimate, with image source, axis calibration, digitization uncertainty and no claim that they are raw observations.
5. The three-month coverage does not establish a fixed sample cadence or a known number of samples. Do not infer either from the CFD simulation time markers.
6. For an auditable process-integration study, the missing raw data and heat-duty/utility context remain material gaps; Bayat alone cannot supply a complete refinery HEN stream table or utility balance.

Primary source:
- Bayat et al. (2012), DOI: https://doi.org/10.1016/j.enconman.2012.05.003
- Publisher full-text indexed sections: https://www.sciencedirect.com/science/article/pii/S0196890412002099
- Author-uploaded article text: https://www.academia.edu/13810006/CFD_modeling_of_fouling_in_crude_oil_pre_heaters


## 31. Japanese refinery data lineage: Kansha 2022, Mei 2023 and Fukumoto 2025 — 2026-12-19

### Kansha et al. (2022): primary full-text verification

The full publisher PDF identifies four Japanese oil-company data providers by name: **Cosmo Oil Co., Ltd.; ENEOS Corporation; Idemitsu Kosan Co., Ltd.; and Taiyo Oil Company, Limited**. It describes four refinery plants anonymized as A–D and reports the following counts in Table 1:

| Anonymous refinery | Number of data sets reported | Maximum crude-oil temperature |
|---|---:|---:|
| A | 14 | 565 K |
| B | 12 | 562 K |
| C | 3 | 533 K |
| D | 2 | 515 K |
| **Total** | **31** | — |

Interpretation constraint: the article calls these 31 items “data sets”. They are 31 exchanger/data cases used in its analysis, not 31 independent refinery sites. The four companies correspond to four refinery cases/sites as reported by the authors. The paper does not publish plant names, exchanger tags, raw time-stamped rows, exact date spans, or sampling cadence.

The authors focus correlation analysis on exchangers immediately before the furnace (the last exchangers in the crude-distillation HEN). Inputs include online exchanger variables such as inlet/outlet temperatures and flow rate, with cumulative processed crude volume since cleaning. Overall heat-transfer coefficient is calculated as U = Q/[A·LMTD]. The conventional fouling-resistance expression is R_f = 1/U − 1/U_0, but the authors explicitly modify it to R_f ≈ 1/U because the cleaned baseline U_0 and induction-period duration are difficult to determine consistently. Therefore, the target is **derived from U**, not an independent direct fouling-resistance sensor channel.

Validation is not equivalent to a full raw-data release: the detailed cleaning-time validation is presented for refinery A; among its 14 data sets, seven crossed the stated threshold and were used in the error summary. The raw operational records are not publicly downloadable from the paper.

### Mei et al. (2023): relationship to Kansha

Mei et al. (2023) shares four authors with Kansha et al. (2022): Mei, Kiyomoto, Kato and Kansha. It also concerns data-driven soft sensing of crude-oil fouling in industrial HENs and reports use of real-world industrial data. The overlap in authors, topic and institutional research programme supports a **probable shared research/data-source lineage**. It does not establish that the exact same four refineries, exchanger tags, time windows or rows were reused. The accessible record does not permit an independent plant count or row-level provenance match. Treat Mei 2023 as a related publication within the Kansha research lineage, not as an additional independent refinery dataset, unless a full-text provenance match later demonstrates otherwise.

### Fukumoto et al. (2025): anonymized Japanese case

The full author-uploaded paper identifies Section 3.3 as a case supplied by one member company of the Society of Chemical Engineers, Japan Fouling Prevention Committee. It reports:

- Two anonymized exchangers, labelled A and B, from one refinery.
- Table 9 operating conditions assembled based on **one year of data**. This does not disclose exact calendar dates or prove that the full year of raw samples is reproduced in the article.
- Inlet crude velocities: 0.31108 and 0.26069 m/s for exchangers 1 and 2.
- Crude bulk temperatures: 482.92 and 492.27 K.
- Shell-side bulk temperatures: 536.59 and 615.99 K.
- Total heat-transfer coefficients: 172 and 197 (units/table context as reported in the article).
- Asphaltene and metallic-salt mass fractions were **not measured** for this crude; the Tehran-case values 0.02 and 0.01 were assumed.
- Reaction kinetic parameters were adjusted by trial and error to fit measured fouling resistance.
- Figure 14 shows only a small portion of the dataset. The authors describe flow-related fluctuations and sharp drops associated with large-scale fouling-layer detachment.

The provider is confirmed to be a committee member, but the company name, refinery identity, exchanger tags, exact sampling cadence, timestamp count and raw data are not disclosed. The acknowledgement and committee link do not establish that this supplier is one of the four Kansha 2022 companies; that is plausible but unverified. Fukumoto also cites Kansha 2022 and Mei 2023 as prior work, which establishes literature connection, not raw-row identity.

### Cross-publication lineage decision

| Publication/case | Site/provider evidence | Cases reported | Independence decision |
|---|---|---:|---|
| Kansha 2022 | Four named Japanese companies; four anonymous refinery plants A–D | 31 data sets across four plants | Four refinery-site cases; not 31 sites |
| Mei 2023 | Same four core authors; industrial HEN soft-sensor work | Not independently established from accessible full text | Probable same research/data-source lineage; do not add a new site count |
| Fukumoto 2025 Japanese Section 3.3 | One anonymous committee-member company | Two exchangers, one refinery; one-year basis | One additional *candidate* site lineage; cannot confirm whether it overlaps one of Kansha's four sites |
| Fukumoto 2025 Tehran Section 3.2 | Directly reuses Bayat 2012 Tehran case | One case | Same Tehran lineage as Bayat 2012, not a new site |

**Count policy:** Do not report five independent Japanese refinery sites by adding four Kansha sites plus one Fukumoto case. The defensible statement is four named-provider refinery cases in Kansha 2022, plus one anonymized Fukumoto refinery case whose overlap with those four is unresolved. The minimum confirmed Japanese site count across these publications is four; the maximum candidate count is five, conditional on Fukumoto's site being distinct. This is a bounded range, not a resolved independent-site count.

### Sources and evidence locations

- Kansha et al. (2022), publisher full-text PDF: https://www.cetjournal.it/cet/22/94/156.pdf
  - Section 2 and Table 1: four named companies, four refinery plants, 14/12/3/2 data sets.
  - Equations (1), (3) and (5): U calculation and derived R_f definitions.
  - Acknowledgement: named committee member companies.
- Fukumoto et al. (2025), author-uploaded full text: https://www.researchgate.net/publication/384920306_CFD_simulation_of_crude_oil_fouling_from_laboratory-_to_industrial-scale_heat_exchangers_using_a_weak_coupling_approach
  - Section 3.3 and Tables 9–11: one committee-member refinery, two exchangers, one-year operating basis and assumed foulant fractions.
  - Figure 14 discussion: only a small portion of the data is shown.
  - References [20] and [21]: Kansha 2022 and Mei 2023 are cited as prior work.
- Mei et al. (2023), DOI: https://doi.org/10.1109/JSEN.2023.3317936



## Ren et al. (2025) reference [39]/[40] retrieval audit — 2026-12-19

### Verified from the publisher preview

Ren, Chao; Han, Jie; Sun, Lin; Yang, Chunhua. “A deposition–removal-informed hybrid temporal model for online fouling estimation of industrial heat exchangers under parameter variability and nonstationarity.” *Energy* 337 (2025), 138367. DOI: https://doi.org/10.1016/j.energy.2025.138367

The publisher preview explicitly states that the study evaluates three real-world heat-exchanger fouling datasets. The first two are crude-oil fouling datasets attributed to references [39] and [40]; the third is crystalline fouling data collected at an alumina plant in southwest China during sodium-aluminate-solution evaporation. The accessible preview exposes the reference list only through [32] and indicates 40 references in total. Thus the exact bibliographic identities of [39] and [40] cannot be verified from the accessible publisher preview.

### Retrieval attempts and result

- Publisher ScienceDirect article preview: https://www.sciencedirect.com/science/article/abs/pii/S0360544225040095
  - Section 4 / “Simulation setup” snippet explicitly maps the two crude-oil datasets to [39] and [40].
  - Public preview shows “References (40)” but only entries [1]–[32] are exposed in the retrieved page text; no [39]/[40] bibliographic entries are visible.
- OUCI bibliographic record: https://ouci.dntb.gov.ua/works/96GKOpRN/
  - Confirms the article metadata and total reference count (40); the record was not accessible for extraction of the complete reference list in this retrieval.
- RePEc/EconPapers record: https://econpapers.repec.org/article/eeeenergy/v_3a337_3ay_3a2025_3ai_3ac_3as0360544225040095.htm
  - Confirms bibliographic metadata and links to the publisher record; does not expose the full [39]/[40] entries in the retrieved content.
- Search results for related Ren publications and citing papers did not establish the identities of [39] and [40]. Bibliographic entries [39]/[40] found in unrelated citing articles were not treated as references from Ren et al.; citation numbering is local to each paper and must not be conflated.

### Current determination

**References [39] and [40] remain unresolved.** Do not infer that either is Bayat, Kansha/Mei, Rijeka, Apio, Dologlu or any other previously reviewed case. The fact that Ren et al. call both source datasets “crude oil fouling” is not enough to identify a refinery, exchanger, dataset, or overlap.

The 2026 Ren et al. multi-period cleaning-adaptation paper shares lead authors Chao Ren and Jie Han, but shared authorship does not prove that it is one of the source datasets in [39]/[40]. No site/exchanger/time-window identity match is established.

### Next evidence required

1. Obtain the publisher PDF/full text or a complete author manuscript for Ren et al. (2025), including references [33]–[40] and Table 1.
2. If full text remains unavailable, request the complete reference list and dataset provenance from the corresponding author; no correspondence has been sent.
3. Once [39]/[40] are recovered, record title, authors, DOI, site identity, exchanger count, time span, cadence, sample count, target derivation and raw-data availability before assigning lineage.
4. Keep both Ren crude-oil datasets as **unresolved source lineages**, not independent refinery sites, until the provenance is checked.

**Source review status:** publisher preview and public bibliographic indexes reviewed; full-text bibliography and underlying datasets not obtained.



## 32. Ren et al. (2025) public-only retrieval continuation — 2026-12-19

### Constraint and correspondence status

The project owner has confirmed that sending a request to the authors is not possible. Author correspondence is therefore removed from the retrieval plan. No email, contact form, or data request has been sent, and none is pending.

### Additional public-source routes checked

1. **ScienceDirect indexed full-text preview:** the current indexed record exposes the abstract, Introduction, selected method text, the Section 4 dataset-source statement, conclusion and only a partial rendered bibliography. It confirms that the two crude-oil datasets are attributed to [39] and [40], but does not expose those two entries. The accessible full-text endpoint remains insufficient to reconstruct the missing references.
2. **EconPapers/RePEc article record:** confirms article metadata, DOI, abstract, and provides links labelled “View references in EconPapers” and “View complete reference list from CitEc.” Both linked reference-list endpoints returned “No information on document” in this retrieval. This is a failed public-index route, not evidence that the references do not exist.
3. **OUCI record:** confirms title, authors, DOI and a total of 40 references. Its accessible indexed result displays only the beginning of the list; the page could not be opened for extraction of the complete bibliography.
4. **Citation-network cross-check:** public records identify related publications by the same research group, including Ren et al. (2024), DOI 10.1016/j.energy.2024.133558, and Ren et al. (2026), DOI 10.1016/j.jtice.2025.106481. These establish research-program continuity only. They do not identify [39]/[40] and do not establish that either paper supplies one of the two crude-oil datasets.

### Revised retrieval decision

- The author-contact route is **not available and will not be pursued**.
- The [39]/[40] identities remain **unresolved** after publisher-preview, OUCI, EconPapers/CitEc and citation-network checks.
- No candidate paper is promoted to a source match without a direct bibliographic or dataset-provenance link.
- The two crude-oil datasets remain two *reported datasets with unresolved source identities*, not two confirmed independent refinery sites.
- The alumina-plant crystalline-fouling dataset remains outside the crude-oil refinery dataset inventory.

### Evidence and links

- ScienceDirect indexed article record: https://www.sciencedirect.com/science/article/pii/S0360544225040095
- EconPapers article record: https://econpapers.repec.org/article/eeeenergy/v_3a337_3ay_3a2025_3ai_3ac_3as0360544225040095.htm
- OUCI bibliographic record: https://ouci.dntb.gov.ua/works/96GKOpRN/
- Ren et al. (2024), related research-group paper: https://doi.org/10.1016/j.energy.2024.133558
- Ren et al. (2026), related research-group paper: https://doi.org/10.1016/j.jtice.2025.106481

**Status:** public-source retrieval exhausted for the currently accessible routes; [39]/[40] remain unresolved. Reopen this item only if a new public full-text copy, supplementary file, institutional repository deposit, or independently indexed complete bibliography becomes available.


## 33. Dologlu et al. (2023) — expanded publisher-indexed methods and target audit — 2026-12-19

### Additional primary-publisher text now retrievable

The ScienceDirect indexed article record now exposes more than the abstract: the introduction, a subsection headed “Crude Oil Preheat Train”, a “Results and Discussion” excerpt and a conclusion excerpt. The publisher page itself remains an indexed/partial view; the complete six-page chapter PDF and all tables/figures were not obtained. The source status therefore remains **publisher abstract and indexed sections reviewed; complete chapter not accessible**, not full-text-reviewed.

Bibliographic identity: Pelin Dologlu, Alihan Tabak, A. Eren Vedin and Gizem Kayar, “Data-driven fouling modeling in crude oil heat exchanger,” *Computer Aided Chemical Engineering*, 52 (2023), 685–690. DOI: 10.1016/B978-0-443-15274-0.50109-8.

### Process and equipment evidence

The publisher-indexed “Crude Oil Preheat Train” section states that the case contains **eight identical, parallel, multi-pass shell-and-tube exchangers** in a real refinery PHT, with fouling considered on both shell and tube sides. The excerpt identifies crude oil as flowing on the shell side; the sentence describing the opposing overhead-fluid stream is truncated in the available index and is not reconstructed here. The refinery name, exchanger tags and whether each exchanger receives its own model or all eight are represented in one pooled dataset are not disclosed in the accessible text.

### Prediction target and model inputs

The chapter repeatedly identifies the modelled target as **overall heat-transfer rate**, calculated using a theoretical model, and forecasts daily values up to 15 days ahead. Although the abstract and title frame the task as fouling monitoring/rate modelling, the exposed methods/results do not establish that the supervised target is a directly measured fouling resistance R_f or a direct fouling-rate sensor channel. The manuscript must therefore describe this as prediction of overall heat-transfer rate used as a fouling-related performance indicator, not as direct prediction of measured R_f unless the complete chapter establishes that distinction differently.

The indexed Results excerpt lists eight selected predictors:
1. 15-day-lagged shell-side temperature difference;
2. 15-day-lagged overall heat-transfer rate;
3. 15-day-lagged viscosity;
4. 1-day rolling mean of viscosity;
5. 3-day rolling mean of viscosity;
6. 7-day rolling mean of viscosity;
7. 15-day rolling mean of viscosity;
8. one cumulative-sum feature, whose exact variable and construction are not visible in the indexed excerpt.

The chapter compares XGBoost, Multiple Linear Regression, Random Forest, Extra Trees, Gradient Boosting, Decision Tree, LightGBM and Multilayer Perceptron. The abstract reports Multiple Linear Regression as the best-performing method. The accessible excerpts do not expose numerical error metrics, the precise train/test chronology, cross-validation design, leakage controls, missing-data treatment or uncertainty intervals.

### Data provenance and reproducibility classification

The abstract confirms that the modelling inputs combine processed and to-be-processed crude-oil planning, online sensor information and laboratory samples from a real refinery. However, the accessible publisher material does not identify the refinery, provide raw rows, specify the observation count, establish the date range or sampling cadence, or link to a public dataset repository. It also does not establish whether the eight exchanger streams are pooled, modelled separately, or used in another aggregation scheme.

Accordingly:
- classify this as one **reported real-refinery PHT case** containing eight parallel exchangers;
- do not count eight exchangers as eight independent refinery sites;
- do not count the publication as a publicly available raw historian dataset;
- do not infer temporal validation quality or independent test-site generalization from the abstract's operational-use statement;
- retain the chapter's complete full-text review as an outstanding limitation.

### Literature and manuscript implications

Dologlu et al. is prior art for data-driven forecasting of a fouling-related thermal-performance variable using crude planning, online measurements and laboratory samples, with a 15-day forecast horizon and operational cleaning-schedule use. It further rules out broad novelty claims for generic machine-learning fouling monitoring, multivariate refinery-data prediction or cleaning-support analytics.

It does not, on the evidence presently accessible, establish a reusable public data source, a direct measured R_f target, a disclosed independent-site validation, or a reproducible benchmark suitable for training/testing the present repository's models. Keep it in the literature/prior-art register, not in the repository's raw-data inventory.

### Source

- Elsevier/ScienceDirect indexed article record: https://www.sciencedirect.com/science/article/pii/B9780443152740501098
- DOI: https://doi.org/10.1016/B978-0-443-15274-0.50109-8
- CoLab bibliographic cross-check: https://colab.ws/articles/10.1016%2Fb978-0-443-15274-0.50109-8

**Status:** indexed-method audit expanded; complete chapter and raw data remain unobtained.


## 34. Patil et al. (2022–2023) — excess thermal/hydraulic load lineage and evidence audit — 2026-12-19

### Scope clarification: there are two distinct Patil papers in 2022

The same author group (Parag Patil, Babji Srinivasan and Rajagopalan Srinivasan) published two separate 2022 papers and then a 2023 HEN extension. They must not be conflated:

1. **Monitoring paper (2022):** “Monitoring fouling in heat exchangers under temperature control based on excess thermal and hydraulic loads,” *Chemical Engineering Research and Design* 181 (2022), 41–54. DOI: 10.1016/j.cherd.2022.02.032.
2. **Characterization paper (2022):** “A simple model-based methodology to characterize foulants in heat exchangers using excess thermal and hydraulic loads,” *Chemical Engineering Research and Design* 185 (2022), 326–343. DOI: 10.1016/j.cherd.2022.07.011.
3. **Network paper (2023):** “Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads,” *Chemical Engineering Research and Design* 200 (2023), 225–243. DOI: 10.1016/j.cherd.2023.10.031.

The 2022 monitoring paper is the methodological precursor to the 2023 network paper. The other 2022 paper is a related but distinct foulant-characterization contribution.

### 2022 monitoring paper — supported claims and limitations

The publisher record identifies the core problem: under feedback temperature control, conventional monitoring based only on overall heat-transfer rate can fail because the controlled heat-transfer rate may remain approximately constant while the controller changes operating conditions. The proposed monitoring basis combines **excess pressure drop** and **excess thermal load** relative to nominal/clean operating conditions, with monitoring charts intended to identify acceptable, alert and cleaning-relevant operating states.

The abstract describes two illustrative standalone exchanger cases: a cooler with utility on the tube side and a heater with utility on the shell side. It says the method is intended to remain useful despite setpoint and flow-rate changes. The accessible publisher record does not establish that these are newly acquired refinery historian datasets. The complete full text, detailed equations, case input tables, scenario-by-scenario numerical results, uncertainty treatment and raw-data statement were not available in this retrieval. Do not describe this paper as independently validated on a refinery historian dataset.

### 2022 characterization paper — separate contribution

The second 2022 article proposes estimating foulant properties without laboratory tests. Its abstract/indexed publisher content describes a sequence:
- infer foulant thickness from changes in pressure drop and mass flow relative to the clean exchanger state;
- use the estimated thickness together with temperature measurements to estimate foulant thermal conductivity.

Two illustrative configurations are reported: fouling only on the tube side, and fouling on both shell and tube sides. The publisher highlights report estimation errors below 3% across the tested scenarios. This is a reported result for the paper's cases, not a demonstrated field-validation error on independently measured refinery data. The accessible record does not establish public raw data, a refinery site identity, or an independent industrial validation campaign. The full article's assumptions and detailed equations still require full-text inspection.

### 2023 HEN paper — case-study provenance

The 2023 article extends the excess thermal/hydraulic load monitoring approach from standalone exchangers to networks, explicitly accounting for upstream/downstream interactions. It describes monitoring charts with normal, alert and alarm regions and applicability to networks with or without temperature controllers.

The publisher-indexed case-study section explicitly identifies its network as **HEN-2 from Smaïli et al. (2002)**. The described HEN-2 contains ten exchangers, HX1–HX10. A cold crude-oil stream passes through the tube sides of the exchangers, while hot streams enter their shell sides. The case study explores multiple flow-rate and setpoint scenarios and adds **5% measurement noise** to account for uncertainty.

This provenance is decisive for the dataset inventory: the 2023 case study is a **published benchmark/network simulation case**, not evidence that the authors acquired a new refinery historian time series for this study. Ten exchangers in one benchmark network are not ten independent plants or ten independent refinery datasets. The benchmark is relevant for testing network-interaction logic and monitoring-chart behaviour, but it is not independent industrial validation.

The article's abstract/record says the approach can identify fouling degree under the studied scenarios. The accessible excerpts do not expose the complete scenario matrix, all equations, numerical detection metrics, sensitivity/false-alarm rates, parameter provenance, or a public raw-data repository. Therefore the exact reproducibility of its numerical results remains incomplete.

### Lineage and novelty implications

- Count the 2022 standalone monitoring and 2023 network paper as **one methodological lineage**, not independent datasets.
- Keep the 2022 foulant-characterization article as a distinct method contribution by the same author group, but do not count it as a new industrial dataset.
- The 2023 paper establishes prior art for network-aware thermal/hydraulic monitoring, including process-interaction effects and alert/alarm charts.
- The 2022 characterization paper establishes prior art for estimating foulant thickness and conductivity from thermal/hydraulic operating measurements without laboratory tests, at least in its illustrated cases.
- Broad novelty claims for combined thermal/hydraulic fouling monitoring, monitoring under feedback temperature control, network interaction-aware indicators, or model-based foulant thickness/conductivity estimation are not defensible.
- The current project should not position itself as a new fouling-monitoring algorithm. Its defensible contribution remains reproducible process-integration reconstruction, source-audited stream data, explicit energy-balance closure, constrained HEN/utility assessment, and transparent computational verification.
- None of these three Patil papers supplies a confirmed publicly downloadable row-level refinery historian dataset for independent validation in the present project.

### Source records

- Patil et al. (2022), monitoring: https://www.sciencedirect.com/science/article/abs/pii/S0263876222000958
- Patil et al. (2022), characterization: https://www.sciencedirect.com/science/article/pii/S0263876222003471
- Patil et al. (2023), HEN monitoring: https://www.sciencedirect.com/science/article/abs/pii/S0263876223006676
- Smaïli et al. (2002), related HEN cleaning/scheduling paper record: https://www.sciencedirect.com/science/article/pii/S0263876202722247

**Status:** publisher records and indexed abstracts/case-study/conclusion excerpts reviewed; complete Patil full texts not retrieved in this pass. The 2023 benchmark provenance is directly stated in the publisher-indexed case-study excerpt. Raw refinery historian data and independent industrial validation remain unestablished.


## 35. Lozano-Santamaria & Macchietto (2020/2022) — measured-input versus simulated-output provenance correction — 2026-12-19

### Full-text evidence rechecked

The complete MDPI text for the 2020 article and the publisher full-text/indexed sections for the 2022 article were re-examined specifically to separate measured plant variables from model-generated trajectories.

### Shared industrial case lineage

The 2020 paper's Section 6 identifies an industrial case at the hot end of a real refinery preheat train. It comprises five exchanger units, four of which are double-shell, represented as nine shell-side exchanger units with tags E01A/B, E02A/B, E03A/B, E04, and E05A/B. It reports actual plant measurements of inlet-stream flow rates and temperatures as daily averages over 1,240 days. The paper states that the dynamic preheat-train model had previously been validated against plant data. For the present schedule-stability study, however, the plant is simulated using that predictive model, while fouling deposition constants are modified at each sampling time to introduce controlled plant/model mismatch. Thus, the 1,240-day measured input history is real plant evidence, but the simulated responses under the deliberately perturbed fouling parameters must not be mislabeled as raw measured outlet-temperature, pressure-drop, or fouling-resistance histories.

The 2022 paper's industrial network case is based on the same hot-end refinery preheat train and operating conditions, and reports the same 1,240-day daily-average plant measurements. Its equipment description is consistent with five exchanger units/four double-shell units (nine shells). The matching equipment lineage and observation horizon support treating the 2020 and 2022 industrial examples as one shared refinery case lineage, not two independent refinery datasets.

### Critical separation within the 2022 paper

The 2022 paper also reports a separate model-comparison exercise involving 37 exchangers across eight HENs. These are not 37 refinery historian datasets. The paper explicitly describes generation of synthetic operational data by simulating the high-fidelity distributed Model A, followed by fitting and evaluating the simpler Model B. The 90/180/270/365-day estimation-horizon analysis and associated prediction horizons are therefore model-to-model comparisons against synthetic Model A trajectories, not independent validation on 37 plants.

The separate industrial optimization example uses a five-unit/nine-shell refinery hot-end network and 1,240 days of measured daily-average inlet-stream data. The article's one-year optimization results compare Model B predictions against subsequent Model A simulations under the same operational decisions. The reported 0.31 K average crude inlet-to-furnace temperature difference and 1.4% operating-cost difference are model-to-model assessment results, not independently reproduced results from this repository and not direct evidence of 1.4% agreement with measured plant economics.

### Data usability and reconstruction limits

What is established:
- Real refinery provenance for the industrial hot-end case.
- Five exchanger units represented by nine shell-side units and identifiable exchanger tags.
- Daily-average inlet-stream flow-rate and temperature measurements spanning 1,240 days.
- Published equipment geometry, fouling parameters, cleaning specifications, selected cost/furnace parameters and HEN structure in article tables.
- A shared 2020/2022 industrial case lineage.

What is not established from the accessible publications:
- A downloadable row-level 1,240-day raw historian file or public data repository.
- Complete synchronized row-level measurements for all exchanger inlet/outlet temperatures, pressures, duties and fouling states.
- Exact sampling timestamps/calendar dates and missing-data treatment.
- Permission to reconstruct the original plant dataset from plotted figures.
- Independent reproduction of the authors' fitted parameters, simulated plant trajectories or optimization.

The published tables and figures can support a **bounded literature-based case reconstruction** (equipment topology, nominal geometry, selected operating conditions and reported trends). They do not support claiming a complete raw-data reconstruction or independent temporal fouling validation.

### Consequences for the manuscript and dataset inventory

- Count the 2020 and 2022 industrial examples as one refinery case lineage.
- Count the 1,240-day measured daily-average inlet-stream history as a real but incompletely accessible plant-data source; do not call it a publicly downloadable raw historian dataset.
- Keep the 37-exchanger/eight-HEN 2022 model-comparison set in a separate category labelled synthetic/model-generated benchmark data.
- Do not use the 37 exchangers as 37 independent sites or replications.
- Do not treat all 2020 simulated outputs or 2022 Model A trajectories as measured plant observations.
- Do not report the papers' model-to-model errors as results independently reproduced by this project.
- The lineage is valuable for process-network reconstruction and methodological benchmarking, but cannot independently satisfy the project's raw historian validation requirement without the underlying synchronized plant records.

### Sources

- Lozano Santamaria & Macchietto (2020), full text, especially Sections 2 and 6 and Appendix A: https://www.mdpi.com/2227-9717/8/12/1623
- Lozano-Santamaria & Macchietto (2022), full publisher text, especially network-model description, parameter estimation, and industrial case study: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537
- 2022 publisher PDF: https://www.tandfonline.com/doi/pdf/10.1080/01457632.2021.1963537

**Audit status:** 2020 full text reviewed; 2022 publisher full text and indexed/PDF sections reviewed. The measured-input versus simulated-output boundary is now explicit. No raw historian file was recovered in this pass.


## 36. Apio refinery HEN case — detailed topology, measurement coverage and energy-balance readiness audit — 2026-12-19

### Source hierarchy and case-lineage decision

The 2020 UFRGS doctoral dissertation by Andressa Apio was reviewed directly in full, with Chapter 4 (pp. 53–74) providing the detailed refinery HEN case. The 2023 journal article by Apio et al. (Chemical Engineering Communications 210(12), 2229–2248; DOI 10.1080/00986445.2023.2202316) has a publisher-verified abstract describing constrained Kalman filtering with smoothing on an actual crude-distillation preheat train. The Taylor & Francis full-text endpoint was inaccessible in this retrieval, so the 2023 article is not upgraded to full-text-reviewed.

The dissertation's Chapter 4 is a detailed technical source for the closely related case. The same lead author, same Brazilian refinery CDU preheat-train application, and same constrained-Kalman/smoothing approach make a shared lineage highly likely. Exact final-article dataset identity and whether any measurements were updated between thesis and journal publication cannot be confirmed without the 2023 full text. Inventory rule: count one likely industrial case lineage, not two independent refinery datasets; preserve this identity as likely rather than proven.

### Plant and topology — important scope correction

The case is a Brazilian oil-refinery crude-distillation unit. The CDU has two preheat batteries, one before and one after the desalter. The study examines the **second** preheat battery only. That battery has two mirrored branches with the same exchanger count and characteristics; the dissertation models only one branch. The analyzed branch contains five shell-and-tube exchangers in series, in counter-current arrangement:
- crude oil flows through the tube sides and is heated;
- two hot product streams leaving the distillation column (distillate A and distillate B) are cooled on the shell sides;
- the first four exchangers are four tube passes / one shell pass;
- the fifth is two tube passes / eight shell passes.

Therefore, the case is not the complete CDU preheat train and not the entire second battery. It is one five-exchanger branch from a mirrored two-branch battery. Do not silently multiply this into ten measured exchangers: the source states that the other branch is a mirror with the same characteristics, but the study only analyzes one branch and does not provide a second independent measurement cohort.

### Process-data provenance and temporal resolution

- Operating data were collected from **OSIsoft PI ProcessBook**.
- Exchanger geometry and nominal design parameters came from equipment datasheets.
- The process data include hot- and cold-side inlet/outlet temperatures and flow rates, subject to the missing measurements listed below.
- The stated data period is **255 days (approximately 8.5 months)**.
- The stated sampling interval is **10 minutes**.
- The dissertation does not publish the row-level PI historian export or a downloadable raw-data archive. A public dissertation is not equivalent to public process data.
- The nominal interval and period imply a theoretical grid of 36,720 ten-minute intervals if coverage were complete; this is only an arithmetic expectation, not a reported or verified row count. No exact timestamp range, missing-row count, quality flags, or data-cleaning procedure is disclosed in the chapter.

### Measurement gaps and network coupling

The chapter explicitly states that shell-side HE-2 input/output temperatures are unavailable (with the HE-4 shell-side output also described as unavailable in the text). Consequently, the intended network connection between HE-2 and HE-4 is not fully measured. Although three possible inter-exchanger temperature connections are listed (HE-1/HE-3, HE-2/HE-4, HE-3/HE-5), only the HE-2/HE-4 connection is used in the estimator because the HE-2 shell-side inlet temperature is unavailable. The filter estimates missing temperatures rather than validating them against independent measurements.

The dissertation reports 15 model equations/states, eight output measurements and 19 input measurements. Per-exchanger inputs and outputs differ: HE-2 has fewer available temperatures than the other exchangers. These counts describe the estimator formulation, not the number of raw sensor tags or verified complete records in the source PI database.

### Model formulation and implications for fouling interpretation

The exchanger model uses transient energy balances for tube- and shell-side fluid holdup, with heat transfer represented by an LMTD formulation and correction factor. Overall thermal conductance is assembled from internal/external convection, tube-wall conduction and combined fouling resistance:
- the fouling term is the sum of inner- and outer-surface resistance contributions;
- the fouling resistance is included as an augmented state/parameter;
- its evolution equation is **dRf/dt = 0**.

This is a constant-parameter state-augmentation assumption during estimation, not an Ebert–Panchal or other deposition/removal kinetic fouling law. The CEKF is followed by backward Rauch–Tung–Striebel smoothing (the chapter gives a smoothing horizon N=4). The filter estimates missing outlet temperatures and adapts Rf to absorb mismatch between the simplified model and measured operation.

The physical properties of crude and distillate streams are taken from equipment datasheets and held constant. The authors explicitly note that viscosity, conductivity and heat capacity can vary with temperature and crude API gravity, but API gravity was not known. Because Rf is allowed to absorb model error while the fluid properties are fixed, the estimated Rf is not an independent direct measurement of deposit mass or a uniquely identified fouling mechanism. It can contain effects of unmodelled property changes and other model mismatch.

### Reported findings — not independent validation metrics

The thesis reports:
- estimated fouling-resistance profiles for all five exchangers, with irregular variations;
- near-zero robust-regression slopes for HE-3 and HE-4;
- a slightly positive slope for HE-1;
- a positive slope for HE-5;
- for HE-5, the reported heat-exchange temperature difference falls from approximately 80 °C to 60 °C over the 255-day period;
- the authors caution that random variations in estimated Rf may be driven by changing fluid properties and other process variables.

These are results of the authors' estimator applied to the described industrial measurements and simplified model. They are not reproduced by this repository, and the estimated Rf is not compared with an independent deposit-thickness or laboratory fouling measurement in the reviewed chapter.

### Suitability for this project's reconstruction and validation goals

**Suitable for:**
- a source-audited topology and equipment-geometry example for one refinery PHT branch;
- a literature-based transient energy-balance implementation using published nominal exchanger parameters;
- testing missing-temperature estimation and network-coupling logic;
- a methodological benchmark for state estimation under incomplete instrumentation;
- a carefully bounded illustration of 255-day, ten-minute industrial operating-data use.

**Not sufficient for:**
- independent raw-data model training or validation, because the PI rows are not publicly supplied;
- full five-exchanger energy-balance closure from measured values, because HE-2 shell-side temperatures are missing and other variables are estimated;
- a full-CDU or full-two-branch network reconstruction;
- independent validation of a mechanistic fouling deposition/removal model;
- treating estimated Rf as directly observed fouling resistance;
- claims that the 2020 thesis and 2023 paper provide two independent refinery cases.

For our manuscript, Apio is strong prior art for industrial soft sensing/state estimation in refinery preheat trains. It is not a public raw dataset. The case may support a bounded, table-based or model-structure reconstruction, but not independent temporal validation unless the underlying synchronized PI export and measurement-quality metadata are obtained.

### References and source locations

- Apio, A. (2020). *Estimação de parâmetros em tempo real através de filtro de Kalman com janela robusta suavizante e estimadores de estados não lineares*. Doctoral dissertation, Universidade Federal do Rio Grande do Sul, Chapter 4, pp. 53–74. Public full text: https://lume.ufrgs.br/bitstream/10183/218188/1/001122209.pdf
- Apio, A., Martinelli, G. B., Trierweiler, L. F., Farenzena, M., & Trierweiler, J. O. (2023). “Fouling monitoring of a heat exchanger network of an actual crude oil distillation unit by constrained extended Kalman filter with smoothing.” *Chemical Engineering Communications*, 210(12), 2229–2248. DOI: https://doi.org/10.1080/00986445.2023.2202316
- Publisher record/abstract: https://www.tandfonline.com/doi/abs/10.1080/00986445.2023.2202316

**Audit status:** 2020 dissertation full text reviewed; 2023 journal abstract and bibliographic record verified, but journal full text inaccessible. Shared dataset lineage is highly likely, not definitively proven. Raw PI historian series remain unavailable in the reviewed public materials.



## 37. Rijeka refinery dataset and publication-lineage audit — 2026-12-19

### Scope and source identity

Three publications were checked as one candidate site lineage because all acknowledge INA/MOL Refinery Rijeka and the two later papers share Nikola Rimac and Željka Ujević Andrijić:

1. Ujević Andrijić, Bolf, Rimac and Brzović (2022), “Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models,” *Heat Transfer Engineering*, 43(21), 1852–1866. DOI: 10.1080/01457632.2021.2016149. Publisher abstract and bibliographic record reviewed; full article text was not accessible in this audit.
2. Rimac and Ujević Andrijić (online 8 September 2024; issue 2025), “Monitoring of heat exchangers in preheat trains using neural networks,” *Petroleum Science and Technology*, 43(19), 2609–2627. DOI: 10.1080/10916466.2024.2399738. Publisher abstract and bibliographic record reviewed; full article text was not accessible.
3. Ujević Andrijić and Rimac (2025), “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting,” *Sensors*, 25(16), 4936. DOI: 10.3390/s25164936. Full open-access article reviewed.

The shared refinery acknowledgment establishes a common site lineage, not identical exchanger identity or historian rows. The 2022 paper's accessible abstract does not expose a sample count, cadence or exact exchanger tag. The 2024/2025 *Petroleum Science and Technology* paper uses continuous process measurements and laboratory crude properties but does not expose its exchanger tag, row count, cadence or observation window in the accessible record. It is therefore not defensible to assert that all three publications reuse the same 61,170-row series. Nor should they be counted as three independent refinery sites.

### What the 2025 Sensors article actually documents

The 2025 article identifies one industrial AES shell-and-tube exchanger, class R, with:
- 207 m² heat-transfer area;
- 556 tubes, each 4,877 mm long and 25.4 mm outside diameter;
- 940 mm shell diameter;
- one shell pass and two tube passes;
- 13 baffles at 250 mm spacing;
- atmospheric residue on the hot shell side and reduced crude on the cold tube side.

The process history covers one year of refinery production split by an overhaul. The selected analytical period is the post-overhaul, post-cleaning operating cycle from start-up to the next shutdown: 61,170 observations at five-minute sampling, described as slightly more than seven full months. This is one exchanger time series. It is not 61,170 independent experiments, nor evidence of a complete refinery-wide HEN historian.

The six process channels are exactly:
1. hot-side inlet temperature, T_H,i;
2. hot-side outlet temperature, T_H,o;
3. cold-side inlet temperature, T_C,i;
4. cold-side outlet temperature, T_C,o;
5. hot-side mass flow, m_dot_H;
6. cold-side mass flow, m_dot_C.

The published descriptive statistics (mean ± standard deviation) are:
- m_dot_H = 68.788 ± 24.313 kg/s;
- m_dot_C = 434.399 ± 13.394 kg/s;
- T_H,i = 550.762 ± 16.218 K;
- T_H,o = 501.811 ± 17.106 K;
- T_C,i = 459.367 ± 4.124 K;
- T_C,o = 465.084 ± 4.575 K.

The paper reports four crude-oil categories A–D during the selected period. A and B were processed in pure form; C and D were blends incorporating A. The laboratory variables explicitly listed are density, basic sediments and water (BSW), asphaltene content, nitrogen content, salt content and water content. The article discusses crude-dependent shifts in operating behavior and reports that crude B has notably high asphaltene, salt and water values. These laboratory measurements are valuable explanatory covariates, but the article's explicit list does not establish synchronized per-row heat capacity, enthalpy, viscosity, thermal conductivity, pressure or composition vectors for both exchanger streams.

### Missingness and preprocessing

The authors state that missing values occurred in short local segments and were replaced by local-window means; trends were visually and statistically inspected. They also distinguish genuine process excursions lasting more than ten five-minute samples (>50 minutes) from outliers. The article does not publish the raw timestamped rows, exact missing-row count, tag-quality flags, sensor calibration/uncertainty, imputation mask or the precise timestamp range. Consequently, the reported 61,170 count is a post-selected/preprocessed observation count as described by the paper, not a row-level dataset independently audited by this project.

### Energy-balance reconstruction: strengths and limits

Rijeka is stronger than the Apio dissertation for a single-exchanger steady/transient thermal audit in one important respect: all four terminal temperatures and both stream mass-flow rates are reported as measured process channels. Its equipment geometry and flow arrangement are also documented, allowing the LMTD correction factor to be evaluated; the paper reports mean F = 0.985.

However, this does not establish independent hot-/cold-side energy-balance closure. The standard calculations require:
Q_H = m_dot_H × Cp_H × (T_H,i − T_H,o)
and
Q_C = m_dot_C × Cp_C × (T_C,o − T_C,i).
The six historian channels do not include Cp or stream enthalpy. The enumerated laboratory list does not explicitly provide Cp(T, composition) or a complete thermodynamic-property package for both hot atmospheric residue and cold reduced crude. The article's U and effectiveness calculations therefore cannot be independently reconstructed from the six listed historian channels alone without recovering the authors' property assumptions, heat-capacity data and calculation implementation. The article's simplified effectiveness expression also sets the hot-side heat-capacity rate as C_min; this assumption must be checked against both stream heat-capacity rates rather than silently adopted in an independent balance audit.

The 2025 article calculates U_fouling from measured outlet temperatures and U_clean from model-predicted clean outlet temperatures; R_f is then calculated from the difference between reciprocal U values. Thus R_f is a model-derived diagnostic, not an independently measured deposit resistance or a direct laboratory label. The clean baseline is based on the first 5,000 post-cleaning samples (approximately 2.5 weeks), with the next 1,000 observations used as a blind deviation-detection segment. The first 5,000 are split 80/20 for model training/validation. The 1,000-point segment is used to detect emerging divergence, not as a conventional independent test set for generalization. The article's own reported modeling design should therefore not be represented as a leakage-resistant, cross-regime or cross-refinery validation.

### Data access and project eligibility

The 2025 article's Data Availability Statement says that the data are available on request from the corresponding authors. It does not provide an open row-level download. The 2022 and 2024-online/2025-issue accessible records likewise do not provide a public raw historian export. No data request has been sent and no Rijeka raw data have been acquired by this project. The project must not claim training, reproduction, independent energy-balance closure or validation using this series.

### Comparative ranking for this project's purpose

| Evidence dimension | Rijeka 2025 Sensors | Apio 2020 dissertation | Lozano-Santamaria/Macchietto 2020/2022 |
|---|---|---|---|
| Measured temperatures | Four terminal temperatures documented for one exchanger | Multi-exchanger measurements, but shell-side HE-2 temperatures unavailable and other gaps described | Daily-average inlet-stream temperatures for the industrial case |
| Measured flows | Both stream mass flows | Flow measurements described | Daily-average inlet-stream flow rates |
| Geometry/topology | Detailed geometry for one exchanger | Five exchangers in one of two mirrored branches; nominal datasheets | Five exchanger units represented by nine shells |
| Time resolution | 5 min; 61,170 selected observations | 10 min; 255 days | Daily averages; 1,240 days |
| Property support | Four crude categories and laboratory density/BSW/asphaltene/nitrogen/salt/water; no complete Cp/enthalpy vectors established | Datasheet properties held constant | Model-based thermophysical/fouling parameters; not a complete open historian/property export |
| Public raw rows | No; on request | No | No public row-level historian export identified |
| Best use | One-exchanger process-data structure and fouling-monitoring prior art | Network state-estimation and missing-temperature methodology | Long-horizon refinery PHT model and process-integration/cleaning optimization prior art |

For a single-exchanger reconstruction of measured terminal temperatures and flow rates, Rijeka is the most completely specified of these three published cases. For network topology and exchanger-to-exchanger coupling, Apio and Lozano provide broader multi-exchanger structures, but their raw measurements and thermophysical inputs are less directly reproducible. None currently supplies this project with a downloadable, independently auditable historian dataset plus complete synchronized enthalpy/property information.

### Manuscript implications

- Count the 2022, 2024-online/2025-issue and 2025 Sensors publications as one identified Rijeka site lineage, with exact exchanger/time-series overlap unresolved.
- Describe 61,170 as five-minute observations for one AES exchanger over slightly more than seven months, not as a refinery-wide or multi-exchanger dataset.
- Describe the fouling resistance as calculated from clean-baseline and actual heat-transfer coefficients, not directly measured.
- State that raw data are available on request, not openly downloadable and not acquired by this project.
- Do not claim independent energy-balance closure or industrial validation from the published summary statistics.
- The present manuscript's contribution remains source-audited steady-state process-integration reconstruction, constrained HEN/utility calculation and computational reproducibility—not a new fouling monitor or independent refinery validation.

### Primary sources

- Ujević Andrijić, Ž., Bolf, N., Rimac, N., & Brzović, A. (2022). DOI: https://doi.org/10.1080/01457632.2021.2016149
- Rimac, N., & Ujević Andrijić, Ž. (2025; published online 2024). DOI: https://doi.org/10.1080/10916466.2024.2399738
- Ujević Andrijić, Ž., & Rimac, N. (2025). DOI: https://doi.org/10.3390/s25164936. Full text: https://www.mdpi.com/1424-8220/25/16/4936

**Audit status:** 2025 Sensors full text reviewed; 2022 and 2024-online/2025-issue publisher abstracts/metadata reviewed. The 61,170-row series is described in the publication but not available as an open raw download.

## 38. Lozano-Santamaria & Macchietto (2020/2022) — 1,240-day refinery case: input historian versus model-generated outputs — 2026-12-19

### Primary-source coverage and lineage

The 2020 *Processes* article (DOI 10.3390/pr8121623) and 2022 *Heat Transfer Engineering* article (DOI 10.1080/01457632.2021.1963537) describe the same industrial hot-end refinery preheat-train case. The shared case contains five exchanger units, four double-shell units, represented as nine shells: E01A, E01B, E02A, E02B, E03A, E03B, E04, E05A and E05B. The 2020 paper states that the plant measurements of flow rates and stream temperatures were available as daily averages over 1,240 days; the 2022 publisher full-text excerpt reports the same horizon and same industrial configuration. This is one refinery case lineage, not two independent datasets or replications.

### What is actually measured and what is simulated

The 2020 article's Section 6 identifies actual daily-average flow-rate and temperature measurements for the network inlet streams, illustrated in Figure 15. The paper describes five inlet streams and parenthetically identifies crude oil and five recycle streams, a count inconsistency (five versus six) that must be resolved from the original figure/data before transcribing stream identifiers. Do not silently turn this wording into a definitive stream count. The 2022 article similarly identifies daily-average plant measurements of flow rates and stream temperatures over 1,240 days and shows the inlet conditions in Figure 15.

The 2020 closed-loop schedule-stability study then uses a predictive model as the simulated plant and deliberately changes deposition parameters at each sampling time to introduce controlled plant/model mismatch. Therefore, its closed-loop outlet-temperature, fouling-state and schedule trajectories are model-generated, not a released raw outlet historian. The 2022 model-assessment paper separates two evidence classes: (a) the real-refinery input history and (b) synthetic operating trajectories generated by high-fidelity distributed Model A for fitting and evaluating Model B across 37 exchangers in eight literature HENs. Those 37 exchangers are not 37 refinery historian datasets. For the industrial case, Model B is compared against Model A; reported model-to-model errors, furnace-inlet temperature differences and operating-cost differences must not be relabeled as independent measured-plant validation results.

The papers also state that the dynamic model had previously been validated against plant measurements, including tube- and shell-side outlet temperatures and tube-side pressure drop. The current public articles do not provide the synchronized row-level raw historian export, sensor tags, timestamps, quality flags or a machine-readable measured output series that this project can independently audit. A prior validation claim in the source literature is not equivalent to public access to the underlying data.

### Equipment and property information

The 2020 article's Appendix A, Table A2 publishes geometry and model specifications for all nine shell units. The table includes shell diameter, tube inner/outer diameters, tube length, tube count, tube passes, baffle cut, tube layout, baffle count, surface roughness, deposition/removal constants, fouling activation energy, ageing parameters and cleaning time/cost. For example, tube lengths are 6,090 mm across the nine shells; tube counts range from 630 to 888; tube passes range from two to four. This is useful for reconstructing the published model's nominal equipment structure, but it is not a full vendor datasheet or an independently verified as-built record.

The 2022 article exposes a downloadable CSV for Table 3, which is an equipment/fouling/cleaning specification table—not the 1,240-day historian dataset. Its Table 4 is described as containing stream inlet conditions and physical-property parameters. These tabulated nominal inputs can support a bounded literature-model reconstruction. They do not establish that time-synchronized, composition-dependent Cp/enthalpy, viscosity, conductivity, pressure and flow properties for every stream are available at each daily timestamp. The 2020/2022 papers' use of physical-property models and parameter tables must be distinguished from publication of measured thermophysical-property histories.

### Data completeness and energy-balance eligibility

The 1,240-day horizon is reported at daily-average resolution. The article does not provide a public CSV/Excel export of all 1,240 timestamps, per-stream values, missing-day flags, uncertainty, calibration metadata or the full set of exchanger-level outputs. Although the inlet flow and temperature histories are actual measurements, the public figures are plotted summaries and the model inputs/properties are partly represented through tables and model assumptions.

A full measured network energy-balance closure would require synchronized stream mass flows and enthalpies at every relevant exchanger inlet/outlet, including measured or independently documented outlet conditions, stream routing/split fractions, mixing temperatures, and utility/furnace duty. The publicly accessible materials do not expose that complete time-aligned measurement matrix. The five/nine-shell network topology and nominal geometry are reconstructable from the published schematic/tables, but complete independent energy closure from measured raw data is not.

### REF-X and dataset naming control

The label “REF-X” is not established by these primary publications as the formal name of the Lozano 1,240-day refinery dataset. Keep REF-X as a project-internal candidate label only unless a separate primary source identifies it. Do not conflate an encrypted GitHub attachment or an unavailable third-party file with the Lozano historian series. The 1,240-day figure refers to a daily-average operational history described in the articles; it does not prove that a public row-level file exists or that the project has acquired it.

### Suitability decision

**Eligible now:** source-grounded transcription of the nine-shell equipment table; topology reconstruction from the published HEN diagram; extraction of published stream inlet-condition/property parameters; implementation of a clearly labeled literature-case model; sensitivity analysis using explicitly documented assumptions; and tests of the manuscript's source-to-model provenance workflow.

**Not eligible now:** claiming access to the 1,240 daily historian rows; training or testing on raw industrial time series; claiming independent measured outlet-temperature or pressure-drop validation; closing measured exchanger/network energy balances; or treating Model-A-generated trajectories as independent plant measurements.

**Decision:** retain the Lozano case as a high-value, partially reconstructable literature benchmark and process-model specification source, not as an acquired raw industrial dataset. It is currently stronger than Rijeka for published multi-exchanger topology and equipment/model parameters, but weaker than Rijeka's single-exchanger case in published five-minute process-channel detail. It remains insufficient for independent time-series validation in this repository.

### Evidence sources

- Lozano Santamaria, F., & Macchietto, S. (2020). *Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling*. Processes, 8(12), 1623. https://doi.org/10.3390/pr8121623 — full text, especially Section 6 and Appendix A, Table A2.
- Lozano-Santamaria, F., & Macchietto, S. (2022). *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*. Heat Transfer Engineering, 43(15–16), 1349–1364. https://doi.org/10.1080/01457632.2021.1963537 — publisher full text, industrial case and Tables 3–4; Table 3 CSV is equipment/model data, not raw historian rows.
- Lozano-Santamaria & Macchietto (2019), *Model Validation for the Optimization of Refinery Preheat Trains under Fouling*, Heat Exchanger Fouling and Cleaning 2019, pp. 1–8: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/33_Lozano-F-Macchietto-S.-Model-for-optimization-of-refine.pdf — model-A/model-B synthetic-data validation protocol.

**Audit status:** 2020 MDPI full text and 2019 conference paper full text reviewed; 2022 publisher full-text/indexed sections reviewed. The 1,240-day daily-average measured input history is described, but raw time-aligned historian data are not publicly retrieved by this project. The 2020/2022 publications are one industrial case lineage.


## 39. Preem Lysekil and Swedish 212-stream refinery data audit (2026-12-19)

### 39.1 Preem Lysekil — 2013 inventory report

Primary source: Andersson, E., Franck, P.-Å., Åsblad, A. and Berntsson, T. (2013), *Pinch analysis at Preem LYR*, Chalmers University of Technology / CIT Industriell Energi AB, public PDF: https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf.

The report states that the inventory was performed during November–December 2011 and that process-computer screenshots used in the extraction were captured on 2010-04-23 at approximately the same time under stable, normal operation. Inputs included PFDs, screenshots from the process computer, internal Preem studies, contact with process engineers and access to current and historical process-computer data. Stream duties were calculated from flow and physical data. The report explicitly warns that flow may be unavailable, composition may be unknown, and estimates may be made from nearby equipment data with process-engineer assistance. Historical logged data were useful in some cases.

The report identifies the underlying extraction workbook as a separate file with worksheets by process unit and per-stream calculation areas. It says the file is administered by CIT Industriell Energi and updated when better information is found. The report points to a separate document, *Pinch Analysis at LYR-Data*, Appendix 1, for the resulting stream-data sheet (Tstart, Ttarget, Q and minimum temperature contribution). That separate stream workbook/document was not located as a public downloadable file in this review. The report itself therefore does not provide a complete public 212-row or full-refinery machine-readable dataset.

The report documents substantial uncertainty sources: missing instrumentation, instrument accuracy, incorrect physical data from unknown composition or phase change, uncertain temperature/pressure, and possible mismatch between screenshot instrument position and actual stream location. It also notes that hot- and cold-side duties for a given exchanger can differ considerably. These statements must be carried into the dataset quality flags; the stream inventory is not a uniformly measured, independently closed dataset.

Whole-refinery reported energy context includes 409 MW net heat demand, 167 MW process steam use and approximately 16.8–17 MW steam expanded for other purposes. The 2013 report's theoretical targeting cases are constrained by different process-integration assumptions; they are not observed savings.

### 39.2 Preem Part II — what can actually be transcribed

Primary source: Åsblad et al. (2014), *Pinch analysis at Preem LYR II: Modifications*, public PDF: https://publications.lib.chalmers.se/records/fulltext/198580/198580.pdf.

This report republishes selected steady-state stream tables:
- Table 5, ICR 810: 19 rows, with stream description, hot/cold type, Tin, target temperature and duty.
- Table 6, MHC 240: 12 rows, with the same principal fields.
These tables are useful for a traceable partial transcription. They do not represent every stream in the refinery, and they must not be relabelled as the complete Preem stream workbook. The report also specifies exclusions such as stripper steam not included as a heat demand; the MHC table includes flue-gas heat with an explicit caveat about existing air preheating. Table-level scope must be retained in any CSV.

The published values permit a constant-CP-equivalent stream representation only if the reported duty and temperature span are used to calculate an apparent heat-capacity flow, CPdot_app = Q/|Ttarget−Tin|. This is a derived convenience for PTA, not a measured thermophysical property. It must not be labelled as Cp, mass flow or measured enthalpy. The reports discuss flow and physical properties as inputs to duty estimation but do not publish a complete per-row mass-flow/composition/pressure/property matrix in these tables.

### 39.3 Swedish refinery — 212 thermal streams

Primary source: Svensson, E., Morandin, M., Harvey, S. and Papadokonstantakis, S. (2020), “Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery,” *Energies*, 13(4), 958, DOI: 10.3390/en13040958; https://doi.org/10.3390/en13040958. Full-text PDF: https://research.chalmers.se/publication/516933/file/516933_Fulltext.pdf.

The paper reports 90 cold and 122 hot streams (212 total), with stream temperatures and heat loads for the majority of refinery heat exchangers collected in 2008 with process-engineer assistance. It reports 1,226 MW total cold-stream heat demand and 1,372 MW total hot-stream cooling demand. The paper further reports 409 MW furnace heat, 167 MW heat delivered by the steam network, and about 25 MW high-pressure steam produced in utility boilers; it describes 817 MW as supplied by direct process recovery or via the steam network and estimates 650 MW direct process heat recovery. Indicated steam flows are explicitly described as rough estimates for current operation.

The reviewed full-text article does not provide a complete 212-row stream table, row-level temperatures and duties for all streams, a downloadable raw measurement file, timestamped historian data, or full stream flow/composition/Cp/enthalpy/pressure records. The 212 count and aggregate loads are valid reported case descriptors, but they are insufficient for an independently reconstructed stream-level energy balance. Figure-based extraction must not be used to fabricate precise per-stream values.

### 39.4 Lineage and comparability ruling

The Swedish 212-stream article and the Preem Lysekil reports are both Swedish refinery heat-integration sources, but the reviewed primary texts do not establish that they describe the same refinery or identical data lineage. They must remain separate case records unless a primary source proves the relationship. Do not merge the 212-stream count with Preem's selected ICR/MHC tables or infer that Preem has exactly 212 streams.

### 39.5 Dataset classification and permitted use

| Case | Publicly recoverable data | Not publicly established | Permitted use |
|---|---|---|---|
| Preem LYR 2013 | Whole-refinery aggregate energy figures, methodology and source-quality description | Complete workbook, all stream rows, raw historian series, complete properties | Provenance/methodology audit; aggregate balance context |
| Preem ICR 810 / MHC 240 (2014) | 31 selected rows in Tables 5–6 with type, Tin, target temperature and duty | Complete refinery inventory, measured mass flow/composition/property matrix, timestamped data | Transcribe selected tables; PTA using apparent CPdot with explicit derived label |
| Swedish refinery 2020 | 212-stream count split, aggregate hot/cold loads and reported site-energy context | Complete row-level stream table, raw historian, full property matrix | Aggregate benchmark and constrained heat-integration literature comparison only |

No independent raw historian validation or full stream-level energy-balance closure is available from these public records alone. A later PTA run may use the 31 Preem rows as a partial published-data benchmark, but it must preserve report table/page provenance, units, exclusions and the derived nature of CPdot_app. No stream values should be imputed from figures or guessed.

### Sources reviewed
- Preem Part I (2013): https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf
- Preem Part II (2014): https://publications.lib.chalmers.se/records/fulltext/198580/198580.pdf
- Swedish refinery article (2020): https://doi.org/10.3390/en13040958
- Chalmers full-text copy: https://research.chalmers.se/publication/516933/file/516933_Fulltext.pdf

This is a source and data-availability audit, not a reconstruction of the unavailable Preem workbook or the unreported Swedish 212-row table.


### 39.6 Archived transcription artifact

The selected Preem tables have now been transcribed into `datasets/Preem-LYR-2014/selected-streams-ICR810-MHC240.csv`: 19 ICR 810 rows from Table 5 and 12 MHC 240 rows from Table 6. The CSV retains the published stream label, hot/cold classification, Tin, target temperature and duty. It also contains an explicitly labelled derived `apparent_Cp_flow_MW_per_K_derived = Q/|ΔT|` field solely to support constant-CP PTA calculations; this is not a measured Cp or mass-flow value. The adjacent README documents table exclusions, source provenance and use restrictions. No corresponding 212-row Swedish CSV was created because the reviewed source does not publish the complete row-level values.


## 39. Preem Lysekil HCU appendix: a separately recoverable 18-stream table

A second Preem Lysekil source was recovered and checked: Cristina Murcia Mayo (2015), *Process Stream Data Analysis: Data Reconciliation and Gross Error Detection for Process Integration Studies*, Chalmers University of Technology, Appendix 9.1. The thesis identifies the source as a dataset supplied by Preem for the Lysekil refinery Hydrocracker Unit (HCU). Table 9.1 publishes 19 stream rows (IDs 810-1 through 810-18, with 810-5A and 810-5B as split entries). The source's prose says the full HCU contains many streams and units and that a reduced network was selected for the thesis. A faithful transcription has been added at `datasets/Preem-HCU-2015/streams.csv`.

### 39.1 What is actually available
- Table 9.1 includes stream ID/description, start and target temperatures, heat duty Q, minimum temperature difference contribution, and a field printed as FCP [MJ/Kg].
- Table 9.2 lists 32 temperature variables with bounds. Some unavailable measurements are explicitly represented by estimates; several entries preserve multiple readings separated by slashes.
- The thesis abstract reports a data-reconciliation result: of 32 temperature measurements, all reconciled values except two fall within specified bounds; the two outside bounds are identified as confirmed gross errors. The thesis itself calls the proposed solution preliminary and a recommendation.
- The 2013 whole-refinery Preem report separately says the full stream-extraction workbook and background calculations are administered by CIT; its public report is not that workbook. The 2014 report publishes selected ICR 810 and MHC 240 tables (31 rows already archived in this repository). These are not interchangeable with the 2015 HCU appendix.

### 39.2 Limits and lineage rules
- The HCU appendix is a published process-stream table, not a timestamped historian export.
- The public table does not provide the complete synchronized pressure, composition, mass-flow, Cp/enthalpy, and paired exchanger-side measurement matrix needed for independent measured energy-balance closure.
- The 19-row HCU appendix and the 31-row 2014 selected ICR/MHC table are same-refinery literature records but distinct publication scopes; do not sum them into a single stream count without mapping overlaps.
- The 2020 Swedish refinery paper reporting 212 thermal streams (90 cold, 122 hot) is a distinct case in the current evidence register. Its full text does not establish that it is Preem Lysekil; do not label it as Preem or merge its lineage.
- Therefore, the claim "212 Preem streams" is unsupported by the sources reviewed. The defensible wording is "a separate Swedish refinery study reports 212 streams"; site identity remains unverified.

### 39.3 Eligibility
**Eligible:** source-faithful PTA benchmark, data-reconciliation algorithm test, uncertainty/estimate-flag handling, and reproducibility demonstrations.
**Not eligible:** time-series fouling prediction, raw historian model training, refinery-wide HEN closure, or independent field validation.


## 40. Bibliography crosswalk repair after Preem HCU addition

A structural re-count of the live register found one empty CSV record and two existing CSV source keys without matching BibTeX entries: Patil et al. (2022), DOI 10.1016/j.cherd.2022.07.011, and Ujević Andrijić et al. (2022), DOI 10.1080/01457632.2021.2016149. The empty CSV record was removed, and the two corresponding BibTeX records were added. After normalization and re-count, the register contains 33 non-empty CSV records and 33 BibTeX entries. Key matching is exact in both directions (0 unmatched CSV keys; 0 unmatched BibTeX keys). This is a structural key-level check only; it does not replace full reference formatting review or claim-by-claim citation verification.


## 41. Suez Oil Petroleum Company (SOPC) ADU: published stream-table reference, confidential underlying data

Abo-mousa et al. (2023), *Graphical analysis and revamping of crude distillation units under variable operational scenarios*, DOI 10.1016/j.cscee.2023.100490, explicitly identifies SOPC (Suez, Egypt) as the provider of actual industrial data. The case is an atmospheric distillation unit processing more than 5,000 t/day and has two operating modes: reformer in operation without naphtha stabilizer, and operation with a naphtha stabilizer. The first mode is described as 9 hot streams + 2 cold streams and 11 exchanger units. The article says supplementary Table S1 contains supply/target temperatures, duties, flow rates and specific heat capacities; Table S5 is described similarly for the second mode. However, the article's data-availability statement explicitly says the data used are confidential. The UCL repository copy available in this audit exposed the main article PDF but not a retrievable supplementary workbook. Therefore no stream rows have been fabricated or digitized from diagrams.

### 41.1 Reproducible published aggregates
- Mode 1: fired-heater duty 23.94 MW; water cooling 3.5081 MW; air cooling 22.586 MW; total cooling 26.09 MW; reported ΔTmin ≈25°C; crude temperature before fired heater 253°C.
- Mode 1 pinch targets: hot utility 20.71 MW; cold utility target approximately 22.86 MW. Reported graphical retrofit estimates hot utility savings of 13.5% and cold utility savings of 12.3%; the HYSYS solution reports 13.1% and 12.3%.
- Mode 2: fired heater 23.94 MW plus boiler 4.3 MW; total hot utility 28.24 MW; water cooling 7.8081 MW and air cooling 22.586 MW; total cooling 30.3941 MW; ΔTmin ≈25°C; pinch temperatures 195°C hot / 170°C cold; targets 22.2 MW hot and 24.35 MW cold.
- These are published case-level utility/target values and retrofit calculations, not a row-level independent energy-balance validation. Some article passages report slightly different rounded or modeled base-case values; preserve the distinction between reported operating base, simulated base and retrofit scenario.

### 41.2 Eligibility and limitations
**Eligible now:** source-audited benchmark for HEN topology, pinch targets, utility consumption and scenario comparison; aggregate-level reconstruction with uncertainty notes.
**Not eligible now:** independent stream-by-stream heat balance, raw historian/time-series fouling model, or a claim that the confidential stream table has been downloaded.
**Potential next action:** continue searching for the separately hosted supplementary Tables S1/S5; only if the exact publisher file is found should stream rows be transcribed, with original units and provenance preserved.

### 41.3 Separate Egyptian refinery case: Hussein et al. (2021)
Hussein et al. describe a Middle East Petroleum Refinery illustrative CDU with ten exchangers, crude feed entering the HEN at 25°C and 15 atm and reaching 220°C before the furnace; the article reports 96.29 MW actual versus 67.83 MW target total utilities (37.84→23.61 MW hot; 58.45→44.22 MW cold). The paper uses Aspen HYSYS 10.1 / Energy Analyzer and a Peng–Robinson fluid package. Its accessible PDF does not provide a complete machine-readable stream table or historian export. Although one author is affiliated with an institute in Suez, that does not prove that the case is SOPC or the same plant as the 2023 case. It is registered as a separate, site-unresolved Egyptian refinery case.


### 41.4 Internal numerical discrepancies to preserve

The accessible 2023 article contains small but material inconsistencies between prose, component sums and its result table:
- Mode 1 cooling: prose components 3.5081 MW water + 22.586 MW air sum to 26.0941 MW (rounded to 26.09 MW), while Table 3 reports base-case cold utility of 25.816 MW. Do not treat these as identical; retain both source-reported values and flag the 0.2781 MW difference.
- Mode 2 hot utility: the stated components 23.94 MW fired heater + 4.30 MW boiler sum to 28.24 MW, while the conclusion reports 28.28 MW. Preserve the discrepancy (0.04 MW) rather than silently correcting the source.
- The article's narrative uses multiple modeling/reporting baselines (plant base, simulated base, graphical solution, Aspen solution). These must remain separate columns in any future extraction.

### 41.5 Egyptian delayed-coker HEN case (Alazmi et al., 2024)
Alazmi et al. (2024) report a delayed-coker unit at an unnamed Egyptian refinery. The accessible publisher record and indexed article sections describe 29 exchanger units and approximately 36 process streams. The study applies graphical Pinch-based revamping and reports 4.72 MW hot-energy savings, 4.83 MW equivalent electricity savings, annual energy-cost savings of approximately US$3.39 million, and annual CO2 reduction of 32,184 t; the abstract reports relative reductions of 11% in energy and 13% in CO2. These are outputs of the proposed revamp scenario, not measured post-implementation performance. The accessible ScienceDirect full-text page was not retrievable in this audit session, so the complete stream table, source units, supplementary files and data-availability statement have not yet been verified row by row. Register this as one published HEN case and a promising stream-table reconstruction candidate, not as a raw historian dataset. The refinery name is not disclosed in the accessible record; it must not be identified as SOPC Suez or linked to another Egyptian case without explicit evidence.

### 41.6 Egyptian CDU rigorous simulation case (Gadalla et al., 2015)
Gadalla et al. (2015) describe a real Egyptian CDU processing 100,000 bbl/day of Arabian-origin crude. The study models the distillation column and associated HEN together and reports validation against actual column operating parameters, product-cut flows/specifications and HEN details, with a maximum error of 5%. The indexed article sections report a 50.3 MW minimum heating requirement at deltaTmin = 24 C and an approximately 16% energy reduction for a zero-column-modification optimization scenario. This is evidence of model validation performed by the source authors, not evidence that the underlying raw plant data are publicly available to this project. The accessible publisher page did not expose a complete machine-readable stream table or historian export, and the refinery identity is not disclosed in the reviewed records. Retain the paper as technically relevant prior art and a possible literature-model reconstruction source; do not count it as acquired raw data, independent validation of this project, or the same site as SOPC or the 2024 delayed-coker study.

### 41.7 Egyptian case lineage and dataset eligibility decision
The 2023 SOPC Suez ADU, 2024 unnamed Egyptian delayed-coker unit, 2015 unnamed Egyptian CDU, and 2021 “Middle East Petroleum Refinery” case remain four separate publication/case records. No source reviewed here establishes that any two refer to the same physical refinery. The 2024 and 2015 cases are potentially useful for steady-state HEN reconstruction if their stream-level tables can be extracted and transcribed with provenance. None currently qualifies as a public timestamped historian dataset for time-series fouling training or independent field validation. The 2024 DCU is the next priority for full stream-table extraction because it is newer and reports a relatively rich HEN (29 exchangers, approximately 36 streams); the 2015 CDU remains a secondary model-reconstruction candidate.

### 41.8 Alazmi et al. (2024) preprint-to-journal version cross-check
The 15 May 2024 SSRN preprint (26 pages) and the October 2024 journal publication describe the same delayed-coker case and the same 29-exchanger/approximately 36-stream network. The preprint abstract reports rounded savings of 4.8 MW hot energy and 4.8 MW equivalent electricity; the final journal record reports 4.72 MW and 4.83 MW, respectively. These are source-version differences, not two cases or independent results. The manuscript should cite the final journal version as canonical and use its 4.72/4.83 MW values. Preserve the preprint figures in the audit trail only; do not average, combine or silently substitute them. The preprint PDF itself was discoverable but could not be downloaded/opened in this session, so no additional stream-level fields are transcribed from it.

### 42.1 Natural Resources Canada composite delayed-coker benchmark (2012)
The CanmetENERGY report *Energy Recovery at a Delayed Coker Unit* (2012) is a high-value deterministic Pinch regression source. It provides Table 1 with 18 exchanger/service records (17 exchanger services plus fired heater F1), Table 2 with utility data including segmented 9 barg steam generation (BFW sensible preheat 107–180°C and latent heat at 180°C), Table 4 with existing/target utility loads and annual cost savings, Table 5 with cross-pinch duties, and Table 6 with selected retrofit projects. The report describes a nominal 30,000 BPD case. Critically, it states that the simplified data are an amalgamation of four existing delayed-coker units and are identical to none. This is a composite industrial literature example, not one identified refinery and not raw operating data. The 18 Table 1 records are exchanger services, not 18 independent process streams; process streams recur across multiple services. No flow rates, Cp, composition, exchanger area, U, pressure drop, timestamps or fouling/cleaning series are supplied in the transcribed tables.

The repository archives source-faithful transcriptions of Table 1, Table 2, Table 4 and Table 5, plus an arithmetic QA sheet. Recomputed utility sums agree with the source at displayed precision: existing hot demand 39.51 + 3.15 = 42.66 MW; existing cold demand 14.27 + 38.13 + 16.64 = 69.04 MW; target cold utility 23.12 + 36.71 + 6.06 = 65.89 MW. The Table 5 steam-utility and air-cooling pinch totals reconcile to 8.88 MW and 10.58 MW. Selected-project duties sum to 9.57 MW, annual credits to CAN$1.293 million and investment to CAN$1.640 million. These arithmetic checks are not a full thermodynamic or measured energy-balance closure. The selected retrofit scenario is engineering analysis, not measured post-retrofit operation. The report carries Crown copyright (2012); no open licence or blanket redistribution permission is assumed. The case is eligible as a deterministic software benchmark and source-transcription test only, not as industrial validation or a time-series fouling dataset.


## 43. Assembled master manuscript and live bibliography crosswalk — 2026-12-19

The modular Abstract, Introduction, Methods, Results, Discussion and Conclusions were consolidated into `manuscript/MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md`. The assembled master includes the EXP-21N structural/LP result and a working bibliography generated from the central BibTeX register.

A fresh key-level comparison was performed against the live branch files:
- BibTeX records: **38**.
- CSV data records: **38** (physical CSV lines after the header; the custom field parser must account for quoted commas and long limitation fields).
- BibTeX keys absent from CSV: **0**.
- CSV keys absent from BibTeX: **0**.
- Working bibliography entries rendered in the master: **38**.

This confirms key-level register coverage only. It does **not** establish that every listed source is cited, that every citation supports the exact sentence, or that all 38 records were full-text reviewed. The working reference list abbreviates long author lists and is not yet a journal-compliant final bibliography. At final freeze, remove uncited entries, expand authors as required by the target journal, verify all metadata and source passages, and run a sentence-level citation audit.

The master manuscript is approximately 16,934 words after the EXP-21N update and working-bibliography formatting. It remains an internal working draft, not submission-ready.

## 44. In-text citation and figure-integrity follow-up — 2026-12-19

A new pass was performed on the assembled master after the initial bibliography insertion.

### Citation coverage
- The 38 BibTeX keys remain aligned with the 38 records in `references.csv`.
- All 38 bibliography records now have at least one author/year or corporate-author/year match in the manuscript body. The missing explicit citations for the NPTEL and Cornell educational benchmarks, the Preem 2013/2014 reports, the Swedish 2020 aggregate study, the Murcia Mayo 2015 thesis, and the Hussein et al. 2021 case were added at the relevant passages.
- This is a preliminary citation-presence audit, not a sentence-level proof that each source supports every adjacent statement. Exact page/table verification and source-to-claim review remain required.
- The NPTEL source correctly remains `n.d.`; no publication year was invented.

### Figure integrity and clarity
- Figures 1 and 2 were regenerated with zero-based vertical axes. Their plotted values remain the five-point Zawia reformer ΔTmin grid from the committed case-summary CSV; this avoids visually exaggerating the modest target changes through truncated y-axes.
- Figure 3 now labels its 14-test count as the historical PTA baseline checkpoint, avoiding confusion with the later 73-pass/1-skip local suite.
- Figure 4's caption was reconciled with the actual SVG labels: E103 cold-side residual +1,028.760 kW and E104 cold-side residual −1,156.900 kW; both remain diagnostic calculated-minus-reported values, not independent measured errors.
- The figure inventory in Results now includes all seven SVG files, including the aligned composite-curve Figures 6 and 7.
- Historical CI wording in Methods/Results was corrected: runs 50187189655 and 50187197131 validate the implementation revision used at that time, not the current manuscript-only branch head.

### Current master
- Assembled master word count: approximately **17,011** including the 38-entry working bibliography.
- All seven primary manuscript sections remain present.
- The master remains an internal draft; final journal style, full source-page audit, grayscale/column-size review, and independent human review are not complete.

## 45. Recent HEN prior-art expansion — 2026-12-19

A focused follow-up search added three recent, directly relevant records to the central bibliography and manuscript:

- **Trafczynski, Markowski and Urbaniec (2023):** publisher abstract reports measurement-aided fouling monitoring and optimal online cleaning scheduling for a real-life 26-exchanger crude-distillation HEN, using three years of historical operating records. Full text and raw-data access were not verified in this pass.
- **Mohammed and Bin Shams (2025):** publisher abstract and data statement describe static/dynamic PCA and PLS for real-time refinery HEN leak detection; data are available from the corresponding author on reasonable request, not publicly downloadable. Leak detection is adjacent to, but distinct from, fouling estimation.
- **Ulyev, Boldyryev and Kuznetsov (2023):** publisher abstract/indexed sections describe stream-splitting/mixing-aware super-targeting and energy-capital trade-offs for an ethylene-oxide process. This is prior art for pinch pre-design and stream splitting, not a refinery case.

The additions are recorded in `references/references.bib`, `references/references.csv`, and `references/CITATION-MAP.md`, and are cited in the Introduction and Discussion. They further narrow the novelty boundary: the paper does not claim a new fouling monitor, cleaning scheduler, real-time HEN monitoring framework, or stream-splitting-aware super-targeting algorithm.

Current central bibliography and assembled manuscript counts:
- BibTeX records: **41**.
- CSV records: **41**.
- Master working-reference entries: **41**.
- Preliminary author/year citation-presence scan: **41/41** records have a matching in-text author/year occurrence. This is not a sentence-level proof of claim support.
- Assembled master: approximately **17,248 words** including the working bibliography.

## 46. Main-text compression and supplement transfer — 2026-12-19

- Reduced the assembled main manuscript from approximately 17,248 to **13,209 words** (approximately **11,852 words before references**).
- Moved the extended fouling-monitoring prior-art and refinery dataset-lineage review into `manuscript/SUPPLEMENTARY-MATERIAL-EXTENDED-PRIOR-ART-AND-DATASET-LINEAGE-v0.1.md` (approximately **5,130 words**).
- The main Discussion now retains concise evidence-bound summaries and explicit citations for the prior-art and dataset lineages; detailed case-specific limitations remain preserved in the supplement.
- The modular Discussion draft was synchronized with the condensed main Discussion, and its claim-control checklist was updated for checks already completed.
- The main manuscript still requires target-journal word-limit selection, final source-page verification, independent technical review, and final figure/table styling.

## 47. Superseding register and manuscript checkpoint — 2026-12-20

This dated addendum supersedes earlier bibliography counts in Sections 1 and 43–46. Those sections document historical audit snapshots and must not be read as the current register state.

### Current cross-register check

- BibTeX records in `references/references.bib`: **42**.
- Data records in `references/references.csv`: **42**.
- Numbered working-reference entries in `manuscript/MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md`: **42**.
- Xu et al. (2022), DOI `10.3390/pr10081459`, is present in all three registers and in `references/CITATION-MAP.md`.
- The two literature HEN benchmark cases are both from Xu et al. (2022), Table 2 and Table 4. They are two cases in one publication, not two independent publications or refinery sites.
- The assembled master now contains the two benchmark results and the corrected EXP-21D/EXP-21L candidate-edge scope distinction. The abstract draft and main manuscript abstract are synchronized at 225 words.
- The latest recorded source-code test success remains CI run `50531995317` for fix commit `3f328c183cf7848470bed93dad084b9cef4ff2c9` (9 passed). Subsequent commit `6666ca2290da31776e58d071600a3b393fab71a5` is a figure-label/documentation revision; no separate CI run for that documentation-only head is recorded here.

### Citation-quality interpretation

The 42/42 cross-register result establishes bibliographic key/count alignment, not complete sentence-level source support. The earlier preliminary author/year matching checks likewise do not prove that each adjacent statement is supported by the cited source passage. Exact source-page/table verification remains open, especially for numerical claims and sources whose full text was not accessible.

### Current delivery blockers

1. The Shiraz pagination discrepancy, NPTEL metadata and Cornell teaching-resource metadata remain unresolved or intentionally undated.
2. The manuscript still needs sentence-level citation verification and exact page/table pointers for numeric statements.
3. All seven SVG figures need a final source-data, caption, grayscale and print-size review.
4. The complete HTML artifact `manuscript/ARTICLE-COMPLETE-HTML-FA.html` is stale: it predates the 2026-12-20 benchmark and candidate-edge updates and must be regenerated before being presented as the current manuscript.
5. The main manuscript remains an internal draft; independent technical review and journal/conference template compliance are not complete.

No raw refinery historian data, independent industrial validation, complete CDU synthesis, or temporal fouling validation is established by these updates.

## 48. Targeted sentence-level citation pass — 2026-12-20

This is a targeted pass over the assembled master, not a claim that every sentence has been independently peer-reviewed. The following source-dependent claims were identified as needing a closer citation immediately adjacent to the statement and were corrected:

| Location | Citation action | Support boundary |
|---|---|---|
| Introduction, publication-version and case-lineage discussion | Added Khorshidi et al. (2016), Rahouma et al. (2022), Rashed et al. (2024), and Ali et al. (2026). | Supports the concrete examples of repeated refinery case publications and the source-lineage issue; not a universal statistical claim about all refinery literature. |
| Introduction, three current case lineages | Added citations to the Shiraz (Khorshidi et al., 2016), Zawia reformer (Eltnay et al., 2026), and Zawiya CDU publication lineage (Rahouma et al., 2022; Rashed et al., 2024; Ali et al., 2026). | Each named case now has an adjacent source citation. |
| Methods 2.3, primary case eligibility list | Added the relevant primary source after each of the three refinery cases. | The seven/five/nine stream counts remain project-transcribed case facts; cite the source table and repository transcription together when finalizing the source-page table. |
| Methods 2.5, constant-CP PTA/pinch method | Added Linnhoff and Hindmarsh (1983), DOI 10.1016/0009-2509(83)80185-7, and registered it as reference 43. | Foundational pinch/HEN design context; does not establish the project's implementation or benchmark results. |
| Methods 2.8, REF-X/Lozano refinery preheat-train record | Added Lozano-Santamaria and Macchietto (2022) immediately after the 1,240 daily-observation statement. | Supports the published case description; the project's lack of raw row-level historian access remains explicit. |
| Methods 2.8, Rijeka time-series access | Added Ujević Andrijić and Rimac (2025) immediately after the 61,170 five-minute-observation/data-access statement. | Supports the published observation count and request-only data availability; no claim of project access. |

### Bibliography and register reconciliation after this pass

- BibTeX: 43 unique keys.
- CSV: 43 data records.
- Assembled master: 43 numbered references.
- The new Linnhoff–Hindmarsh record is present in the BibTeX, CSV, citation map and numbered reference list.
- A deterministic author/year presence scan found a manuscript occurrence for all 43 records after normalizing the Ujević/Andrijić diacritics. This is a presence check only, not sentence-level semantic verification.
- The main manuscript is 13,591 whitespace-separated words including references in this revision. Word count is a whitespace-token count, not a journal-specific word count.

### Remaining sentence-level/source-location work

1. Build a source-page/table locator for every numeric input and source-derived claim, especially the stream counts, observation counts, data cadence, duty residuals and reported utility targets.
2. Verify each citation against the exact cited passage/table in the accessible source PDF or publisher HTML; author/year proximity alone is insufficient.
3. Review the Supplementary Material with the same claim-to-source standard; this pass focused on the assembled main manuscript.
4. Confirm journal-required reference formatting and full author lists at submission freeze.

CI note: this change is bibliography/manuscript documentation only. No new code CI run was triggered or claimed for commit `227293fc1527357f2eb3fa8b1baec837928cf6f4`; the latest recorded code test remains run `50531995317` on the earlier code-fix commit.

### Final count correction after adjacent-citation additions — 2026-12-20

The assembled master received three additional adjacent-citation edits after the initial Section 48 count was recorded: the seven-execution/three-lineage summary, the Shiraz hot/cold duty difference, and the four-table primary-source transcription audit. The current exact whitespace-token count is therefore **13,631**, not 13,591. The bibliography counts remain **43/43/43** (BibTeX/CSV/numbered references), and the numbered sequence is continuous from 1 through 43.


## Final citation/register pass — 2026-12-20

The current assembled master and supplementary file were checked against the central register. The repository has 44 BibTeX entries, 44 CSV data records and 44 numbered references (continuous 1–44). A first-author/year presence scan found all 44 BibTeX entries represented in the main text or supplement; this is only an automated presence test and does not prove sentence-level semantic support. Existing source-locator records cover the primary Shiraz, Zawia reformer and Zawiya CDU numerical inputs, while detailed supplementary numeric claims still require expert source-by-source review.

One secondary-source citation was normalized: Patil et al. (2023) are now cited as the accessible inspected source for the ten-exchanger HEN-2 description and for the attribution to Smaïli et al. (2002). The original 2002 source was not independently inspected and is not represented as a directly verified bibliography entry. This avoids implying a first-hand review that did not occur.

The remaining bibliography limitation is not count alignment; it is source-level coverage. Several relevant prior-art records are intentionally marked abstract-/indexed-section-reviewed or not full-text-accessible in `references.csv`. Claims based on those sources remain bounded to the accessible evidence, and no full-text review is claimed where the record says otherwise.
