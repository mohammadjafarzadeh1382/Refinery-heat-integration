# PINCHCO small HEN benchmarks 2018 — independent audit

- Examples: 10
- Process streams: 40 (20 hot / 20 cold)
- Stream and utility tables: 10 each
- Source plus scenario/variant CSV files hashed: 23
- All 40 process-stream mCp cells are blank in the source files; no mCp is inferred.

## Structural and physical-direction checks

- Critical flags: 0
- Review flags: 0
- Every case contains 2 hot and 2 cold rows; process stream direction is consistent with the supply/target temperatures.
- Every utility table contains heating and cooling rows, positive U*f and explicit annual cost values.
- All utility currencies are preserved as source_units/ambiguous; do not assume USD without a primary-source basis.

## Source and unit limits

- Temperatures are K in Examples 3, 5, 6, 8 and 10; °C in Examples 4, 7, 9, 11 and 12. The canonical view records source units and normalized °C separately.
- No mCp is reported in the ten stream tables; no Q=mCp·ΔT checks can be performed independently.
- The source compilation is secondary literature data, not plant historian readings.

## Cross-archive lineage

- Example 03 vs OpenHENS Four-stream Yee/Grossmann exact process fingerprint: True. The stream system and U*f match despite different source attribution labels (Adjiman vs Yee/Grossmann).
- Example 09 vs PINCHCO Case20 Problem1 four-stream thermodynamic subset: True. Temperatures and duties match for H1/H2/C1/C2, but HTC and mCp availability differ; Case20 has two additional rows.
- Example 10 Ponce-Ortega and the 3H4C/4H3C Ponce-Ortega cases are related literature family members, not duplicate stream sets.
- Example 12 Björk-Westerlund is related by source family to the 3H2C literature case, but has a different topology.
- Examples 1 and 2 are not copied because their stream systems are already archived under PINCHCO-Benchmarks Case 8/21.

## Example 08 variant structure

- Table 8.1 base case and Table 8.2 crisscross case share the same four process streams; they are two scenarios, not two independent processes.
- Base utility duties: 620 kW heating / 230 kW cooling.
- Crisscross utility duties: 733 kW heating / 343 kW cooling.
- Crisscross shifts: H1 1 K, H2 14.2 K, C1 0 K, C2 13.9 K. Temperatures, U*f or costs not explicitly present in the transcription are left blank in the variant file.

## Disposition

The 10 case folders contain 10 distinct published formulations within this collection, but there are verified overlaps with other archives. Example 3 is an exact four-stream system already present in OpenHENS under a different source attribution; Example 9 shares a four-stream thermodynamic subset with PINCHCO Case 20. These are academic benchmark lineages, not 10 independent refineries. Review primary-source citations and reuse terms before redistribution.
