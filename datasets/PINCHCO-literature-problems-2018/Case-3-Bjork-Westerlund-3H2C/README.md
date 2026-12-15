# Case 3 – Björk and Westerlund 3H2C benchmark

Source compilation: *Benchmark Solutions for Literature Problems*, section 3, Tables 3.1–3.3 (PDF pp.19–20).
PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

The theoretical example was introduced by Björk et al. to illustrate global optimization and subsequently studied by Laukkanen et al., Huang et al., Pavao et al., Aguitoni et al. and Cerdá et al. It contains 3 hot and 2 cold streams. The available heat from hot streams equals the cold demand. With overall ΔTmin=10 K it is a double-threshold problem. The source says the pinch is caused by both cold streams; H2 creates a near-pinch.

## Reported data
Table 3.1 provides process temperatures, heat duties, U*f and 5 K stream shifts. Table 3.2 provides mCp: H1=8, H2=15, H3=15, C1=20 and C2=15 kW/K. Those values have been entered as directly reported, not inferred. Utility duties are not specified in Table 3.1. Heating price is 120 $/kW-year and cooling price 20 $/kW-year; heat-exchanger cost is 6000 + 600·A^0.83 $/year.

## Results
The published Björk et al. network has no heating utility, area 217.88 m², four heat exchangers, one split and annual cost 95.66 k$/year. A Laukkanen alternative is also included in case-results.csv.

## Use
A useful small global-optimization benchmark where mCp is explicitly reported and balance checks can be performed. It is not a refinery plant-data case.
