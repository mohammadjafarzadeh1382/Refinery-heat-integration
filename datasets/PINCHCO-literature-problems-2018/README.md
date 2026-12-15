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
