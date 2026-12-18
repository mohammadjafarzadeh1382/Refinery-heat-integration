# EXP-16 — Pinch locations, heat-cascade and composite-curve coordinate audit

**Date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Scope:** independent reconstruction of pinch locations, heat-cascade interval coordinates and separate hot/cold composite-curve coordinates for the seven archived PTA executions.

## 1. Purpose and review method

EXP-16 checks the temperature-location interpretation of the PTA results rather than only their utility targets. The audit reconstructs shifted stream endpoints from the archived CSV inputs, independently forms the sorted temperature intervals, calculates active hot/cold heat-capacity flow rates, and integrates interval net enthalpy. It then identifies internal zeroes of the adjusted cascade and checks whether both shifted composite curves are present at each candidate location.

The composite-curve coordinate file records hot and cold curves separately. Each curve has its own zero-enthalpy origin at its own temperature extreme. **The two curves are not horizontally aligned in this file**; therefore the CSV is suitable for plotting and shape/endpoint checks but must not be used by itself to read QHmin or QCmin from a combined composite-curve overlay.

## 2. Pinch locations

The independent reconstruction identified no internal pinch for Shiraz. It identified one internal zero-cascade pinch location for each of the five Zawia reformer ΔTmin runs and one for the Zawiya CDU case.

| Case | ΔTmin (°C) | Shifted pinch (°C) | Hot actual (°C) | Cold actual (°C) | Endpoint contact |
|---|---:|---:|---:|---:|---|
| Shiraz distillation 2016 | 22.3 | — | — | — | No internal zero-cascade pinch |
| Zawia reformer 2026 | 10 | 205.0 | 210.0 | 200.0 | Cold stream C3 supply endpoint |
| Zawia reformer 2026 | 15 | 207.5 | 215.0 | 200.0 | Cold stream C3 supply endpoint |
| Zawia reformer 2026 | 20 | 210.0 | 220.0 | 200.0 | Cold stream C3 supply endpoint |
| Zawia reformer 2026 | 25 | 212.5 | 225.0 | 200.0 | Cold stream C3 supply endpoint |
| Zawia reformer 2026 | 30 | 215.0 | 230.0 | 200.0 | Cold stream C3 supply endpoint |
| Zawiya CDU 2026 | 20 | 116.0 | 126.0 | 106.0 | Hot stream H-6 supply endpoint |

For every reported pinch pair, hot actual temperature minus cold actual temperature equals the declared ΔTmin. This is a shifted-temperature identity, not a measured plant temperature approach. In the reformer runs the cold composite begins at the pinch temperature (C3 supply = 200 °C before shifting); in the CDU run the hot composite begins at the pinch temperature (H-6 supply = 126 °C before shifting). The endpoint contact is physically relevant to the mathematical composite-curve boundary, but the result remains conditional on the source stream table and constant-CP assumptions.

No pinch zone was identified in any of the seven executions. The Shiraz adjusted cascade starts at zero at its upper terminal boundary and ends at approximately 0.273 kW; its upper terminal zero is not an internal pinch under the repository's stated convention.

## 3. Heat-cascade verification

The independent interval-overlap reconstruction reproduced all 81 interval rows across the seven runs. It matched the stored interval heat increments and adjusted cascade boundary values within floating-point arithmetic; the maximum absolute difference from the archived interval records was 1.364e-12 kW. The maximum independent energy-identity residual was 3.638e-12 kW.

The minimum adjusted cascade was zero within numerical precision in all cases. For Zawia reformer, the internal adjusted-cascade zero occurs at the shifted temperature shown in the pinch table; for the CDU it occurs at 116 °C shifted temperature. These locations coincide with the corresponding reported pinch points in the archived JSON. No internal pinch is inferred from a terminal zero alone.

## 4. Composite-curve coordinate audit

Separate hot and cold composite-curve coordinates were reconstructed from the source CP and shifted-temperature ranges. The coordinate file records each curve's cumulative enthalpy as a function of shifted temperature, using an independent zero origin for each curve. The integrated curve totals match the hot and cold process-duty sums for each case within numerical precision.

The coordinate dataset intentionally does not horizontally align the two curves. A combined composite-curve figure would require an explicitly declared horizontal translation and a separate check that the resulting hot/cold approach and utility gaps correspond to the PTA targets. No combined overlay or graphical utility-gap claim is made in this experiment.

## 5. Existing figure review

The two existing Zawia reformer sensitivity figures were checked against the seven-run summary:
- Figure 1 plots QHmin and QCmin for ΔTmin = 10, 15, 20, 25 and 30 °C; the five plotted coordinates agree with the archived summary at displayed precision.
- Figure 2 plots maximum heat recovery for the same five runs; the five plotted coordinates agree with the archived summary at displayed precision.

Both figures use truncated vertical axes rather than zero-based axes (Figure 1: 3,500–4,700 kW; Figure 2: 3,900–4,600 kW). This makes the visual slope more prominent. The axes are numerically labeled, but the final journal versions should state that the axes are truncated in the caption or use an alternative presentation with explicit value labels. Neither figure is a composite curve or a heat-cascade diagram.

## 6. Findings and limitations

**Finding:** no discrepancy was found between the independently reconstructed pinch locations, the stored pinch-point lists, the interval heat-cascade data, and the two existing sensitivity figures. The separate composite-curve coordinate data reproduce the source-derived hot/cold curve totals.

**Limitations:**
1. This is a computational cross-check, not an independent second-person review.
2. The curves are based on published stream-table transcriptions and constant CP; no raw Historian series or measured temperature profiles are used.
3. The composite-curve coordinate file keeps independent enthalpy origins; it is not a horizontally aligned composite-curve pair.
4. Pinch temperatures are mathematical targets derived from shifted source stream endpoints, not observed exchanger operating temperatures.
5. The analysis does not determine exchanger matches, area, capital cost, network topology, fouling behaviour or cleaning policy.
6. Shiraz's absence of an internal pinch under this transcription does not prove that the physical process has no pinch; the case remains sensitive to source precision and exchanger-side inconsistencies.

**Disposition:** EXP-16 completed for independent pinch and heat-cascade reconstruction and separate composite-curve coordinate generation. No change to PTA code or canonical input data was required. PR #3 remains Draft and unmerged.


## 7. Post-write artifact verification

All three generated CSV files and this report were fetched back from the target branch. The heat-cascade file contains 81 interval rows; the composite-curve coordinate file contains 90 points. For each of the 14 separately stored hot/cold curves (seven executions × two curve types), the final cumulative enthalpy matches the corresponding total hot or cold process duty to floating-point precision. The maximum absolute coordinate discrepancy when mapping Figures 1 and 2 back to the five-row summary was less than 0.0003 SVG pixels; the figure polylines therefore reproduce the archived numerical values at their rendered coordinate precision. The two figures' truncated y-axis ranges are as stated in Section 5.
