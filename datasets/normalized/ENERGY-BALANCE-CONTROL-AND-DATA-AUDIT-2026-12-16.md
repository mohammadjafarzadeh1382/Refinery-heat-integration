# Energy-balance control and data-quality audit

**Repository:** Japharzadeh/Refinery-heat-integration  
**Audit update:** 2026-12-16  
**Scope:** Existing normalized stream table and row-level energy-balance audit. This report does not claim independent plant-historian validation.

## 1. Control equations
For sensible-heat streams with approximately constant heat-capacity flow:

Q_calc = CP × |T_supply − T_target|

epsilon_Q (%) = 100 × |Q_calc − Q_source| / |Q_source|

Hot and cold streams are checked using the absolute temperature interval. The canonical signed-duty convention is retained separately (hot negative, cold positive). A temperature interval in °C has the same numerical magnitude as K. This check is not applicable to isothermal phase change, latent-heat-only rows, or incompatible system boundaries.

## 2. Evidence classes and thresholds
- Direct arithmetic check: Q, CP and both endpoints are independently reported in the source. This checks internal table consistency, not independent plant validation.
- Derived/non-independent: Q or CP is calculated from the other values, or the source defines Q by CP·DeltaT. Excluded from direct-validation counts.
- Excluded/not checkable: phase change, missing CP, ambiguous units, or non-comparable duty boundary.
- Screening thresholds: <=0.1% rounding-level pass; >0.1% and <=1% review; >1% major discrepancy. These are transcription-screening thresholds, not measurement uncertainty limits.

## 3. Audit inventory
The existing row-level audit contains 180 rows: 137 direct arithmetic-check rows, 42 derived/non-independent rows, 0 phase-change exclusions, and 1 missing/other prerequisite. Direct checks are published table/benchmark consistency checks, not historian-data validation.

| Row-level status | Count |
|---|---:|
| PASS_ROUNDING | 134 |
| REVIEW_SMALL_MISMATCH | 2 |
| FAIL_MAJOR_MISMATCH | 1 |
| NOT_INDEPENDENTLY_CHECKABLE | 18 |
| NOT_CHECKABLE_SOURCE_CP_MISSING | 1 |
| NOT_INDEPENDENT_DERIVED_DUTY | 7 |
| NOT_INDEPENDENT_DERIVED_Q | 17 |

## 4. High-priority findings

### PINCHCO Case 23 — Bandar Imam aromatics
All 16 rows are mathematically checkable from source-reported Q, CP and endpoints. Three cold streams need source review:

| Stream | Published Q (kW) | CP·DeltaT (kW) | Relative difference | Assessment |
|---|---:|---:|---:|---|
| C4 | 54,642.5 | 54,706.63 | 0.11736% | Review source precision/transcription |
| C8 | 12,857.5 | 12,808.64 | 0.38001% | Review source table |
| C10 | 4,594.3 | 3,995.0 | 13.04442% | Major source inconsistency; quarantine from validated results |

Source values are preserved; no value was silently overwritten. C10 must not be used as a validated stream until clarified.

### Zawiya CDU 2022 and later versions
The 2022 table has material mismatches for C-1 (about 11.63%) and C-2 (about 4.42%). The paper says Q is calculated from CP and endpoints, so these are source-table inconsistencies in derived values, not failures of independent measured-duty validation. Later 2024/2026 publications for the same CDU contain CP·DeltaT-consistent values. Preserve each publication version separately; do not merge or average without an author-confirmed crosswalk.

### Kaduna VDU 2021 — corrected audit
A column-mapping defect was identified in the earlier reconciliation: shifted temperatures for the paper's initial DeltaTmin targeting had been read as CP/enthalpy values. The source table's original values were intact; the two QA CSVs have been corrected to use original source CP and unshifted supply/target temperatures.

| Stream | Source CP (million kJ/(h·K)) | Source DeltaH (million kJ/h) | CP·DeltaT (million kJ/h) | Difference |
|---|---:|---:|---:|---:|
| Cold 1 | 32.84 | 45.97 | 45.976000 | 0.0131% |
| Cold 2 | 0.323 | 45.97 | 45.866000 | 0.2262% |
| Cold 3 | 0.261 | 4.44 | 4.437000 | 0.0676% |
| Cold 4 | 0.278 | 4.44 | 4.448000 | 0.1802% |
| Hot 1 | 0.258 | 34.62 | 34.572000 | 0.1386% |
| Hot 2 | 0.35 | 34.62 | 34.650000 | 0.0867% |
| Hot 3 | 0.087 | 4.19 | 4.176000 | 0.3341% |
| Hot 4 | 0.093 | 4.19 | 4.185000 | 0.1193% |

The maximum corrected discrepancy is 0.3341%. All eight values remain derived/non-independent because the paper defines enthalpy change from CP and temperature difference. Shifted temperatures are only for DeltaTmin targeting.

## 5. Cases that must not be overclaimed
- Kuwait CDU: source enthalpy changes are available, but CP values are derived from those same enthalpy changes and temperature intervals; multiplication back is circular.
- Azzawiya CDU: exchanger-side duties/CP values in normalized rows are derived from reported crude-side CP and temperature changes; not independent checks.
- Shiraz 2016: authors state stream Q was calculated from operating temperatures/flow data; not independent duty measurement.
- Zawia CDU 2022: Q is formula-dependent; two source inconsistencies remain flagged.
- Zawia CDU 2026: source reports CP and enthalpy changes; arithmetic checks agree at printed precision, but values remain published case-study data, not historian observations.
- 6H1C: distinguish 111.98 MW process-to-process heat recovery from the full 192.4 MW crude-feed heating requirement; remaining 80.418 MW is fired-heater duty. Do not mix these boundaries.
- Nynas 2011: condensation and simulation-derived segments are excluded from simple sensible-heat validation; CP is calculated from mass flow and specific heat.

## 6. Reproducibility and files
- Canonical table: [core-streams-canonical-v1.csv](core-streams-canonical-v1.csv)
- Row audit: [stream-energy-balance-audit-detail.csv](stream-energy-balance-audit-detail.csv)
- Dataset summary: [stream-energy-balance-audit-summary-v2.csv](stream-energy-balance-audit-summary-v2.csv)
- Rules: [unit-normalization-and-validation.md](unit-normalization-and-validation.md)
- Validator: [validate_normalized_streams.py](validate_normalized_streams.py)
- Kaduna transcription: [published-stream-table.csv](../Kaduna-refinery-VDU-pinch-2021/streams/published-stream-table.csv)
- Kaduna corrected QA: [stream-duty-reconciliation.csv](../Kaduna-refinery-VDU-pinch-2021/validation/stream-duty-reconciliation.csv)

Run from repository root: `python datasets/normalized/validate_normalized_streams.py`.

The validator screens the canonical file conservatively. It does not repair source data, infer missing measurements, or convert derived values into independent evidence.

## 7. Conclusion
The archive supports reproducible arithmetic screening of published stream tables and benchmarks. It does not yet provide independent validation against complete raw refinery historian data. Main quarantined inconsistencies are PINCHCO Case 23 C10 and Zawiya CDU 2022 C-1/C-2. The Kaduna audit mapping error has been corrected and documented. Source values remain preserved; changes are limited to QA outputs and documentation.

## Addendum — full 180-row arithmetic rerun and Case 15 provenance correction (16 December 2026)

The 180 archived audit rows were recalculated. During primary-source review, PINCHCO Case 15 Table 15.1 was found not to publish an independent mCp column; the nine mCp values previously stored for that case equal Q/|ΔT|. Those nine rows have been reclassified as derived/non-independent. Updated totals are 128 direct source CP/Q checks, 51 derived/non-independent rows and 1 missing/other prerequisite. The direct-check outcomes are 134 pass, 2 review and 1 major mismatch; 18 rows are not independently checkable, 7 have derived duty, 17 have derived Q and 1 lacks source CP. See [the full rerun report](ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md) and [Case 15 primary-source review](../PINCHCO-Benchmarks/Case-15-9SP-Aromatics-Revisited/PRIMARY-SOURCE-REVIEW.md).

The recalculation closes the arithmetic rerun of the archived 180-row audit, but full fresh PDF/page-level re-transcription of every source group remains incomplete. It must not be described as a complete primary-source re-extraction or independent plant validation.


## Addendum — complete 180-row arithmetic rerun and CP cross-source provenance (16 December 2026)

All 180 archived audit rows were recalculated. Two source-provenance crosswalks were verified and made explicit: PINCHCO Case 15 mCp is reported in Case 4 Table 4.1 for the same nine-stream dataset; PINCHCO Case 22 mCp is reported in Case 20 Table 20.1 Problem 1 for the same six-stream dataset. Neither set is derived from Q/ΔT. Updated totals remain 137 direct source CP/Q checks, 42 derived/non-independent rows and 1 missing/other prerequisite. See [the full rerun report](ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md), [Case 15 crosswalk](../PINCHCO-Benchmarks/Case-15-9SP-Aromatics-Revisited/PRIMARY-SOURCE-REVIEW.md) and [Case 22 crosswalk](../PINCHCO-Benchmarks/Case-22-Example-1-Gundersen-Grossmann/PRIMARY-SOURCE-REVIEW.md).

The arithmetic rerun is complete, but fresh PDF/page-level re-transcription of every source group remains incomplete. It must not be described as complete primary-source re-extraction or independent plant validation.


## Addendum — Kaduna VDU independent PDM utility-target reconstruction (17 December 2026)

A second, distinct validation step now complements the row-level CP×|ΔT| arithmetic audit. A shifted-temperature heat cascade was implemented using the eight published PFD-derived stream records for both ΔTmin=10°C and ΔTmin=25°C.

| ΔTmin | Utility | Reconstructed from published CP | Paper-reported target | Relative difference |
|---:|---|---:|---:|---:|
| 10°C | Hot | 41.313 million kJ/h | 41.26 million kJ/h | 0.128454% |
| 10°C | Cold | 18.169 million kJ/h | 18.08 million kJ/h | 0.492257% |
| 25°C | Hot | 49.668 million kJ/h | 49.62 million kJ/h | 0.096735% |
| 25°C | Cold | 26.524 million kJ/h | 26.44 million kJ/h | 0.317700% |

A secondary sensitivity uses CP = source ΔH / |ΔT|, resulting in smaller differences; because ΔH is itself calculated from the same CP and endpoints, this sensitivity is not an independent dataset or measurement.

The utility differences are retained as a source-rounding / reproduction review item. The 0.6% screen is only a gross mismatch threshold, not a physical uncertainty bound and not evidence that the paper's Aspen model has been validated. Literature-reported PDM targets remain separately labelled as source-reported.

The paper's TAC at ΔTmin=25°C is stated as 1.662 × 10⁶ USD/year in the trade-off prose but 1.663 × 10⁶ USD/year in the abstract, evaluation text and Figure 6. The front matter says received 10 August 2021 and accepted 05 August 2021. Both inconsistencies have been recorded without correction.

See [Kaduna PDM target reconciliation](../Kaduna-refinery-VDU-pinch-2021/validation/PDM-TARGET-RECONCILIATION.md) and [scientific suitability review](../Kaduna-refinery-VDU-pinch-2021/SCIENTIFIC-SUITABILITY-REVIEW.md). All eight source duties remain in the derived/non-independent category.
