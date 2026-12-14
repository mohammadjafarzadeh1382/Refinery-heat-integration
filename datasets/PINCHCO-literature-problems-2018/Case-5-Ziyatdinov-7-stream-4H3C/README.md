# Case 5.3 – Ziyatdinov / Ponce-Ortega seven-stream problem (4H3C)

Source compilation: *Benchmark Solutions for Literature Problems*, section 5.3, Table 5.3 (PDF p.32).
PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

The problem has four hot and three cold streams, with overall ΔTmin=5 K. It originated from Ponce-Ortega et al. and was also studied by Cerda et al. Source-reported conventional targets are 1068.7 kW heating and 1900.0 kW cooling. The source shows a heat-pump alternative recovering heat from H1 to C1: heating falls to 76.2 kW and cooling to 982.1 kW, with COP=12.2.

## Utilities and costs
Heating 100 USD/(kW·year), cooling 10 USD/(kW·year), exchanger cost 380·A^0.65 USD/year. Heat-pump assumptions and reported economics are stored separately in `heat-pump-scenario.csv`: compressor capacity 90 kW, load 89.4 kW, compressor efficiency 75%, drive efficiency 90%, 50 kW condensate subcooling, $90k capital investment and 25% annuity. Reported annual network cost with heat pump is 112.41 k$/year.

## Data limits
The process streams are nearly isothermal (temperature changes of 0.1 K), indicating latent/phase-change services. Do not infer sensible mCp from Q/ΔT. The source is a literature benchmark, not an operating refinery.
