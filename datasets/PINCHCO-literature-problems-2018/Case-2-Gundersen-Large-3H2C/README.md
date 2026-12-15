# Ahmad/Jegede large-size problem – Gundersen et al. 3H2C

Source compilation: *Benchmark Solutions for Literature Problems*, section 2.3, Tables 2.8–2.9 (PDF pp.14–15).
PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

This is the large-size member of the difficult 3-hot/2-cold stream structure associated with Ahmad/Jegede targeting. The small and medium versions are archived under PINCHCO Case 19 and Case 13 respectively. This large version is sourced from Gundersen et al. [29] and was also used by Miguel Velazquez [30]. It has much larger heat loads and a distinctly different utility/cost specification; it is a scale variant within the same problem family, not a separate plant.

## Source input
- Temperatures: °C.
- Heat duties: kW.
- U*f: kW/(m² K).
- Stream-specific shifts are the source's Crisscross minimum-area values.
- mCp is not directly reported in Table 2.8. The `mCp_kW_K_derived_from_Q_dT` field is calculated as Q/|ΔT| and is clearly labelled as derived.
- Hot utility: 376°C isothermal, 10,050 kW in Table 2.8.
- Cooling utility: 15–30°C, 7,800 kW.
- Utility costs 110 and 10 per kW-year (currency omitted/unclear in source table).
- Exchanger capital cost 8600 + 670·A^0.83; annuity factor 0.3221.

## Important unit/process caution
The source notes that the 376°C hot utility is above the hottest process stream and is unusual; the utility type is not clear (the text notes steam's critical point is 375°C). Preserve the source temperature and do not assume conventional condensing steam properties without further investigation.

## Results
Table 2.9 lists multiple network alternatives. The source reports costs from 1,722.05 to 1,862.86 k$/year, with 8–9 exchangers and different areas/splits. These results are retained in `case-results.csv`.

## Use
Useful for scale sensitivity and utility/cost scenario tests. Do not mix with small/mid-size variants without harmonizing cost basis and the unusual hot utility.
