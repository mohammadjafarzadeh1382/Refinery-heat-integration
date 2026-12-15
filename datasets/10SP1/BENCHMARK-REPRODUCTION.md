# 10SP1 — published HEN network result audit

**Review date:** 2026-12-16  
**Reference case:** PinchCo Case 17, Case 1, Figure 17.4 (PDF page 5)  
**Source PDF:** https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf

## Scope

This audit independently recalculates the reported heat duties, exchanger area total and annual cost breakdown for the published Case 1 network in Figure 17.4. It does **not** rerun PinchCo's network-synthesis heuristic or claim to independently prove optimality. The exchanger matches, duties and displayed areas are transcribed from the published network figure; the arithmetic and cost calculations are recomputed by the repository validator.

## Network transcription

The machine-readable network is in `reference-case1-exchangers.csv`: eight process-to-process exchangers (A1–A8) and two cooling exchangers (Cool4 and Cool5), ten units in total.

### Recomputed duties

| Check | Recomputed kW | Published stream duty kW | Residual kW |
|---|---:|---:|---:|
| Eight process matches / cold process total | 6,149.40 | 6,149.40 | 0.00 |
| Two cooling matches / cooling utility total | 1,878.96 | 1,878.96 | 0.00 |
| All ten exchangers / hot process total | 8,028.36 | 8,028.36 | 0.00 |

The validator also checks the heat duty allocated to every individual hot and cold stream, not just the aggregate.

### Area and cost comparison

| Metric | Recalculated from Figure 17.4 | Published Figure 17.4 | Difference |
|---|---:|---:|---:|
| Total displayed exchanger area | 242.25 m² | 242.24 m² | +0.01 m² |
| Annualized capital cost | 9,269.50 EUR/y | 9,269 EUR/y | +0.50 EUR/y |
| Cooling utility energy cost | 34,046.76 EUR/y | 34,047 EUR/y | −0.24 EUR/y |
| Total annual cost | 43,316.25 EUR/y | 43,316 EUR/y | +0.25 EUR/y |

Published cost figures are shown in the source figure in thousand EUR/year and converted here to EUR/year. The recomputation uses the source assumptions:

- Capital cost for each exchanger: (145.63 A^{0.60}) EUR/year.
- Cooling utility price: 18.12 EUR/(kW·year).
- Cooling duty: 1,878.96 kW.
- The ten individual exchanger areas are printed to two decimal places. Their displayed sum is 242.25 m², while the figure reports 242.24 m² for the total. The 0.01 m² difference is consistent with the sum of rounded component values; the unrounded design areas are not provided in the figure.
- The capital-cost comparison uses the displayed, rounded areas. The less-than-1-EUR/y difference is therefore not evidence of an inconsistency in the source result.

## Acceptance

- Network size (10 units): PASS.
- Per-stream hot- and cold-side duty reconstruction: PASS.
- Process, cooling and total duty reconstruction: PASS.
- Area total: PASS within 0.02 m² display-rounding tolerance.
- Annualized capital, energy and total cost: PASS within 1 EUR/year using displayed two-decimal areas.
- Independent re-synthesis / global optimality proof: NOT PERFORMED; outside this data-package audit.

**Conclusion:** the Case 1 published network in Figure 17.4 is numerically reproducible from the archived stream table and the source's printed exchanger matches, duties, areas and cost assumptions to the stated display precision. This is a reproduction of published result arithmetic, not an independent HEN optimizer run or industrial validation.
