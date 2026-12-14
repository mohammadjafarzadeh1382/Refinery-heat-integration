# Example 04 Trivedi

Source compilation: Daniel Declercq, *Benchmark Examples for Small Heat Exchanger Networks* (64-page PDF, 2018), Table 4.1.

PDF: https://pinchco.com/images/site/benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf

Primary-source authors indicated by the compilation: Trivedi et al..

Small 2H/2C Trivedi et al. benchmark, Table 4.1. Temperatures °C, duties kW, U*f kW/(m² K). Source does not report mCp. Utility cost values 120 and 10 per kW-year (currency not explicit in the compilation). Area cost 30000 + 750*Area^0.81; annuity factor 0.3221; equivalent annual area-cost expression 9663 + 241.6*Area^0.81. Do not mix this cost basis with other examples.

## Data fidelity
The CSV files are transcriptions of the tables in the PINCHCO compilation. They are not raw plant data. Process streams, hot utility and cold utility are stored separately. Blank mCp cells mean that the source table did not publish mCp; no derived values are silently inserted. Temperatures are in °C, heat duty in kW, and U*f in kW/(m² K). Currency labels are kept as `source_units` where the compilation does not clearly specify currency.

The 2018 compilation is a secondary source. Cite it and, where possible, the original primary publication by Trivedi et al.. The source PDF is linked rather than mirrored. The compilation's reuse terms should be checked before redistributing its tables.
