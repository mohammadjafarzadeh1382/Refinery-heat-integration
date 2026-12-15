# 10SP1 — Source review and engineering QA

**Dataset ID:** HEN-BENCH-10SP1  
**Review date:** 2026-12-16  
**Repository snapshot reviewed:** `a758f1159a7f596134467692eb460d5a25b8ad8c`  
**Classification:** published academic HEN benchmark; transcribed source data; not a refinery historian dataset.

## 1. Identity and provenance

- Original reference: T. K. Pho and L. Lapidus (1973), “Topics in computer-aided design: Part II. Synthesis of optimal heat exchanger networks by tree searching algorithms,” *AIChE Journal*, 19(6), 1182–1189. DOI: https://doi.org/10.1002/aic.690190615
- The original paper introduces tree-search synthesis of optimal heat-exchanger networks and uses sample problems.
- The detailed numerical table archived here was checked against Daniel Declercq, “Heat exchanger network design based on physical principles and heuristics — Case 17: A new benchmark for the 10SP1 literature case,” PinchCo PDF, Table 17.1, page 1: https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf
- PinchCo benchmark download index: https://pinchco.org/en/pinch-analyse/downloads.aspx

The PinchCo report explicitly identifies the case as the Pho–Lapidus 1973 10SP1 example and describes five hot process streams, five cold process streams, and one cold utility. The values in the CSV are a transcription of Table 17.1. The original Pho–Lapidus article is the lineage reference; the accessible detailed numerical transcription is the PinchCo report.

## 2. Contents and schema

| Record group | Count | Meaning |
|---|---:|---|
| Hot process streams | 5 | H1–H5 |
| Cold process streams | 5 | C1–C5 |
| Cold utility | 1 | CU1 / cooling |
| Total records | 11 | 10 process streams + 1 utility |

The source reports supply and target temperatures (°C), heat duty (kW), and the overall heat-transfer parameter (U f = 1.704\;\mathrm{kW\,m^{-2}\,K^{-1}}). It also reports cooling utility cost of 18.12 EUR/(kW·year) and exchanger cost (145.63 A^{0.60}) EUR/year.

### Derived field

The source table does not provide a separate heat-capacity-flow column. The `derived_mCp_kW_per_K` field is calculated as:

`mCp = Q / |T_target - T_supply|`

The calculated values reproduce the stream mCp values in the source benchmark to the precision shown. These values must remain labelled as derived, not as independently measured quantities.

## 3. Numerical QA

### Duty closure

- Sum of hot process duties: **8,028.36 kW**
- Sum of cold process duties: **6,149.40 kW**
- Reported cooling utility duty: **1,878.96 kW**
- Cold process duty plus cooling utility: **8,028.36 kW**
- Arithmetic residual: **0.00 kW**
- Relative residual: **0.000000%**

This is an arithmetic closure check on the published benchmark table. It is not an independent plant energy-balance validation because the stream duties and derived mCp values come from the same published benchmark specification.

### Stream-level mCp reconstruction

All ten process-stream values reconstructed from Q/|ΔT| match the source values to the reported two decimal places:

| Stream | Reconstructed mCp (kW/K) |
|---|---:|
| H1 | 8.79 |
| H2 | 10.55 |
| H3 | 12.56 |
| H4 | 14.77 |
| H5 | 17.73 |
| C1 | 17.28 |
| C2 | 13.90 |
| C3 | 8.44 |
| C4 | 7.62 |
| C5 | 6.08 |

The cooling utility mCp is 42.703636 kW/K when calculated from its reported duty and 38→82°C temperature interval. It is kept separate from process streams.

## 4. Engineering interpretation

The benchmark is suitable for:
- unit and regression testing of stream-data ingestion;
- heat-cascade and Pinch targeting implementation;
- composite-curve and grand-composite-curve checks;
- HEN synthesis and match-structure comparison;
- area/cost objective-function regression, provided the same U, utility-price and cost assumptions are used;
- reproducibility comparisons against published 10SP1 solutions.

It is not suitable as:
- evidence of real refinery operating performance;
- a time-series fouling training dataset;
- independent validation of a refinery historian model;
- proof of industrial energy savings.

It contains no timestamp, plant/site identity, operating mode, measured flow, measured pressure, composition, fouling resistance, cleaning event, exchanger tag, or historian provenance.

## 5. Known assumptions and cautions

1. Preserve the source temperatures, duties, and U·f values exactly; do not silently replace them with values from other 10SP1 formulations.
2. Keep the cooling utility as a separate utility record, not as a sixth cold process stream.
3. mCp is derived from published Q and temperature endpoints. Do not count Q and derived mCp as independent observations in reconciliation or model validation.
4. The cost basis is source-specific. Do not mix the EUR cost assumptions in the PinchCo transcription with alternative cost functions or utility prices from other 10SP1 papers.
5. The benchmark is a literature test case, not an independently documented industrial refinery dataset.
6. No source binary is currently mirrored in this folder; the source URL and exact table location are recorded above.

## 6. Acceptance status

| Criterion | Status |
|---|---|
| Source identity and DOI recorded | PASS |
| Numerical source table identified | PASS |
| 5 hot + 5 cold + 1 cold utility structure checked | PASS |
| Source values transcribed to CSV | PASS |
| mCp reconstruction checked | PASS |
| Aggregate duty arithmetic closure | PASS |
| Independent measured-data validation | NOT APPLICABLE |
| Raw historian / fouling suitability | NOT SUITABLE |
| Source PDF mirrored in repository | OPEN |
| Independent re-transcription by second reviewer | OPEN |

**Dataset disposition:** ACCEPTED for HEN benchmark software tests, subject to the limitations above. Not accepted as industrial validation or fouling time-series evidence.
