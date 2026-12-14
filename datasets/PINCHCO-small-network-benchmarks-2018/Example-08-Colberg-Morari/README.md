# Example 08 Colberg Morari

Source compilation: Daniel Declercq, *Benchmark Examples for Small Heat Exchanger Networks* (64-page PDF, 2018), Tables 8.1 and 8.2.

PDF: https://pinchco.com/images/site/benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf

Primary-source authors indicated by the compilation: Colberg and Morari.

Small 2H/2C Colberg–Morari benchmark. Table 8.1 base case: temperatures K, duties kW, U*f kW/(m² K), utility prices 80 and 20 per kW-year (currency as reported in compilation), annual area cost 200*Area. Table 8.2 gives a crisscross variant with shifts H1=1 K, H2=14.2 K, C1=0 K, C2=13.9 K, heating utility duty 733 kW and cooling 343 kW. The process-stream table is the same; utility and shift variants must not be mixed. Source reports target area 175 m², target network cost 100467/y and optimized network cost 98950/y. mCp is not listed.

## Data fidelity
The CSV files are transcriptions of the tables in the PINCHCO compilation. They are not raw plant data. Process streams, hot utility and cold utility are stored separately. Blank mCp cells mean that the source table did not publish mCp; no derived values are silently inserted. Temperatures are in K, heat duty in kW, and U*f in kW/(m² K). Currency labels are kept as `source_units` where the compilation does not clearly specify currency.

The 2018 compilation is a secondary source. Cite it and, where possible, the original primary publication by Colberg and Morari. The source PDF is linked rather than mirrored. The compilation's reuse terms should be checked before redistributing its tables.
