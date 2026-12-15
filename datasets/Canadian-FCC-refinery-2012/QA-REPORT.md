# Canadian FCC refinery case - QA report

**Review date:** 2026-12-16  
**Dataset ID:** CANADIAN-FCC-REFINERY-2012  
**Disposition:** ACCEPTED FOR PUBLISHED INDUSTRIAL FCC CASE-STUDY AND CROSS-PINCH REFERENCE; NOT RAW HISTORIAN; NOT FULL INDEPENDENT PINCH REPRODUCTION.

## Inventory
- 15 Table 1 equipment-service records.
- 4 Table 2 utility records represented as 5 temperature/enthalpy segments because steam has a sensible and latent segment.
- 4 Table 3 DeltaTmin classes.
- 6 Table 4 target rows including hot/cold aggregate totals.
- 15 Table 5 cross-pinch equipment rows.
- 3 selected retrofit outcome records.

## Numerical checks
| Check | Result | Interpretation |
|---|---:|---|
| Table 1 service duty sum | 115.11 MW | Sum of all listed service rows, not a net process balance |
| Process-to-process duty sum | 28.83 MW | E1A, E1B, E5, E7 |
| E1A + E1B | 22.74 MW | Split feed branches retained |
| Steam generation duty from Table 1 | 18.43 MW vs Table 4 18.4 | +0.03 MW rounding residual |
| Air cooling duty from Table 1 | 19.99 MW vs Table 4 20.0 | -0.01 MW rounding residual |
| Cooling water duty from Table 1 | 27.52 MW vs Table 4 27.5 | +0.02 MW rounding residual |
| Total cold utility duty | 65.94 MW vs Table 4 65.9 | +0.04 MW rounding residual |
| Fired heater duty | 20.34 MW vs Table 4 20.3 | +0.04 MW rounding residual |
| Table 5 process-pinch sum | 9.20 MW vs 9.2 | Exact at displayed precision |
| Table 5 steam-pinch sum | 9.22 MW vs 9.2 | +0.02 MW rounded row residual |
| Table 5 air-pinch sum | 21.36 MW vs 21.3 | +0.06 MW rounded row residual |
| Cooling-water Table 4 scope | 21.2 MW by endpoints vs 21.3 source | +0.1 MW displayed-value discrepancy |
| Cold demand total scope | 9.2 MW vs 9.3 sum of utility scopes | 0.1 MW rounding/source discrepancy |

## Economic reproduction
Using the reported 9.2 MW furnace target reduction, 8,400 h/y, 85% furnace efficiency and CAD 5/GJ fuel cost gives CAD 1,636,517.65/y, compared with the source-reported CAD 1,641,000/y (-0.273%). Using the Table 2 marginal rate of CAD 178,000 per MW-year gives CAD 1,637,600/y (-0.207%). The source also gives a 96% on-stream factor; 96% of 8,760 hours is 8,409.6 hours versus the rounded 8,400 hours. These small differences are preserved as review items rather than corrected.

## Retrofit result
The two selected projects contribute 5.64 MW (Project 1) and 0.91 MW (Project 2), totalling 6.55 MW; annual savings sum to CAD 1.077 million/y. This is lower than the theoretical 9.2 MW furnace target reduction. Project 1 reports CAD 1.8 million capital and 1.9-year payback; Project 2 reports CAD 120,000 capital and less than one year payback.

## Source inconsistencies
E11 service name, E6 cooling-side label and the Project 2 E1/E2 reference conflict are recorded in source-label-conflicts.csv. The publisher's source wording is retained. Table values are not silently edited.

## Acceptance boundaries
- Published table transcription: PASS with disclosed rounding/source-label reviews.
- Arithmetic aggregation of utilities and pinch contributions: PASS with small REVIEW residuals.
- Full independent Pinch targeting/composite-curve reproduction: NOT POSSIBLE from published data alone because mCp, flow and key thermophysical properties are absent.
- Raw historian/time-series validation: NOT AVAILABLE.
- Fouling/cleaning, U, area, pressure-drop and thermal-property validation: NOT AVAILABLE.

## Continuous integration
A dedicated deterministic validator checks all archived source-table records, assumptions, Table 4 targets, Table 5 contributions, retrofit outcomes and the documented aggregate arithmetic. The CI job reports rounding/source conflicts as REVIEW and does not rewrite or infer source values. CI success confirms internal reproducibility of the archived transcription and checks; it does not establish independent plant validation.


## Verified CI execution
- Run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183
- Result: SUCCESS; job FCC source-table and energy-target QA completed successfully.
- Tested commit: 1524373066f5e9de0e7d451c43875927dc08292f
- Archived log artifact: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183/artifacts/16944232382 (ID 16944232382)
- The CI validates exact source-table records and derived reconciliation files. The source discrepancies listed above remain REVIEW; a passing CI does not imply raw historian access or independent industrial validation.
