# PINCHCO Case 23 — primary-source energy-balance review

Review date: 15 December 2026  
Dataset: Bandar Imam Aromatics Plant, PINCHCO Case 23  
Primary source: https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf  
Relevant source locations: Table 23.1 (PDF page 1); network diagrams Figures 23.3–23.5 (PDF pages 6–8).

## Purpose and method

This review checks whether the three flagged rows in the archived Table 23.1 transcription are transcription mistakes or discrepancies already present in the published primary source. For each sensible-heat stream:

\[
Q_{calc}=mC_p\,|T_{target}-T_{supply}|
\]

\[
e_Q=100\,|Q_{calc}-Q_{source}|/|Q_{source}|
\]

The comparison is a dimensional/energy consistency check. It does not identify which source field is wrong, and it is not permission to replace any published value.

## Recalculation from the published Table 23.1 values

| Stream | Supply → target (°C) | Source Q (kW) | Source mCp (kW/K) | Calculated Q (kW) | Absolute difference (kW) | Relative difference |
|---|---:|---:|---:|---:|---:|---:|
| C4 | 78 → 419 | 54,642.5 | 160.43 | 54,706.63 | 64.13 | 0.11736% |
| C8 | 59 → 163 | 12,857.5 | 123.16 | 12,808.64 | 48.86 | 0.38001% |
| C10 | 219 → 221 | 4,594.3 | 1,997.50 | 3,995.00 | 599.30 | 13.04442% |

All three sets of values are legible in the original Table 23.1. Therefore the mismatch is not introduced by the repository transcription.

## Cross-check against the source network diagrams

The published network diagrams independently repeat the stream duty labels:
- Figure 23.3 (PDF page 6) shows approximately 54,642 kW for C4 and 4,594 kW for C10.
- Figure 23.5 (PDF page 8) shows approximately 12,857 kW for C8 and 4,594 kW for C10.

This supports retaining the published duties as source-reported values. It does not independently validate the mCp values, because the diagrams repeat the same source case and are not an independent measurement campaign.

## Findings and disposition

1. **C4 — minor source-level inconsistency.** The source duty is 64.13 kW below mCp·ΔT (0.11736%). The source diagram repeats the approximately 54,642 kW duty. Preserve both source values; flag for clarification if this case is used in a high-precision benchmark.
2. **C8 — minor source-level inconsistency.** The source duty is 48.86 kW above mCp·ΔT (0.38001%). The source diagram repeats the approximately 12,857 kW duty. Preserve both values; do not silently adjust mCp or duty.
3. **C10 — major source-level inconsistency.** The reported duty is 599.30 kW above mCp·ΔT (13.04442%). The source network diagrams also repeat approximately 4,594 kW, so the discrepancy is present in the source material, not merely in the CSV transcription. Since the temperature interval is only 2 K, the reported mCp implies 3,995 kW. No evidence in the source identifies whether mCp, endpoint temperatures, or duty is the erroneous field.

## Research handling

- Keep the original Table 23.1 values unchanged in `processed/streams.csv` and the canonical table.
- Retain all three rows as **source-reported, not fully energy-balance-validated**.
- Exclude C10 from any validation claim that requires internally consistent Q, mCp and endpoint temperatures until the publisher/author or an authoritative corrected source resolves it.
- For C4 and C8, report the exact discrepancies and perform sensitivity analysis if their values materially affect results.
- Do not use the network-diagram duty labels as an independent validation dataset; they are part of the same publication.
- Any corrected variant must be stored as a separate, explicitly sourced revision with the original values preserved.

## Conclusion

The three flags have been traced back to the primary source. The data-processing/transcription layer is not the cause. The unresolved issue is a source-level internal inconsistency, especially for C10. This item is therefore closed as a **completed source investigation**, not as a corrected numerical dataset.
