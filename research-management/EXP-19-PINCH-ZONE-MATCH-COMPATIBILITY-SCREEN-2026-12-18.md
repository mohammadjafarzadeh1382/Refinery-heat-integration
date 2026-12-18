# EXP-19 — Pinch-zone stream-pair compatibility screening

**Date:** 2026-12-18  
**Branch:** \`feature/pta-engine-v0.1\`  
**Status:** Completed as a necessary-condition screening graph; not HEN synthesis or proof of network feasibility.

## 1. Objective

Extend EXP-18 by identifying hot/cold stream-segment pairs whose shifted-temperature ranges overlap within the same pinch zone. This creates a traceable candidate graph for the next HEN synthesis stage while preserving the distinction between a possible pair and a designed exchanger match.

## 2. Method

The input is the committed EXP-18 stream segmentation:
\`results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv\`.

For each case and zone:
- Above-pinch segment: \`[max(T_shifted,low, T_pinch), T_shifted,high]\`.
- Below-pinch segment: \`[T_shifted,low, min(T_shifted,high, T_pinch)]\`.
- A hot/cold pair is retained only when the intersection of its shifted-temperature intervals has positive width greater than 1e-9 K.
- The output records stream IDs, zone, overlap endpoints, overlap width and both CP values.

A shared shifted-temperature interval is a necessary candidate screen under the global ΔTmin shifting convention. It is not a calculated exchanger duty, not a match allocation, and not a sufficient proof of a physically feasible exchanger. The CSV deliberately labels every row \`CANDIDATE_ONLY_NOT_MATCH_ALLOCATION\`.

## 3. Results

| Case | Zone | Candidate stream pairs |
|---|---|---:|
| Zawia catalytic reformer 2026 | Above pinch | 1 |
| Zawia catalytic reformer 2026 | Below pinch | 9 |
| Zawiya CDU 2026 | Above pinch | 9 |
| Zawiya CDU 2026 | Below pinch | 10 |
| **Total** | | **29** |

The reformer above-pinch candidate is H3–C3. Its below-pinch candidates arise from the three hot stream segments (H1, H2 and the below-pinch part of H3) against the three cold segments below the pinch (C1, C2 and C4).

The CDU candidate graph contains nine above-pinch and ten below-pinch stream-pair overlaps. Streams crossing the pinch are represented as separate thermal segments in their respective zones; they remain one physical stream in the source inventory.

## 4. Artifact and reproduction

- Output: \`results/hen-screening/EXP-19-MATCH-COMPATIBILITY-CANDIDATES-2026-12-18.csv\`
- Script: \`scripts/screen_hen_match_candidates.py\`
- Input: \`results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv\`

Reproduce from repository root:

\`\`\`bash
python scripts/screen_hen_match_candidates.py
\`\`\`

The generated output contains 29 rows. It is derived only from the committed EXP-18 segmentation and does not change the canonical source stream tables or PTA results.

## 5. Limitations and next gate

This experiment does **not** establish:
- that all process heat can be allocated across the listed candidate pairs;
- that stream splitting, branch flow rates or exchanger duties have been solved;
- that terminal temperature differences remain feasible over an allocated exchanger duty;
- that a complete network avoids cross-pinch heat transfer;
- exchanger count, area, U, pressure drop, fouling allowance, operability or cost.

The next step must formulate a constrained duty-allocation problem by pinch zone. It must conserve every hot and cold segment duty, respect stream segment temperature bounds and minimum approach, allow explicit stream splitting, and report infeasibility rather than forcing a match. Only after a complete allocation passes independent checks may the result be called a candidate HEN topology. Geometry, hydraulic feasibility and economics remain separate gates.

## 6. Disposition

EXP-19 is complete for candidate-pair enumeration. The result is a screening graph for two internal-pinch refinery cases, not a feasible or optimized HEN design. The Shiraz case remains excluded from this graph because it has no internal pinch anchor under the current source-table/precision basis and requires a separate boundary-case treatment.
