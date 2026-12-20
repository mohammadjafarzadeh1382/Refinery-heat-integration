# Manuscript workspace

**Working title:** Evidence-Aware Reproducibility and Heat-Integration Assessment of Published Refinery Cases  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** Assembled master draft v0.2 plus modular section drafts; internal review only, not submission-ready.

## Assembled master manuscript

- [MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md](MAIN-MANUSCRIPT-ASSEMBLED-DRAFT-v0.2.md) — consolidated 13,850-word working manuscript incorporating the six modular sections, restricted HEN allocation results, limitations and data/code availability. A 44-record working bibliography is now rendered from the central BibTeX register; all 44 records have an initial author-year match in the manuscript body, but sentence-level support and journal-style verification remain open.
- `MAIN-MANUSCRIPT-DRAFT-v0.1.md` is superseded and retained as a historical pointer only.

## Draft sections

| Manuscript section | File | Status |
|---|---|---|
| Abstract | [ABSTRACT-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](ABSTRACT-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | 233-word evidence-bounded abstract; conference/journal-specific limit and format remain unverified |
| 1. Introduction | [INTRODUCTION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](INTRODUCTION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | Updated 2026-12-19 with recent super-targeting, cleaning-schedule and real-time HEN monitoring prior art; author and source-page review required |
| 2. Materials and methods | [METHODS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](METHODS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | Updated 2026-12-19 with restricted HEN formulation, corrected section order and reference placement; final citation and technical review required |
| 3–4. Results | [RESULTS-DRAFT-PTA-CASE-REPRODUCTION-v0.1.md](RESULTS-DRAFT-PTA-CASE-REPRODUCTION-v0.1.md) | Updated 2026-12-19 with EXP-21 outcomes, sequential subsection numbering and primary-source citations; figure/table freeze and cross-check against raw outputs remain |
| 5. Discussion | [DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | Updated 2026-12-19 with recent HEN cleaning, leak-monitoring and super-targeting prior art; numerical, source-page and independent technical review required |
| 6. Conclusions | [CONCLUSIONS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](CONCLUSIONS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | Initial evidence-bounded draft added 2026-12-19; numerical, citation and independent technical review required |

## Supplementary material

The extended prior-art and dataset-lineage review has been moved out of the main Discussion into [SUPPLEMENTARY-MATERIAL-EXTENDED-PRIOR-ART-AND-DATASET-LINEAGE-v0.1.md](SUPPLEMENTARY-MATERIAL-EXTENDED-PRIOR-ART-AND-DATASET-LINEAGE-v0.1.md) (approximately 6,576 words). The main manuscript retains concise evidence-bound summaries and citations.

## Numerical integrity cross-check

The selected numerical statements in the assembled master were compared against the committed PTA, source-precision, OAT, EXP-17 and HEN JSON/CSV outputs. The audit and remaining scope limits are recorded in [MANUSCRIPT-NUMERICAL-CROSSCHECK-2026-12-19.md](../research-management/MANUSCRIPT-NUMERICAL-CROSSCHECK-2026-12-19.md). This is a text-to-output consistency check, not an independent scientific review.

## Figure set

Seven SVG figures are stored in `figures/`. Figures 1 and 2 use zero-based vertical axes after the 2026-12-19 visual-integrity pass. Figure 3 labels the 14-test count as the historical PTA baseline checkpoint, not the later full repository suite. Figures 6 and 7 show aligned composite curves at their declared ΔTmin values. Final grayscale, typography, target-journal sizing and caption checks remain open.

## Central evidence and citation controls

- The canonical bibliography is maintained in [../references/references.bib](../references/references.bib).
- The machine-readable source register is maintained in [../references/references.csv](../references/references.csv).
- Claim-to-source mapping is maintained in [../references/CITATION-MAP.md](../references/CITATION-MAP.md).
- Research limitations, data-access status and validation gates are recorded under `research-management/`.

## Manuscript-wide claim rules

1. Count the 2022, 2024 and 2026 Zawiya CDU publications as one publication lineage, not three independent refineries.
2. Describe the eligible PTA cases as reproductions/calculations from published steady-state stream tables; do not call them independent industrial validation.
3. Treat the two educational PTA examples and the two Xu et al. (2022) literature cases as numerical implementation benchmarks, not refinery validation; the two Xu cases belong to one publication.
4. Describe EXP-12/13 as displayed-precision sensitivity, not empirical uncertainty, confidence intervals or operating variability.
5. Keep PTA targeting, exchanger candidate screening and restricted HEN optimization as separate stages.
6. Report solver time limits without a primal incumbent as `NOT_SOLVED`; do not infer infeasibility.
7. Do not claim raw-Historian fouling prediction or temporal validation until the required raw series, tag crosswalk and maintenance-event records are obtained and audited.
8. Keep the manuscript Draft until independent technical review, bibliographic verification, figure production and author approval are complete.

## Immediate writing sequence

1. Reconcile the Methods and Results drafts with the latest archived EXP-21A–EXP-21L outputs and current solver statuses.
2. Freeze the case-level results tables and figure captions from committed machine-readable outputs.
3. Complete the independent source-transcription/equation review and resolve bibliographic metadata.
4. Cross-check all six manuscript components and adapt the Abstract, tables and figures to a selected journal's author instructions.
5. Obtain independent technical review and author approval before submission.

## 2026-12-20 synchronization note

The assembled master and abstract draft were updated on 20 December 2026 with two literature HEN benchmark cases from Xu et al. (2022) and the EXP-21D/EXP-21L candidate-edge scope correction. The central bibliography currently contains 44 aligned BibTeX, CSV and working-reference records. The sentence-level citation audit and independent technical review remain open.

**HTML warning:** `ARTICLE-COMPLETE-HTML-FA.html` is an earlier preview and is not synchronized with the current 20 December manuscript. Do not use it as the submission copy until regenerated from the current master and supplement.

## Citation update — 2026-12-20

The central bibliography now contains 43 unique BibTeX records, 43 CSV rows and 43 numbered references in the assembled master. Linnhoff and Hindmarsh (1983), DOI 10.1016/0009-2509(83)80185-7, was added as a foundational pinch/HEN design reference. Targeted adjacent citations were added for the case-lineage examples, the three primary refinery cases, the PTA/pinch method, the REF-X/Lozano observation series and the Rijeka observation/data-access statement.

This was a targeted citation pass, not a complete sentence-by-sentence source-page audit. Exact page/table verification for numeric claims and the supplementary material remain open. The existing HTML preview remains stale.


## Historical integrity checkpoint — 2026-12-20 (superseded)

This earlier checkpoint recorded the previous 13,850-word main manuscript, 6,576-word supplement and older CI poll. It is retained for audit history only. The current counts, validation runs, HTML rebuild and open submission gates are recorded in the later **Editorial closeout** and **HTML rebuild confirmation** sections below.


## Editorial closeout — 2026-12-20

The assembled master is 13,908 whitespace-separated words including its 44 numbered references; the abstract is 233 words and the supplementary material is 6,624 whitespace-separated words. The 44 BibTeX keys, 44 CSV records and 44 numbered references are aligned. A first-author/year presence check finds each registered source represented in the main manuscript or supplement; this is a bibliographic-presence check, not semantic proof for every sentence.

The reproducibility section has been updated to the clean code-validation target `d975ceb6a0759e34d2cde41ba90eabb44174bfd1` and runs 50611325605 / 50611325609. The earlier 14-test checkpoint is now explicitly historical. The supplementary HEN-2 discussion has been corrected to cite Patil et al. (2023) as the inspected secondary source and to disclose that the original Smaïli et al. (2002) paper was not independently inspected. Supplementary section numbering is now continuous through S13.

**HTML status:** the standalone HTML has been rebuilt from the current assembled manuscript and supplementary file. It renders all seven SVGs using repository-relative `figures/` image paths, without a remote Markdown renderer, CDN or runtime script. The adjacent `manuscript/figures/` directory must be preserved; this is not a single-file portable package or venue-formatted submission copy. Visual print-size/grayscale sign-off remains open.

Still external/unresolved: target journal or conference and its official instructions have not been identified; no independent human technical reviewer or written co-author approval is recorded; raw refinery Historian data and independent field validation remain unavailable. The manuscript therefore remains an internal review draft, not submission-ready.


## HTML rebuild confirmation — 2026-12-20

`ARTICLE-COMPLETE-HTML-FA.html` was regenerated from the current assembled master and supplementary source. The seven SVGs are included as image elements with repository-relative `figures/...` paths; the page has no script, CDN, or remote Markdown renderer. The file is designed to be viewed within the repository structure, with `manuscript/figures/` preserved beside the HTML. This does not constitute visual proofing at target journal print size or venue-specific formatting.


Closeout report: [MANUSCRIPT-EDITORIAL-CLOSEOUT-2026-12-20.md](../research-management/MANUSCRIPT-EDITORIAL-CLOSEOUT-2026-12-20.md).