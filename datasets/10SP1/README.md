# 10SP1 heat-exchanger-network benchmark

**Dataset ID:** `HEN-BENCH-10SP1`  
**Classification:** academic heat-exchanger-network benchmark; source-transcribed data with derived heat-capacity flow rates.  
**Disposition:** accepted for deterministic Pinch/HEN software tests and regression tests; not an industrial historian dataset.

## Source lineage

- Original reference: Pho, T. K. and Lapidus, L. (1973), “Topics in computer-aided design: Part II. Synthesis of optimal heat exchanger networks by tree searching algorithms,” *AIChE Journal*, 19(6), 1182–1189. https://doi.org/10.1002/aic.690190615
- Detailed numerical transcription checked against: Daniel Declercq, “Heat exchanger network design based on physical principles and heuristics — Case 17: A new benchmark for the 10SP1 literature case,” PinchCo, Table 17.1, PDF page 1. https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf
- Published reference network audited: PinchCo Case 1, Figure 17.4, PDF page 5.
- Benchmark index: https://pinchco.org/en/pinch-analyse/downloads.aspx

## Archived files

| File | Purpose |
|---|---|
| `10sp1-source-transcription.csv` | 5 hot + 5 cold process streams and 1 separate cooling-utility record |
| `energy-balance-audit.csv` | Machine-readable aggregate duty arithmetic check |
| `reference-case1-exchangers.csv` | 8 process exchangers + 2 cooling exchangers from published Figure 17.4 |
| `SOURCE-RECHECK.md` | Second-pass, field-by-field visual check of Table 17.1 |
| `BENCHMARK-REPRODUCTION.md` | Recalculation of duties, area and annual cost for the published Case 1 network |
| `REUSE-AND-LICENCE-REVIEW.md` | Conservative source reuse and PDF non-redistribution decision |
| `QA-REPORT.md` | Integrated source, data, engineering, CI and acceptance report |
| `validate_10sp1.py` | Standard-library validator for source table, balance audit and published network |
| `.github/workflows/validate-10sp1.yml` | Dedicated GitHub Actions QA workflow |

## Dataset structure

- 5 hot process streams (H1–H5)
- 5 cold process streams (C1–C5)
- 1 cold utility (CU1)
- 11 total records, of which 10 are process streams
- Temperature: °C
- Heat duty: kW
- Reported overall heat-transfer parameter: (U f = 1.704 mathrm{kW,m^{-2},K^{-1}})
- Cooling utility price: 18.12 EUR/(kW·year)
- Exchanger annualized cost expression: (145.63 A^{0.60} mathrm{EUR/year})

The source table does not publish mCp as an independent measured variable. The CSV includes a derived mCp value calculated as (Q/|T_t-T_s|), explicitly labelled as derived.

## QA and published-result audit

- Hot process duty: 8,028.36 kW
- Cold process duty: 6,149.40 kW
- Cooling utility duty: 1,878.96 kW
- Arithmetic residual: 0.00 kW
- All 44 numeric cells in Table 17.1 were checked against the source page.
- The 10 exchanger duties in Figure 17.4 reconstruct each individual hot/cold stream duty exactly.
- The displayed exchanger areas sum to 242.25 m² versus 242.24 m² reported in the figure; the 0.01 m² difference is attributed to the component areas being printed to two decimals.
- Recomputed annualized capital, energy and total costs differ from the displayed published figures by less than 1 EUR/year using the rounded component areas.

The arithmetic closure is not an independent measured plant energy balance. The network audit reproduces published result arithmetic; it does not rerun the source's synthesis heuristic or prove global optimality.

## Research use

Use this case for deterministic unit and regression testing of:
- stream parsing and sign conventions;
- heat-duty and stream-level balance checks;
- heat-cascade / Pinch targeting and composite-curve implementations;
- HEN network representation and published-network regression;
- area and annual-cost calculations under the exact source assumptions.

Do not use it as refinery historian data, a fouling time series, independent industrial validation, or proof of industrial energy savings. It has no plant identity, timestamps, measured flow/pressure, composition, fouling resistance or cleaning records.

## Source and redistribution constraint

The source PDF is not mirrored in this repository because an explicit redistribution licence was not identified. The attributed numerical transcription and calculations remain stored with source links. See `REUSE-AND-LICENCE-REVIEW.md` before any public release or redistribution.
