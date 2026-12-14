# Example 03 Adjiman

Source compilation: Daniel Declercq, *Benchmark Examples for Small Heat Exchanger Networks* (64-page PDF, 2018), Table 3.1.

PDF: https://pinchco.com/images/site/benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf

Primary-source authors indicated by the compilation: Adjiman et al..

Small 2H/2C literature benchmark attributed to Adjiman et al. Temperatures are in K, duties in kW, and U*f in kW/(m² K). Table 3.1 does not report mCp; no values are inferred. Utility prices are 80 and 15 per kW-year (currency not clearly specified in the compilation). Heat-exchanger area cost: 5500 + 150*Area. The compilation reports a single-system target cost of 145575. Source: benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf, Example 3, Table 3.1.

## Data fidelity
The CSV files are transcriptions of the tables in the PINCHCO compilation. They are not raw plant data. Process streams, hot utility and cold utility are stored separately. Blank mCp cells mean that the source table did not publish mCp; no derived values are silently inserted. Temperatures are in K, heat duty in kW, and U*f in kW/(m² K). Currency labels are kept as `source_units` where the compilation does not clearly specify currency.

The 2018 compilation is a secondary source. Cite it and, where possible, the original primary publication by Adjiman et al.. The source PDF is linked rather than mirrored. The compilation's reuse terms should be checked before redistributing its tables.
