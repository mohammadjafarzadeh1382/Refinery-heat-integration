# EXP-18 — Pinch-based HEN feasibility screen and stream segmentation

**Date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** Completed as a preliminary thermal-feasibility screen; no exchanger network synthesized.

## 1. Objective

Determine whether the two EXP-17 internal-pinch cases can proceed to a pinch-based heat-exchanger-network (HEN) synthesis stage without violating the first-order energy balances and aggregate heat-capacity-flow constraints. This screen segments streams at the shifted pinch and evaluates the above-/below-pinch duties and aggregate CP inequalities.

## 2. Method

For each stream, shifted bounds use hot (T^*=T-\Delta T_{min}/2) and cold (T^*=T+\Delta T_{min}/2). The stream duty is split at the shifted pinch (T_p^*):
[
Q_{above}=CP\,\max(0,T^*_{high}-\max(T^*_{low},T_p^*)),
]
[
Q_{below}=CP\,\max(0,\min(T^*_{high},T_p^*)-T^*_{low}).
]
A stream crossing the pinch is represented as two thermal segments with the same CP, not as two independent physical streams.

The aggregate necessary CP screens are:
- above pinch: (sum CP_{hot}\leq\sum CP_{cold});
- below pinch: (sum CP_{hot}\geq\sum CP_{cold}).

These aggregate inequalities are preliminary feasibility checks. They do not prove that every individual stream can be matched without stream splitting, nor do they identify an optimal exchanger network.

## 3. Results

| Case | Zone | Hot CP (kW/K) | Cold CP (kW/K) | CP margin (kW/K) | Net utility reconstructed (kW) |
|---|---|---:|---:|---:|---:|
| Zawia reformer | Above pinch | 19.4621 | 40.7565 | Cold − hot = 21.2944 | QHmin = 4,450.035 |
| Zawia reformer | Below pinch | 47.3849 | 38.2361 | Hot − cold = 9.1488 | QCmin = 3,932.7767 |
| Zawiya CDU | Above pinch | 266.899 | 439.689 | Cold − hot = 172.790 | QHmin = 23,457.156 |
| Zawiya CDU | Below pinch | 401.364 | 223.223 | Hot − cold = 178.141 | QCmin = 10,882.814 |

The reconstructed utility balances are:
- Above pinch: cold process demand minus hot process supply equals QHmin.
- Below pinch: hot process supply minus cold process demand equals QCmin.

All four aggregate CP inequalities have the expected sign. The stream-level segmentation is archived in the EXP-18 CSV.

## 4. What this establishes

1. The published stream tables admit a consistent above-/below-pinch energy partition at the selected ΔTmin values.
2. The above-/below-pinch duty differences independently recover the same PTA utility targets used in EXP-17.
3. Aggregate CP constraints do not flag an immediate pinch-rule contradiction in either case.

## 5. What this does not establish

- No individual exchanger matches, stream splits, exchanger count, area, pressure drop, metallurgy, fouling allowance, control strategy or capital/operating cost has been designed.
- Aggregate CP inequalities are not sufficient proof of a feasible detailed match topology.
- The stream tables are steady-state published data, not raw timestamped plant Historian records.
- The analysis assumes constant CP and does not model phase changes or variable thermophysical properties.
- The source lineage limitations for Zawiya CDU remain unchanged.

## 6. Next design gate

Before a candidate HEN is called feasible, perform interval-by-interval match allocation above and below the pinch, explicitly allow stream splitting where required, close every exchanger duty and terminal temperature, and verify that no process match transfers heat across the pinch. Any utility placement must obey the pinch rules. Network area and economics require additional property, film-coefficient, fouling, pressure and utility-cost inputs that are not present in the current tables.

## 7. Conclusion

EXP-18 passes the aggregate pinch-feasibility screen for the two selected cases. It is a gate to detailed HEN synthesis, not a HEN design result.
