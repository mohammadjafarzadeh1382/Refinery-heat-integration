# PINCHCO small heat-exchanger-network benchmark collection (2018)

Source compilation: Daniel Declercq, *Benchmark Examples for Small Heat Exchanger Networks* (64-page PDF, 14 September 2018).
PDF: https://pinchco.com/images/site/benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf
PINCHCO catalogue: https://pinchco.com/nl/pinch-analyse/downloads.aspx

## What is archived

Ten distinct 2-hot/2-cold literature benchmark systems (40 process-stream rows, 20 hot and 20 cold) have been transcribed into individual case folders. Each folder contains `streams.csv`, `utilities.csv`, and a case-specific README.

| Example | Primary-study authors | Temperature unit | Main source table |
|---|---|---|---|
| 3 – Adjiman | Adjiman et al. | K | Table 3.1 |
| 4 – Trivedi | Trivedi et al. | °C | Table 4.1 |
| 5 – Linnhoff/Ahmad/Zhu | Linnhoff, Ahmad and Zhu | K | Table 5.1 |
| 6 – Yee/Grossmann | Yee and Grossmann | K | Table 6.1 |
| 7 – Gundersen | Gundersen | °C | Table 7.1 |
| 8 – Colberg/Morari | Colberg and Morari | K | Tables 8.1 and 8.2 |
| 9 – Gundersen/Grossmann | Gundersen and Grossmann | °C | Table 9.1 |
| 10 – Ponce-Ortega | Ponce-Ortega et al. | K | Table 10.1 |
| 11 – Ahmad/Nielsen/Khorasany | Ahmad, Nielsen and Khorasany | °C | Table 11.1 |
| 12 – Björk/Westerlund | Björk and Westerlund | °C | Table 12.1 |

## Duplicate / related examples in the compilation

- Example 1 (Shenoy) is the same 2H/2C stream system as PINCHCO Case 21 and is not copied again.
- Example 2 (Shenoy modified by Frausto-Fernández) is also the Case 8/Case 21 stream family; its shift/utility variants are recorded in `datasets/PINCHCO-Benchmarks/Case-8-Shenoy-2H2C/`.
- Example 8 stores one process-stream set with two separate utility/shift variants in its README; do not treat Table 8.2 as another independent process.
- Some small cases have shared ancestry (notably Gundersen–Grossmann and Ponce-Ortega). Keep them as distinct published formulations, not as independent industrial plants.

## Critical interpretation

These are academic benchmark examples. Their value is repeatable algorithm comparison: pinch targeting, utility targets, minimum area/cost, HEN synthesis, exchanger count, and sensitivity to utility and capital-cost assumptions. They are **not operating refinery datasets** and should not be used to claim industrial performance validation by themselves.

Most source tables do not publish mCp; the corresponding CSV field is intentionally blank. Do not infer mCp silently or force a sensible-heat balance check on missing data. Utility costs often have ambiguous currency notation in the compilation and are recorded as `source_units` unless the case states otherwise. All units and case-specific caveats are documented in the individual README files.

## Provenance and rights

The 2018 PINCHCO document is a secondary compilation of earlier studies. Cite the compilation and the original source paper for the selected example. Its reuse/redistribution terms are not assumed to be open merely because the PDF is publicly accessible; verify the terms before redistribution. The PDF itself is linked, not mirrored.

## Independent audit and validation status — 17 December 2026

CI run [49952195503](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49952195503) completed successfully. The non-destructive audit verified all ten examples:
- 40 process streams (20 hot / 20 cold), 10 stream files and 10 utility files.
- All 40 source mCp cells are blank. No mCp values were inferred, so an independent mCp·ΔT energy-balance check is not possible for these cases.
- All stream direction checks, utility row completeness, positive U*f and explicit annual-price presence passed; no critical or review flags remain.
- Temperature units were normalized to °C in the derived convenience view, while source values and source units are preserved.
- All 20 utility currencies are still marked `source_units`; they are not assumed to be USD.

## Cross-archive lineage findings

- Example 03 Adjiman has an exact process-stream and U*f fingerprint match with OpenHENS' Four-stream Yee–Grossmann 1990 file after K-to-°C conversion. This is a source-attribution discrepancy between secondary compilations and needs primary-paper verification before separate citation or counting as independent problems.
- Example 09 Gundersen–Grossmann shares the four H1/H2/C1/C2 temperature/duty records with PINCHCO Case 20 Problem 1. Case 20 includes H3/C3 and has different U*f/mCp fields. Treat this as a shared thermodynamic subset rather than independent stream evidence.
- Example 10 Ponce–Ortega and Example 12 Björk–Westerlund share author/problem families with larger literature cases elsewhere in the archive, but the stream topologies differ.
- Example 08 Tables 8.1 and 8.2 are two utility/shift scenarios over one four-stream set. Separate machine-readable variant files now record both scenarios; they are not counted as two process datasets.

Audit outputs are under `validation/`: canonical source-preserving streams, case and utility profiles, source-file SHA-256 inventory, lineage review, QA flags, summary and QA report. The raw source transcriptions remain unchanged.

This is an academic benchmark collection, not plant historian evidence. The 2018 PINCHCO compilation is secondary literature; verify primary citations and source-specific redistribution rights before publication. No mCp, missing temperature, currency, utility condition or raw plant measurement has been fabricated.
