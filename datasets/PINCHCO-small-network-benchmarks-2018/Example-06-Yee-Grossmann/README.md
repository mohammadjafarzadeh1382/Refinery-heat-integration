# Example 06 Yee Grossmann

Source compilation: Daniel Declercq, *Benchmark Examples for Small Heat Exchanger Networks* (64-page PDF, 2018), Table 6.1.

PDF: https://pinchco.com/images/site/benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf

Primary-source authors indicated by the compilation: Yee and Grossmann.

Small 2H/2C Yee–Grossmann benchmark, Table 6.1. Temperatures K, duties kW, U*f kW/(m² K). The source compilation gives utility prices 80 and 20 per kW-year. It discusses two different capital-cost assumptions: original exchanger/cooler cost 1000*A^0.6 and heater cost 1200*A^0.6; alternative Zamora/Grossmann formulation uses 6250 + 83.26*A for exchanger/cooler and 6250 + 99.91*A for heater. Keep these economic variants separate. mCp is not stated in Table 6.1.

## Data fidelity
The CSV files are transcriptions of the tables in the PINCHCO compilation. They are not raw plant data. Process streams, hot utility and cold utility are stored separately. Blank mCp cells mean that the source table did not publish mCp; no derived values are silently inserted. Temperatures are in K, heat duty in kW, and U*f in kW/(m² K). Currency labels are kept as `source_units` where the compilation does not clearly specify currency.

The 2018 compilation is a secondary source. Cite it and, where possible, the original primary publication by Yee and Grossmann. The source PDF is linked rather than mirrored. The compilation's reuse terms should be checked before redistributing its tables.
