# Example 07 Gundersen

Source compilation: Daniel Declercq, *Benchmark Examples for Small Heat Exchanger Networks* (64-page PDF, 2018), Table 7.1.

PDF: https://pinchco.com/images/site/benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf

Primary-source authors indicated by the compilation: Gundersen.

Small 2H/2C Gundersen benchmark, Table 7.1. Temperatures °C, duties kW, U*f kW/(m² K). mCp is not stated. Heating and cooling prices are 200 and 20 per kW-year (currency notation not specified in the source compilation). Annual area cost: 4000 + 500*Area^0.83.

## Data fidelity
The CSV files are transcriptions of the tables in the PINCHCO compilation. They are not raw plant data. Process streams, hot utility and cold utility are stored separately. Blank mCp cells mean that the source table did not publish mCp; no derived values are silently inserted. Temperatures are in °C, heat duty in kW, and U*f in kW/(m² K). Currency labels are kept as `source_units` where the compilation does not clearly specify currency.

The 2018 compilation is a secondary source. Cite it and, where possible, the original primary publication by Gundersen. The source PDF is linked rather than mirrored. The compilation's reuse terms should be checked before redistributing its tables.
