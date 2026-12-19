# Manuscript citation and consistency audit — 2026-12-19

**Repository:** `mohammadjafarzadeh1382/Refinery-heat-integration`  
**Branch:** `feature/pta-engine-v0.1`  
**Audit scope:** central BibTeX/CSV/citation map and six manuscript drafts (Introduction, Methods, Results, Discussion, Conclusions, Abstract).  
**Status:** First-pass automated crosswalk plus targeted primary-publisher verification. This is not a full sentence-by-sentence peer review.

## 1. Bibliography register integrity

- BibTeX records: **20**.
- CSV records: **20**.
- BibTeX keys absent from CSV: **0**.
- CSV keys absent from BibTeX: **0**.
- Citation-map keys absent from BibTeX: **0**.
- The register and citation map therefore have complete key-level coverage at this revision.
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

The Taylor & Francis publisher record confirms the article title, five authors, journal, volume/issue, pages, DOI and its application to an actual crude-oil distillation-unit preheating train. This pass verified bibliographic metadata and abstract-level scope only; it did **not** inspect the full article's detailed method, data statement or exact supporting passages.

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
