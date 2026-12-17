# Kaduna Refinery VDU Pinch Case — scientific suitability review

**Review date:** 17 December 2026  
**Primary source:** Bello, M. N., and Zangeri, S. A. (2021), “Pinch Analysis of Vacuum Distillation Unit of Kaduna Refinery and Petrochemical Company,” *IOSR Journal of Engineering*, 11(8), Series II, pp. 20–26.  
**Publisher PDF:** https://www.iosrjen.org/Papers/vol11_issue8/Series-2/D1108022026.pdf  
**Process boundary:** Vacuum Distillation Unit (VDU), Kaduna Refinery and Petrochemical Company, Nigeria.  
**Disposition:** ACCEPTED AS A PUBLISHED, PFD-DERIVED 8-STREAM VDU PINCH CASE; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION.

## 1. Provenance and evidence scope

The paper states that thermodynamic data were extracted from the unit process flow diagram (PFD), resulting in four hot and four cold streams. Table 1 provides supply and target temperatures, temperatures shifted for the initial `DeltaTmin = 10 °C`, heat-capacity flow rates (CP), and enthalpy changes (ΔH).

The article lists PFD, operating data, laboratory data, Aspen HYSYS and Aspen Energy Analyzer among the materials used. However, the published stream table is described as PFD-derived. The eight tabulated duties are explicitly calculated through the paper's equation:

`ΔH = Q = CP × (Tt − Ts)`

Therefore, the published ΔH values are formula-dependent and must not be interpreted as eight independent calorimetric or historian measurements.

## 2. Archived transcription and unit conversion

The source Table 1 is transcribed in:

- `streams/published-stream-table.csv` — eight original source rows plus shifted temperatures and normalized units.
- `validation/stream-duty-reconciliation.csv` — independent row-by-row arithmetic reconstruction using original, unshifted endpoints.
- `validation/validation-summary.json` — machine-readable structural, arithmetic and conversion QA.
- `validation/VALIDATION-REPORT.md` — generated human-readable validation report.
- `validation/pdm-target-reconstruction.csv` and `validation/PDM-TARGET-RECONCILIATION.md` — independent heat-cascade reconstruction against the article's source-reported PDM utility targets.

The paper's original units are million kJ/(h·°C) for CP and million kJ/h for ΔH. Conversion to kW/K and kW uses:

`1,000,000 / 3,600`

Original source values remain preserved in separate columns. The shifted temperatures at the initial 10 °C minimum approach use a 5 °C shift on each side: hot streams are shifted down by 5 °C and cold streams up by 5 °C.

## 3. Stream transcription QA

- Eight records were checked: four hot and four cold.
- Stream identifiers, source roles, unshifted endpoints and shifted temperatures are retained.
- CP×|ΔT| was independently recalculated for each row.
- The largest relative difference between recalculated CP×|ΔT| and published ΔH is 0.334129% (Hot 3).
- The sum of published hot-side stream ΔH values is 77.62 × 10⁶ kJ/h; the cold-side sum is 100.82 × 10⁶ kJ/h. These match the TDE column of Table 3.
- These checks establish transcription/arithmetic consistency only. They do not establish that the CP or estimated duties represent independent plant measurements.

## 4. Independent reconstruction of PDM utility targets

A separate shifted-temperature heat cascade was implemented using the published 4 hot / 4 cold streams. The primary reconstruction uses the CP values as printed in Table 1. A secondary sensitivity calculation uses CP = published ΔH/|ΔT| to force each stream duty to the source's rounded ΔH.

All values below are million kJ/h.

| ΔTmin | Utility | Heat-cascade using published CP | Paper-reported target | Relative difference |
|---:|---|---:|---:|---:|
| 10 °C | Hot | 41.313000 | 41.26 | 0.128454% |
| 10 °C | Cold | 18.169000 | 18.08 | 0.492257% |
| 25 °C | Hot | 49.668000 | 49.62 | 0.096735% |
| 25 °C | Cold | 26.524000 | 26.44 | 0.317700% |

The secondary duty-normalized CP sensitivity gives 41.286326 / 18.086326 at 10 °C and 49.645467 / 26.445467 at 25 °C (hot / cold). These are numerically closer to the paper-reported targets, but they are not an independent dataset because the source ΔH values are themselves calculated from the same CP and temperature endpoints.

The residuals are retained as a **source-rounding / reproduction review item**. The validator uses a 0.6% screen to flag gross reproduction mismatches; this is not a measurement-uncertainty interval, confidence interval or proof of the Aspen model's correctness. Reported targets remain source-reported, and the independently calculated values are kept distinct.

## 5. Source-reported targeting and economic results

The paper reports:

| Scenario | Minimum hot utility | Minimum cold utility |
|---|---:|---:|
| Initial ΔTmin = 10 °C | 41.26 × 10⁶ kJ/h | 18.08 × 10⁶ kJ/h |
| Optimum ΔTmin = 25 °C | 49.62 × 10⁶ kJ/h | 26.44 × 10⁶ kJ/h |

It reports the following economic figures:

- TAC at ΔTmin 10 °C: 1.690 × 10⁶ USD/year (Figure 5 / results).
- TAC at ΔTmin 25 °C: 1.662 × 10⁶ USD/year in the trade-off prose on printed page 22.
- TAC at ΔTmin 25 °C: 1.663 × 10⁶ USD/year in the abstract, evaluation text and Figure 6.
- The paper states annual savings of 27,000 USD/year. This corresponds to 1.690 − 1.663 million, whereas 1.690 − 1.662 million would imply 28,000 USD/year.

Both 1.662 and 1.663 million are preserved as conflicting source statements; this archive does not silently select one or reproduce the economic model. The utility values and TAC are literature-reported, not independently reconstructed Aspen results.

## 6. Source metadata and rights cautions

- The PDF front matter states “Received 10 August 2021; Accepted 05 August 2021”; the acceptance date precedes the received date. This is recorded as an apparent editorial metadata chronology inconsistency, not corrected by this project.
- No explicit open-data licence was identified in the paper. Cite the work and confirm reuse/redistribution permissions before publishing the transcribed table outside the research archive.
- Do not infer uncertainty bounds, compositions, measured-versus-estimated flags, exchanger tags, exchanger areas, U-values, pressure drops or network connectivity from the eight stream rows.

## 7. Research suitability

**Suitable for:**
- an additional named-refinery VDU literature case;
- pinch algorithm regression tests and composite-curve / heat-cascade exercises;
- temperature-shift convention tests at different ΔTmin values;
- CP and duty unit-conversion tests;
- source arithmetic and discrepancy tracking;
- comparison of literature-reported targets with a transparent independent implementation.

**Not suitable for:**
- raw industrial historian training or validation;
- independent measured heat-duty validation;
- fouling/coking/corrosion prediction or cleaning-event modelling;
- full exchanger-network reconstruction or exchanger-level performance analysis;
- plant-wide refinery energy benchmarking.

The case represents one published unit-level PFD-derived literature study, not a contemporaneous historian export and not a new independent measurement campaign.

## 8. Reproducibility

- Run stream and conversion QA: `python datasets/Kaduna-refinery-VDU-pinch-2021/validate_kaduna_vdu.py`
- Reconstruct PDM utility targets: `python datasets/Kaduna-refinery-VDU-pinch-2021/reconstruct_pdm_targets.py`
- Workflow: `.github/workflows/validate-kaduna-vdu.yml`
- Source Table 1 / methods: publisher PDF printed pp. 21–22.
- PDM utility / TAC results: publisher PDF printed pp. 23–25.

**Final gate:** CLOSED FOR PUBLISHED PFD-DERIVED VDU STREAM-CASE QA AND PINCH ALGORITHM REGRESSION; OPEN ONLY FOR SOURCE-ROUNDING DISCUSSION / REUSE RIGHTS REVIEW. NOT RAW HISTORIAN; NOT INDEPENDENT INDUSTRIAL DUTY VALIDATION.
