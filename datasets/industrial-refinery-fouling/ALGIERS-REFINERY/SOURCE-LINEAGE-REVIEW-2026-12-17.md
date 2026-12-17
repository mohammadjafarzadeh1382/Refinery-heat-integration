# Algiers refinery fouling evidence-family and lineage audit — 2026-12-17

## Audit disposition

**Source review complete for five linked publications; raw historian not acquired; no independent model validation.** The five publications do not represent five independent datasets or refineries. The evidence separates into three equipment/time clusters:

1. Earlier E101 batteries CBA and FED, discussed in the 2014 and 2016 papers. The refinery and author group are related, but exact row-level overlap and full observation windows remain unresolved.
2. E102 battery, discussed in 2022. This is a different exchanger battery in the same refinery and must not be merged into the E101 series.
3. E101 CBA 2019 campaign, described by two 2025 papers. Both identify E101 CBA, three counter-current shell-and-tube exchangers in series, and 14 March–17 December 2019 (290 days). Exact row-level identity, filtering and transformations are unavailable; treat the papers as one likely overlapping campaign, not two independent datasets.

No timestamped row-level historian file has been reconstructed or fabricated. This repository stores source-level evidence and review results only.

## Source-by-source evidence

### 1. Harche, Absi and Mouheb (2014)

R. Harche, R. Absi and A. Mouheb, “Study of the fouling deposit in the heat exchangers of Algiers refinery,” International Journal of Industrial Chemistry 5, Article 16 (24 May 2014). DOI: https://doi.org/10.1007/s40090-014-0016-6.

The paper discusses E101 CBA and E101 FED. It reports increasing fouling resistance/deposit accumulation over time, fluctuations associated with flow instability, and asymptotic resistance values of approximately 3 and 2 m²·°C/kW for the respective cells. Deposit material is also examined chemically and microscopically. These are published observations and calculated resistance values, not a released raw historian export.

### 2. Harche, Mouheb and Absi (2016)

R. Harche, A. Mouheb and R. Absi, “The fouling in the tubular heat exchanger of Algiers refinery,” Heat and Mass Transfer 52(5), 947–956. DOI: https://doi.org/10.1007/s00231-015-1609-0.

The article describes inlet/outlet temperatures and mass-flow measurements, clean/fouled overall heat-transfer coefficients, and fouling resistance calculated from those coefficients. It discusses two exchanger cells and time-dependent fouling trends. The same refinery and author group connect it to the 2014 evidence, but exact reuse of the same rows, tags or time window is not established.

### 3. Harche and Mouheb (2022)

R. Harche and A. Mouheb, “The fouling in the crude distillation preheat train of Algerian refinery,” Acta Periodica Technologica, Issue 53 (2022), 272–284. DOI: https://doi.org/10.2298/APT2253272H.

This study explicitly concerns the E102 exchanger battery. Fouling resistance is calculated with the Kern method and pressure-drop evolution is considered. The authors report disagreement between gauge readings and a theoretical pressure-drop expression, discussing measurement uncertainty, unstable operating conditions and an assumed constant internal tube diameter as possible explanations. Preserve gauge and theoretical values as distinct evidence; do not silently select one.

### 4. Kouidri et al. (2025), Eng — cascaded forward and recurrent models

I. Kouidri et al., “Artificial Intelligence-Based Techniques for Fouling Resistance Estimation of Shell and Tube Heat Exchanger: Cascaded Forward and Recurrent Models,” Eng 6(5), 85 (2025). DOI: https://doi.org/10.3390/eng6050085.

The article reports E101 CBA data over 290 days from 14 March to 17 December 2019, with three shell-and-tube exchangers in series and six process inputs (four temperatures and two mass-flow variables). It describes a 70%/15%/15% training/test/validation split and reports CFN MSE 1.54×10⁻⁸ and regression R=0.99914. These are publication-reported metrics, not independently reproduced results. The inspected method does not establish a chronological holdout or show that validation/verification observations are independent future data. The article states that the full dataset is available upon request to the first author.

### 5. Kouidri et al. (2025), Advances in Mechanical Engineering — response-surface optimization

I. Kouidri et al., “Optimizing heat exchanger efficiency: Predictive modeling to minimize fouling in crude oil refining,” Advances in Mechanical Engineering 17(5) (first published online 29 May 2025). DOI: https://doi.org/10.1177/16878132251344071.

The article identifies the same Algiers E101 CBA asset, three shells in series and the same 290-day period. It reports response-surface results R²=0.9615 and predicted R²=0.9561. Its statement that supporting data are available within the article does not establish that the full timestamped 290-day historian export is openly downloadable as a machine-readable file.

## Critical cross-publication discrepancies

### A. Flow ranges do not agree

| Variable | Eng 2025 reported range | SAGE 2025 reported range |
|---|---:|---:|
| Crude-oil mass flow | 111.6–439.2 kg/s | 23.50–92.72 kg/s |
| Head-reflux mass flow | 127.73–499 kg/s | 23.22–91.42 kg/s |

The ranges cannot be reconciled by assuming a single common conversion factor for both streams. They may reflect different tags, bases, data subsets, scaling or reporting errors. Until original tags and native units are confirmed, neither range should be silently converted or merged.

### B. Reciprocal-U unit basis appears inconsistent

The SAGE paper writes RFC = 1/Us − 1/Up. Its table reports overall heat-transfer coefficient U in kW/(m²·°C), and its heat-duty basis uses mass flow in kg/s with heat capacity in kJ/(kg·°C), yielding kJ/s = kW. On that stated basis, reciprocal U has units m²·°C/kW. However, the paper labels the RFC distribution and target in m²·°C/W. This is an apparent factor-of-1,000 unit-basis inconsistency unless an undocumented conversion was applied.

The printed distribution bins and target are retained as printed. No ×1,000 conversion, rescaling, relabelling or target correction is applied. Design fouling factors in the equipment table are separate inputs and must not be confused with the reported RFC distribution.

### C. Target provenance and validation split remain insufficiently specified

Thermal fouling resistance is generally calculated from clean/fouled overall heat-transfer coefficients; it is not a direct sensor channel. The row-wise target construction, U reference, area basis, LMTD correction factor, Cp source, timestamps, quality flags and cleaning resets must be verified before modelling. A nominal random 70/15/15 split is not evidence of future-time generalization. A chronological, locked holdout and independent reviewer are required for an industrial validation claim.

## Cross-paper lineage table

| Publication cluster | Site / asset | Period | Evidence class | Raw series in repository | Independence disposition |
|---|---|---|---|---|---|
| Harche et al. 2014 | Algiers / E101 CBA and E101 FED | Full row calendar not confirmed | Industrial observations; calculated Rf; deposit samples | No | Related early E101 family; exact overlap unresolved |
| Harche et al. 2016 | Algiers / two exchanger cells | Exact overlap unresolved | Temperature/flow measurements; calculated U and Rf | No | Same refinery and author group; no independent plant claim |
| Harche & Mouheb 2022 | Algiers / E102 | Full raw period not established | Kern-derived Rf and pressure-drop evidence | No | Separate battery in same refinery |
| Kouidri et al. 2025, Eng | Algiers / E101 CBA, three shells | 2019-03-14 to 2019-12-17 | Industrial time-series described; CFN/RN outputs and calculated target | No | Same likely 2019 campaign as SAGE paper |
| Kouidri et al. 2025, SAGE | Algiers / E101 CBA, three shells | 2019-03-14 to 2019-12-17 | Same reported campaign; response-surface analysis | No | Same likely campaign; not a second independent dataset |

## Required author/data-owner clarification

1. Obtain the anonymized row-level 2019 time series, original timestamps/time zone, sampling interval, row count and missing-value codes.
2. Obtain original historian tag names and mapping to the four temperature and two mass-flow variables, including native units, scale factors, calibration/accuracy and preprocessing history.
3. Confirm whether both 2025 papers use the same historian export. If not, document distinct row ranges, filtering, aggregation, resampling, unit conversion and target versions.
4. Obtain exact per-row target construction for Rf/RFC/Rd, including Us, Up, Q, area basis, correction factor F, LMTD, Cp and units.
5. Clarify why the two papers report different crude and head-reflux mass-flow ranges.
6. Clarify reciprocal-U unit basis and whether any conversion to m²·°C/W was applied.
7. Obtain exact train/test/validation indices, chronological ordering and identity of any independent verification set.
8. Obtain maintenance, cleaning, overhaul and shutdown events, plus cleaning method and exchanger scope.
9. Obtain sensor uncertainty, calibration history and data-quality flags.
10. Obtain written research-use and redistribution terms for any raw or transformed historian data.

## Acquisition and acceptance status

- Request specification: requests/13_ALGIERS_E101_CBA_2019_DATA_AND_UNIT_CLARIFICATION.md.
- Status: DRAFT / NOT SENT. No author, refinery, publisher or data owner was contacted by this workflow.
- No raw historian file, licence or permission was received.
- Acceptance gate: source review complete for five linked publications; lineage partly resolved; raw data not acquired; flow-range and RFC unit discrepancies open; not eligible for independent industrial model validation.

## Primary sources

- https://doi.org/10.1007/s40090-014-0016-6
- https://doi.org/10.1007/s00231-015-1609-0
- https://doi.org/10.2298/APT2253272H
- https://doi.org/10.3390/eng6050085
- https://doi.org/10.1177/16878132251344071

## 2026-12-17 primary-source re-check — new internal discrepancies

A comparative review is stored in `literature/ALGIERS-BRAZIL-FOULING-CROSSCASE-AUDIT-2026-12-17.md`.

New findings in the SAGE 2025 paper (DOI 10.1177/16878132251344071):
- Its Table 2 MFC range is 23.50–46.09 kg/s, while the Table 3 narrative gives 23.50–92.72 kg/s.
- Its Table 2 MFH range is 38.98–80.10 kg/s, while the Table 3 narrative gives 23.22–91.42 kg/s.
- The process narrative mentions E102 CBA as an additional downstream exchanger, while the experimental procedure and named study cell are E101 CBA. This is a measurement-boundary clarification request, not proof that E102 observations were included.
- The previously recorded cross-paper flow-range discrepancy between Eng 2025 and SAGE 2025 remains open.
- No ranges, units or equipment labels have been silently corrected. No conversion or data merge is authorized.

Acceptance remains source-review complete; raw historian not acquired; no independent temporal validation.
