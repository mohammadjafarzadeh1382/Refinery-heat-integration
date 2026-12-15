# Plant-level energy demand, production and CO2 emissions for European industry in 2023

This deposit accompanies the Data Descriptor *"Plant-level energy demand,
production and carbon dioxide emissions for European industry in 2023"*
(Nature Scientific Data, submitted). It contains **one immutable dataset
version** — the 2023 build of record `2023_20261003-1738` — produced by
release `v0.5.0` of the open-source IndustryForge pipeline.

## Contents

```
industryforge_2023_20261003-1738/
  carriers/            18 Parquet files: 9 energy carriers x {facility, NUTS-2}
  industry/            facilities.parquet (plant master, 4 488 installations)
                       sectors_national.parquet, sectors_national_by_route.parquet,
                       sectors_nuts2.parquet (roll-ups)
                       out_of_scope.parquet (129 register entries the model does
                       not cover, with their verified CO2 and the reason)
  manifest.json        build identity: commit, config hash, source vintages,
                       per-file SHA-256, anchor coverage, licence notes
  qa_report.json       the 96 automated quality checks, with measured values
                       (75 pass, 16 warn, 5 not applicable, 0 fail)
data_dictionary.md     column-by-column documentation (types, units, domains)
sources.csv            machine-readable inventory of every input source
                       (publisher, vintage, access date, URL, DOI, licence)
CHECKSUMS.sha256       SHA-256 of every deposited file
LICENSE.txt            CC BY 4.0 + third-party notices
```

## Reading the data

The Parquet artefacts are read directly with any Arrow-compatible reader:

```python
import pandas as pd
el = pd.read_parquet("carriers/electricity_nuts2.parquet")
m  = pd.read_parquet("industry/facilities.parquet")
```

Units are embedded in each file's Parquet metadata (`industryforge.units`).
Column semantics, quality axes (`data_basis`, `subprocess_basis`,
`method_tier`) and accounting bases are documented in `data_dictionary.md`
and in the Data Descriptor's Data Records section.

**Read `manifest.json`'s `anchor_coverage` block first**: it states, per
sector, whether the production level came from a reported statistic or from
a fallback tier of the cascade.

**Do not add useful heat or hydrogen to the fuels**, and filter on
`accounting_basis` before summing a carrier: see the note at the top of
`data_dictionary.md`.

## Versioning

A version directory is written once and never mutated. This version changes
the data relative to the previous deposit (`2023_20260930-0758`, pipeline
`v0.4.0`) — it is a new version, not a correction. Plants, emissions and
heat, hydrogen, coal, recovered gas and waste are unchanged; biomass rises
by 0.84 %, electricity by 0.21 %, methane by 0.17 % and oil by 0.05 %, all of
it from heavy industrial branches that previously reached no plant and no
region and are now diffused. The pipeline's `CHANGELOG.md` lists what moved
and why. Cite the **concept DOI**
10.5281/zenodo.21979416, which resolves to the latest version, or this
record's version DOI to pin this exact build. Later releases (including a
planned multi-year 2019-2024 extension) will appear as new versions under the
same concept DOI.

## Licence

The dataset is released under **CC BY 4.0**. Third-party input notices are
listed in `LICENSE.txt` and per-source in `sources.csv`.

## Reproducibility

The dataset is fully regenerable from public sources with the IndustryForge
pipeline (Snakemake; pinned conda environment; `snakemake` from a clean
checkout of tag `v0.5.0`). `manifest.json` records the commit the build ran
from, `92caf16`, which is the commit tagged `v0.5.0`. Code: concept DOI
10.5281/zenodo.22765767 (MIT).
