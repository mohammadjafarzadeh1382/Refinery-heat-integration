# QA report — Kaduna VDU pinch case (2021)

**Audit date:** 2026-12-17  
**Scope:** eight published PFD-derived stream rows, unit conversion and heat-cascade reconstruction; no raw Historian.

## Structural and arithmetic checks
- Eight streams: four hot and four cold.
- Source CP × absolute unshifted temperature interval reproduces the eight published enthalpy changes with maximum relative residual 0.334129%.
- Aggregate hot and cold source enthalpy-change sums reproduce Table 3 TDE values: 77.62 and 100.82 × 10⁶ kJ/h.
- Conversion from million kJ/h and million kJ/(h·K) to kW and kW/K is documented separately; source values remain preserved.
- Shifted temperatures correspond to ΔTmin=10°C and are not used in the original stream-duty check.
- The separate heat-cascade reconstruction is close to, but not identical to, the paper's PDM utility targets. Residuals are retained in the reconciliation report.

## Source discrepancies and limitations
- Duties are defined by the paper as CP × ΔT and are therefore formula-derived, not independent duty measurements.
- TAC at ΔTmin=25°C differs between trade-off prose (1.662 × 10⁶ USD/y) and abstract/results/Figure 6 (1.663 × 10⁶ USD/y).
- No historian tags, timestamps, uncertainty, full compositions, exchanger connectivity, fouling resistance or cleaning events are published.
- No explicit open redistribution licence was identified.

## Disposition
**ACCEPTED** for published VDU pinch-target reproduction, unit-conversion and algorithm regression, with source discrepancies disclosed.  
**NOT ACCEPTED** as independent measured-duty validation or raw refinery historian data.
