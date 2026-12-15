# 10SP1 — source review and engineering QA

**Dataset ID:** `HEN-BENCH-10SP1`  
**Review date:** 2026-12-16  
**Classification:** published academic HEN benchmark; source-transcribed data with derived mCp; not an industrial refinery historian dataset.  
**Disposition:** ACCEPTED AND CLOSED for deterministic Pinch/HEN benchmark and regression use, subject to the limitations recorded below.

## 1. Identity and provenance

- Original lineage: T. K. Pho and L. Lapidus (1973), “Topics in computer-aided design: Part II. Synthesis of optimal heat exchanger networks by tree searching algorithms,” *AIChE Journal*, 19(6), 1182–1189. DOI: https://doi.org/10.1002/aic.690190615.
- Detailed numeric source: Daniel Declercq, “Heat exchanger network design based on physical principles and heuristics — Case 17: A new benchmark for the 10SP1 literature case,” PinchCo PDF, Table 17.1, PDF page 1: https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf.
- Published network reference: same PDF, Case 1, Figure 17.4, PDF page 5.
- The PinchCo report explicitly identifies the case as the Pho–Lapidus 1973 10SP1 example: five hot process streams, five cold process streams and one cold utility.

The CSV transcription records the detailed Table 17.1 values; the original Pho–Lapidus paper is the historical lineage reference. The accessible detailed table used for the numerical transcription is the PinchCo report.

## 2. Dataset contents and schema

| Record group | Count | Meaning |
|---|---:|---|
| Hot process streams | 5 | H1–H5 |
| Cold process streams | 5 | C1–C5 |
| Cold utility | 1 | CU1 / cooling |
| Total records | 11 | 10 process streams + 1 utility |

The source reports supply and target temperatures (°C), heat duty (kW), and (U f = 1.704 mathrm{kW,m^{-2},K^{-1}}). It also reports cooling utility price of 18.12 EUR/(kW·year) and exchanger cost (145.63 A^{0.60}) EUR/year.

### Derived field

The source table does not provide an independent heat-capacity-flow measurement. The archived `derived_mCp_kW_per_K` field is calculated as:

`mCp = Q / |T_target - T_supply|`

The process-stream results reproduce the values printed in Figure 17.4 to two decimal places. They must remain labelled as derived and must not be treated as independent measurements in data reconciliation or model validation. The cooling utility mCp is also calculated, not measured.

## 3. Source transcription review

A second-pass visual transcription was made directly from the rendered Table 17.1 source page and compared field-by-field with `10sp1-source-transcription.csv`.

- All 11 records and their classes match the stated source structure.
- All 44 numeric table cells (11 records × supply temperature, target temperature, duty and U·f) match exactly.
- The stream identifiers, hot/cold classification, cooling utility separation and printed precision are preserved.
- The second pass is a machine/visual check by the current reviewer, **not an independent second-person human review**. This distinction is explicitly recorded in `SOURCE-RECHECK.md`.

**Source transcription result: PASS.**

## 4. Numerical and structural QA

### Duty arithmetic

- Sum of hot process duties: **8,028.36 kW**
- Sum of cold process duties: **6,149.40 kW**
- Cooling utility duty: **1,878.96 kW**
- Cold process + cooling utility: **8,028.36 kW**
- Arithmetic residual: **0.00 kW**
- Relative arithmetic residual: **0.000000%**

This is an arithmetic closure check on the published benchmark table. It is not an independent measured plant energy balance because the stream data all originate from the same published benchmark specification.

### Stream-level mCp reconstruction

All ten process-stream values and the cooling utility value are recalculated as (Q/|Delta T|) and compared with the archived derived values at the stored precision. The process values are also consistent with the mCp values printed in Figure 17.4.

### Structural checks

The CI validator checks exact stream IDs, record classes, duplicate IDs, positive duties and temperature intervals, hot/cold temperature directions, constant U·f, source provenance fields, derived-field status, energy-audit values, reference network IDs and network duty allocations.

## 5. Published HEN reference-result audit

The published Case 1 network in Figure 17.4 was transcribed to `reference-case1-exchangers.csv` and independently recalculated.

- 8 process-to-process exchangers (A1–A8).
- 2 cooling exchangers (Cool4 and Cool5).
- 10 exchanger units in total.
- Every hot-stream duty and every cold-process-stream duty is reconstructed exactly from the exchanger matches.
- Process exchanger duties sum to 6,149.40 kW; cooling duties sum to 1,878.96 kW; all exchanger duties sum to 8,028.36 kW.

| Metric | Recalculated | Published Figure 17.4 | Difference |
|---|---:|---:|---:|
| Total exchanger area | 242.25 m² | 242.24 m² | +0.01 m² |
| Annualized capital cost | 9,269.50 EUR/y | 9,269 EUR/y | +0.50 EUR/y |
| Cooling utility energy cost | 34,046.76 EUR/y | 34,047 EUR/y | −0.24 EUR/y |
| Total annual cost | 43,316.25 EUR/y | 43,316 EUR/y | +0.25 EUR/y |

The individual exchanger areas in the PDF are printed to two decimal places; their displayed sum is 242.25 m², while the figure's total is 242.24 m². The 0.01 m² difference is within the stated rounding tolerance. The cost calculations use the source's formula and displayed rounded areas; each cost difference is less than 1 EUR/year.

This is a numerical reproduction of the published network's duty, area and cost arithmetic. It does **not** rerun the PinchCo synthesis heuristic, provide an independent global-optimality proof, or constitute an industrial validation.

## 6. Reuse and licence handling

The source PDF is publicly reachable, but public accessibility alone does not grant redistribution rights. No explicit open-data licence or PDF redistribution permission was identified in the reviewed source material. The PDF has therefore **not** been mirrored in the repository. The repository retains attributed numeric transcription, calculations and source links.

The current handling decision is restricted to the private research repository. Any public release, commercial redistribution, or inclusion of the PDF in supplementary files requires a separate rights/permission assessment. See `REUSE-AND-LICENCE-REVIEW.md` and the repository's `LICENSE-DATA.md`.

## 7. Continuous integration evidence

Dedicated workflow: `.github/workflows/validate-10sp1.yml`

Latest successful validation run on the dataset package:
- Run ID: `49671126468`
- Commit tested: `4e4cf8e8432437e1bcf1cc167dd052da52e8e403`
- Result: **success**
- Run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49671126468
- Archived log artifact ID: `16941171827`

The run executed on Python 3.12 and passed:
1. 11 source records and the 5 + 5 + 1 classification.
2. All 44 numeric Table 17.1 values.
3. All derived mCp calculations at stored precision.
4. Aggregate duty arithmetic.
5. The 10-unit network inventory and per-stream duty reconstruction.
6. Area and cost comparisons within the declared rounding tolerances.

The workflow is triggered by changes under `datasets/10SP1/**` and can also be started manually. It does not modify source values.

## 8. Acceptance decision

| Criterion | Status |
|---|---|
| Source identity, DOI and table location recorded | PASS |
| Numerical source table identified and transcribed | PASS |
| 5 hot + 5 cold + 1 cooling utility structure checked | PASS |
| Second-pass visual source comparison | PASS |
| Independent second-person review | NOT OBTAINED; disclosed, non-blocking for benchmark progression |
| mCp calculation and provenance | PASS; derived, not independent |
| Aggregate duty arithmetic | PASS; not plant validation |
| Figure 17.4 network duty reproduction | PASS |
| Figure 17.4 area/cost reproduction | PASS within display-rounding tolerance |
| Dedicated CI on the package | PASS |
| Source PDF redistribution permission | NOT ESTABLISHED; PDF not mirrored |
| Raw historian/fouling suitability | NOT SUITABLE |

**Final disposition:** ACCEPTED FOR HEN BENCHMARK SOFTWARE TESTS AND REGRESSION; DATASET 10SP1 CLOSED.

Do not use this dataset as refinery operating data, fouling time series, independent industrial validation, or evidence of real energy savings. The lack of a human second-person review and unestablished source-PDF redistribution rights remain explicit limitations but do not prevent moving on to the next dataset under the current private-repository workflow.
