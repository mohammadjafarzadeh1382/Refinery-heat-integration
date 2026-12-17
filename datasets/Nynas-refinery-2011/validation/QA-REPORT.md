# Nynas 2011 — Table 5 source and canonical crosswalk QA

- Status: **PASS_WITH_SOURCE_AND_PROVENANCE_REVIEW_FLAGS**
- Generated: 17 December 2026
- Source: Gunnarsson and Magnusson (2011), Chalmers University of Technology Master's thesis.
- Source PDF: https://publications.lib.chalmers.se/records/fulltext/142245.pdf
- Source table: Table 5, printed page 22.

## 1. Inventory and canonical mapping

- 22 source segments and 22 duty-reconciliation rows.
- Table 5 original labels: 15 Hot and 7 Cold.
- Normalized process roles: 16 hot and 6 cold; stream 9 is the one provisional reclassification.
- Canonical master stream table: 223 data records, including exactly 22 Nynas rows and 201 other dataset records.
- All 22 Nynas identifiers and seven numeric fields were cross-checked against the master canonical table (154 numeric comparisons in total).

## 2. Source provenance classes

- PI ProcessBook / process data rows are published averages; the thesis does not provide row-by-row measured-versus-assumed flags.
- HYSYS condensing-curve segments: 5A, 5B, 5C, 10A, 10B, 10C, 11A, 11B and 11C.
- Condensation intervals excluded from sensible-heat mCpDeltaT screen: 5B, 10B and 11B.
- Stream 8 is excluded from independent CP-duty screening because its specific heating value was derived from a process energy balance.

## 3. Duty arithmetic screen

The screen compares m·Cp·(Tout−Tin) with signed duty from Table 5. Excluded phase-change/source-derived rows remain visible but are not part of the 18 eligible rows.

| Segment | Table 5 role | Normalized role | Recalculated mCpΔT (kW) | Published Q (kW) | Relative difference (%) | Screening scope |
|---|---|---|---:|---:|---:|---|
| 1A | Cold | cold | 5326.800 | 5315 | 0.22 | screen_only_not_independent_raw_measurement_validation |
| 1B | Cold | cold | 8443.750 | 8543 | 1.16 | screen_only_not_independent_raw_measurement_validation |
| 2 | Cold | cold | 1460.160 | 1477 | 1.14 | screen_only_not_independent_raw_measurement_validation |
| 3 | Hot | hot | -766.920 | -769 | 0.27 | screen_only_not_independent_raw_measurement_validation |
| 4 | Hot | hot | -464.640 | -456 | 1.89 | screen_only_not_independent_raw_measurement_validation |
| 5A | Hot | hot | -341.000 | -343 | 0.58 | screen_only_not_independent_raw_measurement_validation |
| 5B | Hot | hot | -2745.000 | -2769 | 0.87 | excluded_phase_change_segment |
| 5C | Hot | hot | -180.000 | -180 | 0.00 | screen_only_not_independent_raw_measurement_validation |
| 6 | Hot | hot | -6940.960 | -6937 | 0.06 | screen_only_not_independent_raw_measurement_validation |
| 7 | Hot | hot | -795.300 | -792 | 0.42 | screen_only_not_independent_raw_measurement_validation |
| 8 | Hot | hot | -2765.070 | -2764 | 0.04 | excluded_source_derived_heat_capacity |
| 9 | Cold | hot | -81.900 | -83 | 1.33 | screen_only_not_independent_raw_measurement_validation |
| 10A | Hot | hot | -5.928 | -6 | 1.20 | screen_only_not_independent_raw_measurement_validation |
| 10B | Hot | hot | -140.400 | -146 | 3.84 | excluded_phase_change_segment |
| 10C | Hot | hot | -5.280 | -6 | 12.00 | screen_only_not_independent_raw_measurement_validation |
| 11A | Hot | hot | -1.900 | -3 | 36.67 | screen_only_not_independent_raw_measurement_validation |
| 11B | Hot | hot | -23.400 | -33 | 29.09 | excluded_phase_change_segment |
| 11C | Hot | hot | -0.880 | -1 | 12.00 | screen_only_not_independent_raw_measurement_validation |
| 12 | Hot | hot | -168.000 | -166 | 1.20 | screen_only_not_independent_raw_measurement_validation |
| 13 | Cold | cold | 718.074 | 718 | 0.01 | screen_only_not_independent_raw_measurement_validation |
| 14 | Cold | cold | 250.992 | 252 | 0.40 | screen_only_not_independent_raw_measurement_validation |
| 15 | Cold | cold | 73.206 | 73 | 0.28 | screen_only_not_independent_raw_measurement_validation |

- Eligible rows after exclusions: 18.
- Eligible rows >1%: 9 (1B, 2, 4, 9, 10A, 10C, 11A, 11C, 12).
- Eligible rows >5%: 3 (10C, 11A, 11C).
- These are reconciliation flags only. The source does not expose row-level raw/assumed/simulated provenance sufficiently to label discrepancies as measurement errors.

## 4. Stream 9 role discrepancy

Table 5 labels segment 9 (VD gas) as Cold. The table gives 110°C → 45°C and a signed duty of −83 kW, while Figure 14 depicts the stream as a red/hot line. The canonical role is provisionally hot_process based on direction and figure, but the original Table 5 label is retained. The classification requires source clarification.

## 5. Data-period and representativeness limits

The methodology section describes average process data collected from 5 May to August 2010 and says the 160/220 mode applied for about 65% of operating time. The later uncertainty discussion describes using an average value for one summer month and one operating mode. This wording difference is retained as a source ambiguity; the repository contains no chronological series to resolve it.

The source combines PI ProcessBook / process data with process energy balances and HYSYS condensing-curve simulations. Some stream values were assumed where measurements were unavailable or too broad. No row-level measured / assumed / simulated flag is supplied for all streams.

## 6. Scientific boundaries

- Suitable for a published Nynas distillation-section stream case, parser regression, stream classification, composite-curve / pinch tests and source-data consistency screening.
- Not a raw or time-indexed historian export, not a complete refinery-wide stream inventory, and not a longitudinal fouling or cleaning dataset.
- No complete pressure/composition/property set, exchanger tags, uncertainty bounds or source measurement status for every row.
- No explicit open-data licence was identified in the thesis record; verify reuse permission before external redistribution.

## 7. Reproducibility

- Validator: python datasets/Nynas-refinery-2011/validate_nynas_streams.py
- CI workflow: .github/workflows/validate-nynas-refinery.yml
- Machine summary: validation/validation-summary.json
- Recalculated rows: validation/stream-screen-recalculation.csv

**Disposition:** ACCEPTED AS A PUBLISHED, AVERAGED DISTILLATION-SECTION STREAM CASE WITH SIMULATED / DERIVED SEGMENTS AND SOURCE FLAGS. NOT RAW HISTORIAN; NOT FULL REFINERY; NOT FOULING-TIME-SERIES VALIDATION.
