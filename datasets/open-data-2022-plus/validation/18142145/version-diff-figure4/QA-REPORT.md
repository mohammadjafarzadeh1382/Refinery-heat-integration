# Figure 4 v3/v11 workbook version-difference audit

This audit compares the preserved Zenodo v3 workbook (14059681) with v11 (18142145). Source files are unchanged.

## Large-sheet changes
- Figure 4d: v3 14055 nonempty rows; v11 356 nonempty rows; coordinate changes 20141; signature rows added 354; removed 14053.
- Figure 4g: v3 14055 nonempty rows; v11 356 nonempty rows; coordinate changes 20141; signature rows added 354; removed 14053.
- Figure 4j: v3 14055 nonempty rows; v11 356 nonempty rows; coordinate changes 20141; signature rows added 354; removed 14053.
- Figure 4m: v3 14055 nonempty rows; v11 356 nonempty rows; coordinate changes 20141; signature rows added 354; removed 14053.

## Figure 4a refinery-ID comparison
- Matched refinery IDs: 1062; v3-only IDs: 0; v11-only IDs: 0.
- Changed field counts are in FIGURE4A-CHANGED-FIELDS.csv; absolute/relative cumulative-CO2 deltas are in FIGURE4A-CUMULATIVE-CO2-CHANGE-SUMMARY.json.
- Numeric distribution comparisons for the four 14,055-to-356-row sheets are in FIGURE4-COST-VARIATION-DISTRIBUTION.csv; value overlap is in FIGURE4-VERSION-DETAILS.csv.

## Interpretation boundary
- A row-count collapse is not automatically a deletion or correction. Compare sheet headers, units, row signatures and source figure meaning before treating v3 and v11 as interchangeable.
- Preserve both versions. Do not overwrite v3 values with v11 or concatenate the two versions.
- The four large sheets must be reconciled against the paper's figures/supplementary methods before selecting a version for scenario analysis.

## Reproducibility
- Detailed per-sheet dimensions and cell changes: FIGURE4-VERSION-SHEET-SUMMARY.csv.
- First/last row samples for the four large sheets: FIGURE4-SHEET-SAMPLES.md.
- The comparison is deterministic and uses workbook cell values without recalculating formulas.
