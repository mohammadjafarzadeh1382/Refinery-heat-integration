# Kuwait CDU retrofit area and cost reconciliation

- Status: **PASS_WITH_SOURCE_ARITHMETIC_DISCREPANCIES_RETAINED**
- CI execution: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49961913581
- Source: Alhajri et al. (2021), Tables 3 and 4; DOI 10.1016/j.csite.2021.101030.

## Limited-modification case — Table 3

- Rows: 9
- Sum of listed row costs: USD 443,763
- Paper-reported total: USD 443,763
- Sum of listed additional-area values: 860 m²

| Record | Exchanger | New − existing area (m²) | Reported additional area (m²) | Difference (m²) |
|---|---|---:|---:|---:|
| T3-01 | E1 | 74 | 75 | 1 |
| T3-02 | E4 | 742 | 743 | 1 |

The E1 and E4 additional-area entries differ by 1 m² from subtraction of the rounded new and existing areas. The original printed values are retained.

## Extensive-modification case — Table 4

- Rows preserved in source order: 15
- Sum of listed row costs: USD 1,774,514
- Paper-reported total in section 3.5: USD 1,774,598
- Row sum minus reported total: USD −84
- Sum of listed additional-area values: 5,867 m²

The repeated E5, E7, E8 and E9 entries are preserved exactly as printed. The row-cost sum is USD 84 lower than the total stated in the text. No row or total is altered to force agreement.

## Reproducibility

Run: python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_retrofit_costs.py

Machine summary: validation/retrofit-cost-summary.json
