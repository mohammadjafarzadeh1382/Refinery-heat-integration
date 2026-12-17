# PINCHCO benchmark solutions for literature HEN problems (2018)

Source compilation: *Benchmark Solutions for Literature Problems*, PINCHCO, PDF:
https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

This archive stores selected stream, utility, design-result and validation tables from the PINCHCO literature-problem compilation. It is an academic benchmark collection, not a set of independent plant historian datasets.

## Current folders

| Folder | Process streams | Data status | Notes |
|---|---:|---|---|
| `Case-2-Gundersen-Large-3H2C` | 5 | Stream and utility CSV; mCp derived | Large-scale Ahmad/Jegede-related 3H2C family; hot utility temperature unusually high |
| `Case-3-Bjork-Westerlund-3H2C` | 5 | Stream, utility, results CSV; mCp reported in Table 3.2 | Strong small 3H2C balance-check benchmark |
| `Case-4-Barbaro-Bagajewicz-3H4C` | 7 | Stream/utility CSV with source units and converted units | Heat duty in MJ/h in source; conversion to kW labelled |
| `Case-5-Ziyatdinov-7-stream-3H4C` | 7 | Stream/utility/results CSV | Near-isothermal/latent heat services; no mCp inferred |
| `Case-5-Ziyatdinov-7-stream-4H3C` | 7 | Stream/utility/heat-pump scenario CSV | Heat-pump alternative, phase-change services |
| `Case-5-4-Ziyatdinov-8-stream-4H4C` | 8 | Stream/utility/results CSV | Derived CP labelled; cost-energy trade-off and pinch transition |
| `Case-7-Ciric-Floudas-4H3C` | 7 | Stream/utility/results CSV | Multiple-pinch topology, utility and design results |

Other related variants are stored in the dedicated `datasets/PINCHCO-Benchmarks/` folders, including the enriched nitric-acid case and a separate 3H3C literature variant.

## Provenance and handling
- The source PDF is linked rather than mirrored.
- The PINCHCO PDF is a secondary compilation of earlier papers. Cite the compilation and the original primary paper listed there.
- The compilation does not establish a blanket open-data licence for its numerical transcriptions. Check redistribution rights before publication outside research use.
- Temperatures vary between °C and K; duties vary between kW and MJ/h. Never combine cases before unit normalization.
- mCp fields are blank unless reported directly. Where derived, the field name explicitly includes `derived`.
- Phase-change streams are not sensible-heat rows; do not apply Q=mCpΔT to isothermal services.
- Derived or assumed values must be saved separately with derivation notes; do not edit the source-transcription values silently.


## Independent QA and normalized outputs — 17 December 2026

The original source CSVs have been kept unchanged. CI run [49951522314](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49951522314) runs a non-destructive audit over all seven cases, their stream and utility tables, result tables and the heat-pump scenario.

The audit archives:
- `validation/canonical-streams-source-preserving.csv`: 46 process-stream records with source temperatures/units, standardized °C values, source duty and separately standardized kW values, reported/stored mCp basis and separately recomputed Q/|ΔT| mCp.
- `validation/stream-balance-audit.csv`: row-level balance provenance.
- `validation/case-profile.csv`, `utility-profile.csv` and `heat-pump-scenario-profile.csv`.
- `validation/source-file-integrity.csv`: SHA-256 and byte count for all 19 CSV inputs.
- `validation/data-quality-flags.csv`, `lineage-review.csv`, `audit-summary.json` and `QA-REPORT.md`.

### Confirmed checks and open review flags

- Seven cases contain 46 process streams (24 hot / 22 cold), seven utility tables, four case-results tables and one separate heat-pump-scenario file.
- Five directly reported mCp values in Case 3 were independently checked; all reproduce Q=mCp·|ΔT| exactly at the stored precision.
- Case 4 stream and utility duties/overall heat-transfer coefficients use MJ/h-based units; the explicit conversion is divided by 3.6. Source and converted values are retained separately.
- Twelve streams in Cases 5.2 and 5.3 are near-isothermal (ΔT=0.1 K). No sensible mCp was inferred for them.
- Case 5.4's 13 stored derived mCp values were screened separately; these are calculated from Q/|ΔT| and are not independent validation.
- Case 2's stored derived mCp for H2 and C2 does not reproduce the displayed Q/|ΔT| within 0.1%: H2 differs by +0.1851%, C2 by −0.5518%. The stored values are preserved and flagged; the canonical view also contains a separate recomputed mCp value. No raw source data were edited.
- The 376°C hot utility in Case 2 exceeds the hottest process supply temperature (343°C). The source utility type is unclear; keep its designation and properties unaltered.
- Case 3 utility duties are not reported in Table 3.1; blank values are not backfilled from reported network results.
- Case 7 is a distinct 4H3C Ciric-Floudas problem and must not be confused with the separate 3H3C / six-stream Case 7 in PINCHCO-Benchmarks.

**Disposition:** the archive has zero critical structural/direction flags, but two review-level stored-derived-mCp inconsistencies in Case 2. These are documented and isolated, not silently corrected. These are literature benchmarks, not refinery historian data.
