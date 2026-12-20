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



## Clean HEAD validation closeout — 2026-12-20

- Validation target: `feature/pta-engine-v0.1`, commit `d975ceb6a0759e34d2cde41ba90eabb44174bfd1`.
- Main PTA workflow [50611325605](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50611325605): **SUCCESS**. The `tests` job completed 41/41 steps; `scip_diagnostic` completed 12/12 steps. No failed steps.
- Independent validation workflow [50611325609](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50611325609): **SUCCESS**. Cross-implementation checks cover 3 case lineages and 7 executions; the maximum reported difference between production PTA and independent shifted-interval midpoint integration is 0.0 kW.
- Literature reproduction: Xu et al. (2022), Case 1 differences are 0.1 kW (QHmin) and 0.3 kW (QCmin), within 1.0 kW tolerance; Case 2 differences are 1.2 kW and 0.0 kW, within 2.0 kW tolerance. These are rounded-input literature benchmarks, not field validation.
- Main artifact [17362185671](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50611325605) was downloaded and inspected: 41 files, 17 JSON and 24 CSV. All JSON files parsed; CSV row widths were consistent. The archived PTA batch declares and contains 7 runs; maximum energy-identity residual is approximately `3.64e-12 kW`.
- **Provenance discrepancy resolved by the regenerated artifact:** the manifest now records `pta.py` Git blob SHA-1 `ff14a45d834947342eee2df22341faef9169e5d7`, which exactly matches the GitHub blob SHA at the validated HEAD. The previously observed mismatch is not present in the clean HEAD artifact. No manual hash patch was made.
- Scientific interpretation limits remain: EXP-21G/21K are `NOT_SOLVED` without incumbents; EXP-21N is an LP relaxation only (lower bound 24; 84 fractional binaries); EXP-21E is feasible below pinch but `NOT_SOLVED` above pinch. None establishes a complete CDU HEN or global infeasibility.
- Validation is computational/reproducibility and literature-benchmark validation only. Raw refinery Historian time series, temporal fouling validation, and independent field/plant validation remain unavailable. This audit must not be described as industrial field validation.
- PR #3 remains Draft/Open/Unmerged; no merge was performed.


## Final editorial closeout — 2026-12-20

This addendum supersedes the earlier open-item list where noted.

### Completed in this pass

- Updated assembled-manuscript Section 3.6 to the clean computational validation target `d975ceb6a0759e34d2cde41ba90eabb44174bfd1`, with main workflow 50611325605 and independent PTA workflow 50611325609. The tests job completed 41/41 steps and SCIP diagnostics 12/12 steps. The independent interval implementation matched over 3 case lineages and 7 executions with a maximum absolute difference of 0.0 kW.
- Inspected artifact 17362185671: 41 files, 17 JSON and 24 CSV; JSON parsing and CSV row-width checks passed; seven PTA runs were present; maximum energy-identity residual was approximately 3.64e-12 kW.
- Reconciled the current central bibliography counts: 44 BibTeX entries, 44 CSV records and 44 sequential numbered references (1–44). Every BibTeX first-author/year pair has a presence match in the main manuscript or supplement, including NPTEL's undated entry by its author label. This is not semantic sentence-by-sentence validation.
- Corrected the only explicit secondary-source citation detected without a corresponding primary bibliography record: the HEN-2 passage now cites Patil et al. (2023) as the inspected source, identifies Smaïli et al. (2002) as that paper's attribution, and discloses that the original 2002 paper was not independently inspected.
- Corrected supplementary heading duplication: S1 subheading is now S1.1; the Egyptian delayed-coker cross-publication note is S13, after the Japanese refinery lineage section S12.
- Inspected the seven SVG source files structurally. All have SVG roots, declared canvas dimensions and readable text labels; none contains a script, foreignObject or external href asset. The main and supplementary text refer to the full seven-figure set.

### Remaining limitations (not tasks that can be honestly self-certified)

1. **Target-specific format:** no target journal/conference has been selected in the repository. Without a named venue and its current official author instructions, font, margins, reference style, abstract/word limits, file structure and submission checks cannot be completed or truthfully marked compliant.
2. **Visual proofing:** structural SVG inspection is complete, but this pass did not establish rendered print-size legibility, grayscale contrast, font substitution or final two-column journal sizing. These require a visual proof in the intended page layout.
3. **Independent scientific review:** no external domain expert's review is recorded. An AI-authored self-audit is not a substitute for an independent reviewer.
4. **Author approval:** co-author order, affiliations, corresponding-author details, conflicts/funding declarations and written approval must be confirmed by the authors.
5. **Industrial validation:** raw refinery Historian series, verified tag dictionary, operating-mode metadata, maintenance/cleaning events and an independent time-based holdout remain unavailable. This cannot be completed by editing the manuscript. No raw-data, temporal-fouling or field-validation claim is permitted.

### Final disposition

The computational engine and its declared literature benchmarks have passed their recorded automated checks. The manuscript is a complete internal draft with aligned references and an updated reproducibility record. It is **not submission-ready** until venue-specific formatting, visual proofing, independent human review and author approvals are complete. No PR merge or submission was performed.


## Post-rebuild count and HTML correction — 2026-12-20

The final editorial changes increased the assembled master to 13,908 whitespace-separated words and supplementary material to 6,624 words; the abstract remains 233 words. These supersede the 13,850 / 6,576 counts in the initial audit table above. The refreshed HTML now displays all seven SVGs through relative paths under `manuscript/figures/`, with no CDN or runtime script. It is not a single-file bundle and must remain beside the figures folder.

See [MANUSCRIPT-EDITORIAL-CLOSEOUT-2026-12-20.md](MANUSCRIPT-EDITORIAL-CLOSEOUT-2026-12-20.md) for the final disposition and non-self-certifiable gates.
