# Case 5.4 – Ziyatdinov 8-stream 4H4C benchmark

Source compilation: *Benchmark Solutions for Literature Problems*, section 5.4, Tables 5.5–5.6 (PDF pp.34–36).
PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

This is a distinct four-hot/four-cold stream problem. The original source reports ΔTmin=10 K; a cost-energy trade-off moves it into a threshold regime with ΔTmin=4.625 K and no heating utility. The initial pinch is caused by H1.

## Inputs
Temperatures in K, process/utility duties in kW, U*f in kW/(m² K), and stream shift 5 K. The source stream table does not explicitly publish mCp. The column `mCp_kW_K_derived_from_Q_dT` is calculated as Q/|ΔT| from the reported heat duty and temperature interval and is not an independently measured or printed parameter.

Utilities: heating 2150 kW (620 K to 619.9 K), cooling 7200 kW (300 K to 315 K). Utility prices are 85 and 15 USD/(kW·year); area cost is 380·A^0.65 USD/year.

## Published results
At EMAT 10 K, the source reports networks with 12 units and 1–4 splits, areas 3270.5–3384.1 m² and annual cost 433.89–435.96 k$/year. At EMAT 4 K, the source reports zero heating and 5050 kW cooling for one solution, with area 5566.3 m² and annual cost 274.00 k$/year (11 units, one split). The source also compares to Cerda et al.

## Use and limitations
This is a literature benchmark, not an operating refinery. It is suitable for testing cost-energy trade-offs, threshold transitions, stream splitting and network topology choices. Do not mix the reported Table 5.5 shift data with the alternative 4 K threshold scenario without explicitly changing the EMAT assumptions.
