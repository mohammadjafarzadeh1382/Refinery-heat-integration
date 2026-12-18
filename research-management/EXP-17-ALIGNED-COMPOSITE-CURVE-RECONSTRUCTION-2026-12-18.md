# EXP-17 — Horizontally aligned composite-curve reconstruction and utility-gap verification

**Date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** Completed computational reconstruction for two internal-pinch cases; not a second-person review or plant validation.

## 1. Research question

Can the hot and cold composite curves be independently reconstructed from the archived stream tables, translated horizontally using a documented pinch anchor, and shown to recover the PTA minimum utility targets at the two endpoint overhangs?

## 2. Method and coordinate convention

For each stream, construct shifted temperatures using the PTA convention:
- hot: (T^*=T-\Delta T_{min}/2);
- cold: (T^*=T+\Delta T_{min}/2).

For each curve separately, define cumulative enthalpy from its own lowest shifted-temperature endpoint:
[
H_r(T^*)=\sum_{i\in r} CP_i\,\max\{0,\min(T^*,T_{i,hi}^*)-T_{i,lo}^*\},\quad r\in\{h,c\}.
]
This produces a monotone piecewise-linear T–H composite curve. It is not the independent-zero convention used for the EXP-16 export: the horizontal origins are subsequently reconciled by an explicit translation.

The heat-cascade identity at an internal pinch (T_p^*) gives:
[
H_h(T_p^*)-H_c(T_p^*)=Q_{C,min}.
]
Therefore translate the cold curve rightward by (Q_{C,min}):
[
H_{c,aligned}(T^*)=H_c(T^*)+Q_{C,min}.
]
The two curves then meet at the pinch. At the lower endpoint the horizontal overhang is (Q_{C,min}); at the upper endpoint it is (Q_{H,min}), because
[
H_{c,total}+Q_{C,min}-H_{h,total}=Q_{H,min}.
]
These endpoint overhangs are utility targets, not exchanger duties or a designed heat-exchanger network. The temperature axis remains shifted; actual hot/cold pinch temperatures differ by ΔTmin.

This convention follows the standard T–H composite-curve construction and horizontal translation used to identify energy targets. See the Canadian *Pinch Analysis: The Basics* guide and the EU energy-efficiency BREF discussion of composite-curve endpoint overhangs:
- https://natural-resources.canada.ca/sites/nrcan/files/canmetenergy/pdf/fichier.php/codectec/En/2009-052/2009-052_PM-FAC_404-DEPLOI_e.pdf
- https://emis.vito.be/sites/emis/files/pages/migrated/BREF_Energy%20Efficiency.pdf

## 3. Cases and results

| Case | ΔTmin (°C) | QHmin (kW) | QCmin (kW) | Shifted pinch (°C) | Hot/cold total duty (kW) |
|---|---:|---:|---:|---:|---:|
| Zawia reformer 2026 | 25 | 4,450.035 | 3,932.7767 | 212.5 | 8,110.2436 / 8,627.5019 |
| Zawiya CDU 2026 | 20 | 23,457.156 | 10,882.814 | 116 | 58,683.205 / 71,257.547 |

### 3.1 Pinch-coordinate check

- Zawia reformer: (H_h(T_p^*)=6,650.5861) kW; (H_c(T_p^*)=2,717.8094) kW. Their difference is 3,932.7767 kW, equal to (Q_{C,min}). After translation, both pinch coordinates are 6,650.5861 kW.
- Zawiya CDU: (H_h(T_p^*)=28,599.493) kW; (H_c(T_p^*)=17,716.679) kW. Their difference is 10,882.814 kW, equal to (Q_{C,min}). After translation, both pinch coordinates are 28,599.493 kW.

### 3.2 Endpoint utility-gap check

- Zawia reformer: lower gap = 3,932.7767 kW; upper gap = 4,450.035 kW.
- Zawiya CDU: lower gap = 10,882.814 kW; upper gap = 23,457.156 kW.

The aligned-coordinate CSV records both unshifted and translated enthalpy coordinates. The summary CSV records the two endpoint gaps and their residuals against the PTA targets. The two gap residuals are zero at the displayed computational precision.

## 4. Shiraz boundary case

Shiraz has no internal pinch under the repository's reporting rule. Its cascade zero at the upper terminal boundary is not an internal pinch and cannot serve as the same two-sided pinch alignment anchor. Its QHmin = 0 and QCmin ≈ 0.273 kW are also sensitive to the small hot/cold total-duty difference. EXP-17 therefore does not manufacture an internal pinch or present a misleading pinch-aligned Shiraz plot. It remains a separate no-internal-pinch boundary case for a later dedicated endpoint treatment.

## 5. Artifacts

- `results/composite-curves/EXP-17-ALIGNED-COMPOSITE-CURVE-COORDINATES-2026-12-18.csv`
- `results/composite-curves/EXP-17-ALIGNED-COMPOSITE-CURVE-SUMMARY-2026-12-18.csv`
- `manuscript/figures/FIGURE-6-ZAWIA-REFORMER-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg`
- `manuscript/figures/FIGURE-7-ZAWIYA-CDU-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg`

## 6. Interpretation and limits

1. This is a second computational representation of the same archived stream inputs and PTA target results; it is not independent source-data validation.
2. Constant heat-capacity-flow-rate sensible-heat streams are assumed. Variable heat capacity, phase change, latent heat and pressure/composition-dependent enthalpy are outside scope.
3. The figures visualize energy targeting only. They do not specify exchanger matches, areas, pressure drops, metallurgy, fouling, controllability, operability or capital cost.
4. The two Zawiya CDU publication versions are one data lineage, not independent plant replications.
5. The work does not close the missing raw timestamped Historian and maintenance-event data gap.
6. Shiraz is intentionally excluded from the internal-pinch aligned figure set because its terminal zero is not an internal pinch.

## 7. Conclusion

For both selected internal-pinch cases, the independently reconstructed cumulative enthalpy coordinates satisfy the pinch translation identity and reproduce (Q_{H,min}) and (Q_{C,min}) as the upper and lower endpoint overhangs. EXP-17 closes the aligned-composite-curve numerical check for these two cases, subject to the source-table and constant-CP limitations above.
