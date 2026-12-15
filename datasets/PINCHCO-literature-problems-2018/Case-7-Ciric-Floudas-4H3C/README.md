# Case 7 – Ciric and Floudas 4H3C benchmark

Source compilation: *Benchmark Solutions for Literature Problems*, section 7, Table 7.1 (PDF p.42).
PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

This is a distinct 4-hot / 3-cold problem from Ciric and Floudas, subsequently studied by Chen et al., Huang and Karimi, Cerda et al. and others. It is not the 3H3C variant previously archived under `datasets/PINCHCO-Benchmarks/Case-7-Ciric-Floudas-6-stream/`.

## Source inputs
- Temperatures: °C.
- Heat duties: kW.
- U*f: kW/(m² K).
- Stream shift: 7.45 K for all seven process streams.
- The source table does not report mCp; the field is intentionally blank.
- Heating utility: 300°C, 230 kW, U*f 1.60.
- Cooling utility: 70–90°C, 513.77 kW, U*f 1.60.
- Utility prices: 80 and 20 USD/(kW·year).
- Exchanger capital cost: 1300·A^0.6 USD/year.

## Reported solution behaviour
The source identifies multiple pinch points associated with H3 and C3 and a near-pinch associated with H1. The minimum single-system trade-off network has eight heat-exchanger units. Published evolved network costs include 105.42, 105.48, 105.77 and 111.70 k$/year for different evolved structures.

## Use
Useful for testing multi-pinch detection, quasi-parallel composite curves, network evolution and cost optimization. This is a literature benchmark, not real refinery historian data.
