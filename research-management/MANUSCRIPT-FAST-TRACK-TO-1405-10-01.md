# Manuscript fast-track plan — deadline 1405-10-01

**Created:** 2026-12-19  
**Target:** complete, internally auditable manuscript draft by 1405-10-01 (2026-12-22).  
**Repository:** `mohammadjafarzadeh1382/Refinery-heat-integration`  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** ACTIVE — deadline-critical plan, not evidence that the manuscript is complete.

## 1. Delivery definition

By the deadline, deliver a complete manuscript draft with title, abstract, keywords, introduction, literature positioning, methods, results, discussion, limitations, conclusions, references, tables, figures and a reproducibility/availability statement. It must pass an internal claim-to-evidence audit. Journal-specific formatting and external peer review may remain after the deadline unless explicitly completed.

No submission, acceptance, Q1 status or independent industrial validation is promised.

## 2. Scope freeze — protect scientific defensibility

### Core paper

A provenance- and consistency-aware assessment of published refinery heat-integration evidence and its effect on reproducible Pinch targets.

The paper's evidence chain is:

`source lineage and field provenance → dependency/independence classification → source-preserving QA → admissible case calculations → Pinch/utility targets → bounded sensitivity → decision and claim limits`

### Candidate cases and permitted use

- **Shiraz distillation 2016:** seven-stream published case; duties were calculated by the source authors from operating inputs. Use for targeting and arithmetic/source-dependency analysis, not independent duty validation.
- **Zawia reformer 2026:** seven-stream published operating-data transcription; use for targeting and the existing ΔTmin grid. Preserve the source's stated limits and table/prose discrepancies.
- **Zawiya CDU 2026:** nine-stream published case; use for targeting and the existing source-version/printed-precision sensitivity. Treat 2022/2024/2026 publications as one lineage, not independent plants.
- **Kaduna VDU 2021:** retain only if its current source QA and reproducible PTA output meet the same inclusion criteria; otherwise move it to supplementary/regression evidence.
- **Preem LYR Part II:** optional secondary benchmark of 31 published rows, only if the existing normalized data and QA are ready. It is not the full refinery inventory.
- **Swedish refinery 2020:** aggregate comparison only; never reconstruct or invent the missing 212-row table.
- **PINCHCO Case 23 C10:** quarantine the conflicting row; use only as a labelled source-conflict example, not in the primary baseline.
- **Fouling evidence (EORC/Esfahan, REF-X, Rijeka):** literature/context and data-readiness analysis only unless all model inputs are available and traceable. No time-series ML, pseudo-Historian, temporal holdout or refinery fouling validation claim.

### Explicit exclusions from the deadline-critical core

- Full CDU above-pinch MILP solution: EXP-21L/21N remains NOT_SOLVED; LP relaxation is not an integer-feasible network. Do not present it as a solved HEN design.
- Full cleaning-schedule optimization, economic optimum, carbon optimum and hydraulic optimization unless independently executable, fully parameterized results already exist.
- Any claim of raw refinery Historian acquisition, independent cross-refinery validation, real-time prediction or field validation.
- Any pooled multi-plant time series or independence claim for repeated publications of one refinery.

If the fouling layer cannot pass input sufficiency and validation gates immediately, it is removed from the core title, abstract, hypotheses and conclusions; it may appear as a bounded evidence-gap discussion.

## 3. Evidence and result freeze gates

Before writing numerical claims, freeze:
1. exact branch commit and source file versions;
2. eligible case list, lineage and inclusion/exclusion reasons;
3. units, ΔTmin, CP assumptions, stream boundary and sign convention;
4. source-reported vs transcribed vs source-calculated vs project-calculated fields;
5. the precise distinction between independent checks and arithmetic identities;
6. all solver classifications (FEASIBLE / INFEASIBLE / NOT_SOLVED) without reinterpretation;
7. all sensitivity ranges and whether they are source-supported, printed-resolution or illustrative scenarios;
8. hashes and deterministic regeneration status for every reported table/figure.

A zero energy-identity residual is an arithmetic consistency check, not independent sensor validation.

## 4. Three-day execution sequence

### 2026-12-19 — scope and evidence freeze
- Reconcile CURRENT-STATUS, checklist, experiment register, evidence register and changelog.
- Freeze core cases and create a claim-to-source matrix.
- Inventory all existing PTA outputs, sensitivity outputs, figures and CI artifacts; identify missing or conflicting results.
- Decide whether any fouling model result meets input-sufficiency criteria. Default to exclude if not proven.
- Produce a manuscript outline and table/figure plan.

**Exit gate:** every proposed result has a source, code/output path, units, assumptions and limitation.

### 2026-12-20 — numerical synthesis and methods/results
- Regenerate eligible case results from committed scripts and frozen inputs.
- Reconcile ΔTmin and source-version comparisons; distinguish baseline from sensitivity.
- Produce final case-comparison tables, provenance/dependency table, data-readiness matrix and sensitivity plots.
- Draft Data and Methods, Results, and figure captions directly from verified outputs.
- Recheck all energy balances, numerical precision, and status labels.

**Exit gate:** no number appears in the manuscript without a traceable output or source citation.

### 2026-12-21 — literature, interpretation and complete draft
- Complete a focused, transparent literature search and comparison against the closest prior studies; do not call it PRISMA/systematic unless the screening protocol and counts are actually complete.
- Draft Introduction, related work, Discussion, limitations, conclusions and data/code availability.
- Add a claim-to-evidence matrix and references with verified DOI/URLs.
- Prepare abstract and keywords only after the results are fixed.

**Exit gate:** full manuscript exists and all major claims have supporting evidence.

### 2026-12-22 — audit and delivery
- Run a complete source/citation/units/figure/table consistency audit.
- Check reproducibility commands, code commit, dataset licences and repository availability.
- Remove unsupported novelty, industrial validation, optimization and generalization claims.
- Deliver a complete manuscript draft and a short unresolved-issues list.

**Exit gate:** internally defensible complete draft delivered; unresolved limitations are explicit.

## 5. Required manuscript structure

1. Title
2. Abstract
3. Keywords
4. Introduction and motivation
5. Related work and contribution boundary
6. Evidence corpus, source lineage and provenance taxonomy
7. Methods: source QA, dependency classification, Pinch targeting and sensitivity
8. Results: case eligibility, evidence quality, energy targets, source conflicts and sensitivity
9. Discussion: implications for engineering decisions and data readiness
10. Limitations and threats to validity
11. Conclusions
12. Data/code availability
13. References
14. Supplementary information: case-level source matrix, detailed QA, solver diagnostics and reproducibility instructions

## 6. Mandatory tables and figures

- Table 1: case lineage, source, plant/unit boundary, data class and permitted use.
- Table 2: field-level provenance and independent/non-independent checks.
- Table 3: baseline Pinch targets by eligible case and common ΔTmin conditions.
- Table 4: source conflicts, quarantined records and effect on admissible calculations.
- Table 5: sensitivity design, input ranges, target changes and interpretation.
- Figure 1: evidence-to-decision workflow.
- Figure 2: case/source-lineage map.
- Figure 3: composite curves or utility-target comparison for eligible cases.
- Figure 4: source-version/printed-precision sensitivity, only where supported.
- Supplementary: energy-balance residuals, full parameter register, solver status and CI evidence.

Do not generate a figure merely to fill the list; omit any item whose data and derivation are not verified.

## 7. Immediate task order

1. Update the live status dashboard to this deadline and scope.
2. Build the manuscript claim-to-evidence matrix.
3. Audit the current committed numerical outputs and identify the minimum missing experiment set.
4. Freeze case eligibility and remove unvalidated model components.
5. Generate manuscript tables/figures.
6. Write methods/results first, then introduction/discussion, then abstract.
7. Perform final integrity audit.

## 8. Acceptance checklist

**Final repository checkpoint — 2026-12-20:** the assembled master contains 13,908 whitespace-separated words including 44 references; the abstract is 233 words; supplementary material is 6,624 words. These are repository word counts, not venue-specific counts. The target journal/conference is not selected.

- [x] Complete manuscript draft exists in the repository (assembled master v0.2; internal review draft).
- [ ] Every reported value is traceable to a committed output or exact source locator. Primary case tables and selected numerical outputs have been audited; a complete row-/sentence-level audit of every numerical statement, particularly in the supplement, is not complete.
- [ ] Every source is correctly classified and semantically supports every cited sentence. The 44-record BibTeX/CSV/numbered-reference register is aligned and all records have an automated author/year presence match; semantic citation review is still incomplete.
- [x] Repeated publication lineages are not counted as independent plants (Zawiya 2022/2024/2026 kept as one lineage; other shared site/research lineages are qualified in the evidence matrix).
- [x] Source-derived and project-calculated values are not presented as independent plant measurements.
- [x] Solver `NOT_SOLVED` results are not described as infeasible or optimal.
- [x] No raw Historian or independent industrial validation claim is made.
- [ ] Figures and tables have a final publication-size visual proof and confirmed regeneration from committed inputs/scripts. Seven SVGs were structurally inspected and the HTML now renders them, but print-size/grayscale and complete source-to-figure regeneration checks remain open.
- [x] Limitations and data gaps are explicit in the main manuscript and supplementary material.
- [ ] Independent internal/external technical review is complete. A qualified human reviewer has not yet been recorded.

### Delivery status

- [x] Freeze eligible cases, source lineage, exclusions and claim-to-evidence matrix.
- [x] Produce complete Methods, Results, Introduction, Discussion, limitations and Conclusions sections in the assembled draft.
- [x] Include the verified selected PTA benchmarks, sensitivity outputs, source-conflict discussion and bounded solver outcomes.
- [x] Prepare the seven-figure source set, references and data/code availability text; rebuild the HTML review preview.
- [ ] Complete the final sentence-level semantic citation and supplementary numeric-claim audit.
- [ ] Apply a named journal/conference template and verify current official author instructions.
- [ ] Complete publication-size/grayscale proof, independent human technical review and written author approvals.
- [ ] Acquire and validate raw refinery Historian data if the intended paper is to claim temporal fouling or industrial field validation; otherwise retain the current exclusion/limitation.

### Final delivery definition

A complete internal review draft has been delivered. It is not a submission-ready manuscript. The remaining items above require source-level review, a selected publication venue, human author/reviewer actions or new industrial data and cannot be self-certified by repository edits alone.

## 9. Risk statement

The three-day target is aggressive. The defensible route is a narrower, complete paper on evidence-aware refinery heat-integration assessment, not an incomplete paper claiming a fully integrated fouling-aware optimizer. If a critical result cannot be reproduced by the deadline, it is excluded or labelled unresolved rather than estimated or fabricated.

## Live checkpoint — 2026-12-20 (supersedes earlier checkpoint counts)

- Main assembled draft: 13,504 whitespace-separated words including the 42-record working bibliography; abstract: 225 words. This is an internal review draft, not submission-ready.
- Added two literature HEN benchmark cases from Xu et al. (2022), DOI 10.3390/pr10081459. Case 1 and Case 2 each pass their stated utility-target tolerances; both are cases from one paper and do not constitute independent refinery validation.
- Added independent shifted-interval implementation cross-check (3 source datasets, 7 executions, max absolute difference 0 kW) and property-based tests (9 passed in CI run 50531995317). These checks use the same published/transcribed source inputs.
- Corrected EXP-21D/EXP-21L scope: 180 total edges across above- and below-pinch regions in EXP-21D (90+90); 90 above-pinch edges in EXP-21L. These are different model scopes.
- Claim-to-evidence matrix, citation audit, current status, manuscript README and PR description synchronized to the 20 December state.
- Current HTML preview is stale and must be regenerated before use as a current manuscript artifact.
- PR #3 remains Draft / Open / Unmerged. No merge or submission has occurred.

### Remaining deadline-critical work
1. Sentence-level citation-to-source verification and exact page/table pointers for numeric claims.
2. Resolve Shiraz pagination metadata; complete NPTEL/Cornell metadata only from verifiable primary records.
3. Clean-checkout regeneration of PTA reference cases and hash comparison.
4. Final source-data/caption/grayscale/print-size audit of all seven SVG figures.
5. Regenerate standalone/current HTML from the synchronized main manuscript and supplement.
6. Independent technical review if available; otherwise disclose the single-reviewer limitation.

**Submission caution:** the announced 1 Dey 1405 deadline is imminent. No verified extension has been established; conference-template compliance and submission itself remain uncompleted.

## Citation pass checkpoint — 2026-12-20

- Added the foundational Linnhoff & Hindmarsh (1983) pinch-design reference (DOI 10.1016/0009-2509(83)80185-7) and synchronized BibTeX, CSV, citation map and numbered master references.
- Added adjacent citations for the three refinery case lineages, source-version examples, standard pinch/PTA context, REF-X/Lozano 1,240-day observation claim and Rijeka 61,170-observation/data-access claim.
- Current register: 43 unique BibTeX keys, 43 CSV records, 43 numbered references. Main manuscript: 13,591 whitespace-separated tokens including references.
- All 43 records have an author/year text match after diacritic normalization. This does not prove sentence-level source support.
- Still open: exact source page/table locators for numeric claims; semantic verification against source PDF/HTML; supplementary-material citation audit; final journal bibliography formatting.

## Live checkpoint — 2026-12-20: final integrity pass

- Recounted current master v0.2: 13,850 whitespace-separated words; abstract 233 words; supplementary material 6,576 whitespace-separated words.
- Reconciled the current bibliography: 44 BibTeX entries, 44 CSV records and 44 numbered references. A normalized author-surname/year presence check found all 44 represented in the main text; this is not semantic sentence-level citation verification.
- All seven SVG figure files in manuscript/figures/ are referenced in the current master. Visual print-size/grayscale and full regeneration checks remain open.
- Clean hosted independent PTA validation run 50552249848 completed SUCCESS. In full run 50552246499, the SCIP diagnostic job completed SUCCESS; the main test job was still IN_PROGRESS at EXP-21G during the latest poll, with no failed steps observed. Do not mark the full run complete until its final conclusion and artifacts are inspected.
- PR #3 remains Draft/Open/Unmerged. No merge or submission was performed.
- Official conference template and current submission rules remain unverified because the official conference site could not be fetched. Author approval and any external industrial data acquisition are human/external dependencies.

## Artifact review checkpoint — 2026-12-20

- Downloaded and inspected artifact 17335422098 from independent PTA run 50552249848. The independent interval implementation matched the production engine exactly (maximum absolute difference 0.0 kW) across 3 cases and 7 executions.
- The two Xu et al. (2022) literature cases passed: Case 1 differences 0.1/0.3 kW against 1.0 kW tolerance; Case 2 differences 1.2/0.0 kW against 2.0 kW tolerance. Both are from one paper and are not plant validation.
- Static SVG inspection found all seven files well-formed at a basic structural level, with text labels and no script, foreignObject or external href assets. Visual inspection remains open.


## Final editorial completion — 2026-12-20

See [MANUSCRIPT-EDITORIAL-CLOSEOUT-2026-12-20.md](MANUSCRIPT-EDITORIAL-CLOSEOUT-2026-12-20.md) for the itemized completion record. Clean PTA validation runs 50611325605 and 50611325609 supersede the earlier checkpoint run identifiers in this plan. Main manuscript Section 3.6, the current status dashboard, final integrity audit, README, HTML preview and PR #3 description are synchronized to this clean code-validation record. PR #3 remains Draft/Open/Unmerged.

