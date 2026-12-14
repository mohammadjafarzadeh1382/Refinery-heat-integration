# PINCHCO Case 6 – MAGNETS User Manual, six-stream benchmark

Source PDF: https://pinchco.com/images/site/case6-s-examplemagnetsusermanual.pdf
Source: Table 6.1, PDF page 2 (printed page 2).

The case contains five hot streams and one cold stream, with one hot and one cold utility. It is an academic HEN benchmark originally from the MAGNETS User Manual.

## Source-reported values
- Heat-duty entries: H1 1080; H2 400; H3 600; H4 400; H5 720; C1 6660.
- U*f entries: 2 for all process streams and both utilities.
- Heating utility entry 3559.2 at 700°C; cooling utility entry 99.2 from 300°C to 320°C.
- Annual utility costs: 140/kW-year for heating and 10/kW-year for cooling.
- Annual exchanger cost: 1200 × Area^0.6.
- The source text describes an HEN at about 3575 kW heating and final optimized network with 3559.7 kW heating, area 253.87 m² and total cost 570.76 (reported in thousand currency units).

## Unit warning
Table 6.1 labels its heat column MW and U*f as MW/(K·m²), while the narrative, utility costs and later network figures consistently refer to kW-scale heat loads and kW/(m² K). The numeric entries are retained exactly in `heat_duty_source_value` and `U_f_source_value`; the columns are deliberately not silently assigned kW. The derived mCp column is a dimensional consistency calculation from Q/|ΔT| under the kW interpretation. Resolve this source-table unit inconsistency against the MAGNETS primary manual before treating Case 6 as a unit-verified dataset.

## Use
Useful for threshold/utility optimization, stream split alternatives, and multistream-exchanger comparison. This is not a refinery historian dataset.
