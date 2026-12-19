# Final integrity audit — 2026-12-20

Repository: mohammadjafarzadeh1382/Refinery-heat-integration
Branch: feature/pta-engine-v0.1
Commit checked: 9f79142aec919b1877b675bf06b9be87c909cbcd

## Verified in this pass

| Item | Result | Interpretation |
|---|---:|---|
| Main manuscript | 13,850 words | Whitespace-separated count, including numbered references |
| Abstract | 233 words | Must be checked against official conference limit |
| Supplementary material | 6,576 words | Whitespace-separated count |
| BibTeX | 44 entries | Matches current bibliography count |
| References CSV | 44 data rows | Matches BibTeX |
| Numbered references | 44 | Matches BibTeX and CSV |
| Citation presence check | 44/44 | Normalized surname/year presence only; not semantic source verification |
| SVG figures | 7/7 referenced | Does not establish visual quality or regeneration |

## Clean-run status

- Independent PTA validation run 50552249848: SUCCESS, including compilation, cross-implementation tests, validation report, two literature benchmark reports and artifact upload.
- Full PTA run 50552246499: IN_PROGRESS at the latest poll. The main test job had reached EXP-21G and showed no failed steps. SCIP diagnostic job: SUCCESS, including analytical toy-network check, EXP-21L classification/residual checks and artifact upload.
- Full PTA run must not be described as PASS until the job finishes and the uploaded outputs are inspected.

## Remaining technical and editorial gates

1. Inspect all full-run artifacts and machine-readable outputs; reconcile numerical values and solver classifications against manuscript text.
2. Complete semantic citation-to-claim review and record exact source page/table locators for every material numerical claim.
3. Visually inspect all seven SVGs at intended print dimensions and grayscale; regenerate any stale or inconsistent figure from committed inputs/scripts.
4. Regenerate the standalone HTML from the current master and supplement; ensure no CDN dependency or stale embedded text.
5. Confirm author names, order, affiliations and written approval with every contributor.
6. Obtain the official conference template, word/abstract limits, file format and submission rules directly from the organizer. The official site was not accessible during this pass; do not infer a template or deadline extension.
7. Raw refinery Historian data, verified tags, maintenance/cleaning events and independent field validation remain unavailable. Keep temporal fouling prediction and field-validation claims out of the paper.

## Scientific decision

Retain the evidence-aware steady-state PTA/reproducibility scope. Keep EXP-21L classified as NOT_SOLVED where no incumbent was found; do not call it infeasible or optimal. Do not claim a complete CDU HEN design, temporal fouling validation, or independent industrial validation.

PR #3 remains Draft/Open/Unmerged. No merge or submission was performed.

## Artifact inspection completed — independent PTA run

Artifact ZIP 17335422098 from run 50552249848 was downloaded and inspected. It contains four machine-readable files: independent crosscheck JSON/CSV and two external HEN benchmark JSON reports.

- Independent shifted-interval implementation: 3 case lineages and 7 executions; all seven comparisons against the production PTA engine have maximum absolute difference **0.0 kW**. Input SHA-256 values are recorded per case in the artifact.
- Xu et al. (2022), Case 1: QHmin difference 0.1 kW and QCmin difference 0.3 kW; acceptance tolerance 1.0 kW; **PASS**.
- Xu et al. (2022), Case 2: QHmin difference 1.2 kW and QCmin difference 0.0 kW; acceptance tolerance 2.0 kW; **PASS**.
- Both Xu cases are from the same publication and use displayed rounded stream-table values; they are numerical benchmarks, not independent refinery validation.
- SVG static-structure check: all seven files have an SVG root and closing tag, text labels, no script, no foreignObject, and no href-linked external asset. This does not replace visual inspection at print size/grayscale.

