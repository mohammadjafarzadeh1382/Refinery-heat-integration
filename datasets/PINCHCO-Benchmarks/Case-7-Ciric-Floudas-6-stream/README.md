# PINCHCO Case 7 – Ciric and Floudas, modified by Bochenek et al.

Source PDF: https://pinchco.com/images/site/case7-examplefromciricetal-2015_09_24.pdf
Source table: Table 7.1, PDF page 1 (printed page 1).

The case contains three hot and three cold process streams, in addition to heating and cooling utilities. The original source is Ciric and Floudas, modified by Bochenek et al. The source states that the economic trade-off reaches its minimum with zero hot utility, making this a threshold problem.

## Source and derived fields
- Temperatures are in K; heat duties in kW; U*f in kW/(m² K).
- The source table does not report mCp. The `mCp_kW_K_derived_from_Q_dT` column is calculated from Q/|ΔT| and is clearly labelled as derived.
- Heating utility is isothermal at 540 K with zero duty; cooling utility is 300 K to 320 K and 442.3 kW.
- Heating cost 80/kW-year, cooling cost 20/kW-year, annual exchanger cost 4000 + 1200*Area^0.6, annuity 0.4794.
- The source reports a target area of 147.19 m² and minimum six heat exchanger units for a single-system design.

## Use
A useful six-stream equal-U benchmark for threshold problems, multi-band grid synthesis and design alternatives. It is a literature problem, not an operating refinery.
