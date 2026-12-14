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

## Validation status

The numerical stream tables have been transcribed from the source compilation's tables and page screenshots. A second independent extraction and full unit/cost harmonization pass is still required. No mCp, missing temperature, utility cost currency or raw plant measurements have been fabricated.
