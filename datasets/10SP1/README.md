# 10SP1 heat-exchanger-network benchmark

**Dataset ID:** `HEN-BENCH-10SP1`  
**Classification:** academic heat-exchanger-network benchmark; source-transcribed data with derived heat-capacity flow rates.  
**Disposition:** accepted for Pinch/HEN implementation tests; not an industrial historian dataset.

## Source lineage

- Original reference: Pho, T. K. and Lapidus, L. (1973), “Topics in computer-aided design: Part II. Synthesis of optimal heat exchanger networks by tree searching algorithms,” *AIChE Journal*, 19(6), 1182–1189. https://doi.org/10.1002/aic.690190615
- Detailed numerical transcription checked against: Daniel Declercq, “Heat exchanger network design based on physical principles and heuristics — Case 17: A new benchmark for the 10SP1 literature case,” PinchCo, Table 17.1, page 1. https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf
- Benchmark index: https://pinchco.org/en/pinch-analyse/downloads.aspx

## Archived files

| File | Purpose |
|---|---|
| `10sp1-source-transcription.csv` | 5 hot + 5 cold process streams and 1 separate cooling-utility record |
| `energy-balance-audit.csv` | Machine-readable aggregate duty closure |
| `QA-REPORT.md` | Source, provenance, engineering interpretation, limitations and acceptance decision |

## Dataset structure

- 5 hot process streams (H1–H5)
- 5 cold process streams (C1–C5)
- 1 cold utility (CU1)
- 11 total records, of which 10 are process streams
- Temperature: °C
- Heat duty: kW
- Reported overall heat-transfer parameter: (U f = 1.704\;\mathrm{kW\,m^{-2}\,K^{-1}})
- Cooling utility price: 18.12 EUR/(kW·year)
- Exchanger annualized cost expression: (145.63 A^{0.60}\;\mathrm{EUR/year})

The source does not publish mCp as a separate independent measurement in Table 17.1. The CSV includes a derived mCp value calculated as (Q/|\Delta T|), with its derived status made explicit.

## QA summary

- Hot process duty: 8,028.36 kW
- Cold process duty: 6,149.40 kW
- Cooling utility duty: 1,878.96 kW
- Cold process + cooling utility: 8,028.36 kW
- Aggregate arithmetic residual: 0.00 kW
- All ten process-stream mCp values reconstruct to the source values at two decimal places.

This closure is an internal arithmetic consistency check of the published benchmark, not an independent measured plant energy balance.

## Research use

Use this case for deterministic unit tests and regression tests of:
- stream parsing and sign conventions;
- heat cascade / Pinch targeting;
- composite curves;
- HEN synthesis and network topology;
- area and annual-cost calculations under the exact source assumptions.

Do not use it as refinery historian data, fouling time series, or independent industrial validation. It has no site identity, timestamps, measured flow/pressure, composition, fouling resistance or cleaning records.

See [QA-REPORT.md](QA-REPORT.md) for the full review and acceptance criteria.
