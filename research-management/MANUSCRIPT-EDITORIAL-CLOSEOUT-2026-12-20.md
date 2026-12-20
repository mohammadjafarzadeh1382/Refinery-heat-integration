# Manuscript editorial closeout — 2026-12-20

**Repository:** `mohammadjafarzadeh1382/Refinery-heat-integration`  
**Branch:** `feature/pta-engine-v0.1`  
**PR:** #3 — Draft / Open / Unmerged  
**Purpose:** record the completed repository-level editorial work and distinguish it from venue-, author-, reviewer- and industrial-data-dependent gates.

## 1. Current manuscript inventory

| Item | Current state |
|---|---:|
| Main assembled manuscript | 13,908 whitespace-separated words |
| Abstract | 233 words |
| Supplementary material | 6,624 whitespace-separated words |
| Central BibTeX register | 44 entries |
| Reference CSV | 44 data records |
| Numbered references | 44, continuous from 1 to 44 |
| SVG figure sources | 7 |
| HTML preview | Rebuilt from current Markdown; 7 relative SVG image references; no CDN/runtime script |

Word counts are whitespace-token counts and are not journal-specific word counts. The HTML preview must remain beside the `figures/` directory to resolve its relative image paths.

## 2. Computational verification record

The clean code-validation target is `d975ceb6a0759e34d2cde41ba90eabb44174bfd1`.

- Main PTA workflow [50611325605](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50611325605): SUCCESS; `tests` job completed 41/41 steps and `scip_diagnostic` completed 12/12 steps.
- Independent PTA workflow [50611325609](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50611325609): SUCCESS; 3 published case lineages and 7 executions; maximum absolute difference 0.0 kW versus the independently implemented shifted-interval midpoint calculation.
- Xu et al. (2022), Case 1: QHmin/QCmin differences 0.1/0.3 kW, within a 1.0 kW tolerance.
- Xu et al. (2022), Case 2: QHmin/QCmin differences 1.2/0.0 kW, within a 2.0 kW tolerance.
- Artifact [17362185671](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50611325605): 41 files (17 JSON, 24 CSV); all JSON parsed; CSV row widths consistent; seven PTA runs; maximum energy-identity residual approximately 3.64e-12 kW.
- The artifact manifest's `pta.py` Git blob SHA-1 matches the file blob at the validated code commit.

The code-validation target is earlier than the branch's subsequent documentation-only commits. No later code-engine changes are recorded. These checks establish software/computational consistency and agreement with literature benchmark calculations on published inputs; they do not establish independent sensor, plant or field validation. The two Xu cases belong to one publication and are not independent refinery validations.

## 3. Citation and bibliography closeout

- The central register is aligned at 44 BibTeX entries, 44 CSV records and 44 continuous numbered references.
- An automated first-author/year presence scan found all registered entries represented somewhere in the main manuscript or supplement. This is a presence check only, not sentence-level semantic verification.
- Existing source locator records identify the primary page/table locations for the Shiraz, Zawia reformer and Zawiya CDU numerical inputs.
- The HEN-2 sentence was corrected to cite Patil et al. (2023) as the inspected secondary source. The passage now says that Patil et al. attribute the ten-exchanger HEN-2 to Smaïli et al. (2002), and explicitly states that the original 2002 paper was not independently inspected. This avoids implying direct primary-source verification. The publisher preview supports the ten-exchanger description and attribution: https://www.sciencedirect.com/science/article/abs/pii/S0263876223006676.
- Sources that were only abstract-/indexed-section-reviewed remain so in `references.csv`; no full-text review is claimed where the record does not support it.
- Supplementary headings were corrected: the duplicate S1 subheading is now S1.1; Japanese refinery lineage remains S12; Egyptian delayed-coker publication comparison is S13.

The remaining semantic audit should focus on every supplementary numerical statement and any claim drawn from abstract-/preview-only sources. The register alignment is not equivalent to a full independent literature review.

## 4. Figure and HTML review

The seven SVG sources were structurally inspected for an SVG root, canvas dimensions and visible text labels. No script, `foreignObject` or external linked asset was found in the SVG source files. All seven figure sources are referenced by the manuscript.

The HTML preview has been regenerated from the current Markdown sources. It renders all seven SVGs using repository-relative paths under `manuscript/figures/`, and uses no CDN, remote Markdown renderer or runtime script. It is not a single-file portable package: the adjacent `figures/` directory must be preserved.

A browser-rendered proof at intended print size, grayscale contrast review, font substitution check and journal-column sizing review are not established by source inspection and remain open.

## 5. Remaining non-self-certifiable gates

1. **Venue-specific formatting:** no journal or conference has been selected in the repository. Its current official template, citation style, abstract/word limits, figure specifications and submission checklist therefore cannot be applied yet.
2. **Independent human review:** no qualified external domain-expert review is recorded. An AI-authored self-audit is not a substitute.
3. **Author approval:** author order, affiliations, corresponding-author details, funding/conflict declarations and written approval from all contributors require confirmation by the authors.
4. **Industrial validation:** raw refinery Historian time series, verified tag dictionary, operating-mode metadata, maintenance/cleaning events and an independent chronological holdout remain unavailable. This cannot be completed by editing the manuscript. Temporal fouling and field-validation claims remain excluded.

## 6. Scientific claim boundary

- EXP-21G/21K: `NOT_SOLVED`, no incumbent; not infeasible.
- EXP-21N: LP relaxation only; lower bound 24 with 84 fractional binaries; not an integer-feasible network.
- EXP-21E: feasible below pinch in its restricted subproblem; above-pinch case remains `NOT_SOLVED`.
- No complete CDU HEN, global infeasibility, optimal industrial design, raw-Historian fouling prediction or independent field validation is claimed.

## 7. Final disposition

**Completed in this closeout:** updated reproducibility narrative; bibliography register reconciliation; automated citation-presence scan; targeted secondary-source correction; supplementary numbering correction; structural review of seven SVG files; refreshed HTML preview; updated README, status/audit records and PR description.

**Still open:** venue selection and official formatting; rendered visual proofing at publication size/grayscale; independent human technical review; author/co-author approvals; raw industrial data acquisition and independent field/time-series validation.

The article is a complete internal review draft, **not submission-ready**. PR #3 remains Draft / Open / Unmerged. No merge or submission was performed.
