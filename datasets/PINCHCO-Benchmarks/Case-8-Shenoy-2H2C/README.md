# PINCHCO Case 8 – Shenoy 2H/2C variants

Source PDF: https://pinchco.com/images/site/case8-examplefromshenoymodifiedbyfrausto-hernandez_v2.pdf

This is a well-known two-hot/two-cold stream example from Shenoy, with modified variants by Frausto-Hernandez and Ravagnani. It is closely related to the four-stream case later presented in PINCHCO Case 21; do not treat these as independent plants or unrelated benchmark topologies.

## Archived variants
- `streams-table8-1-base.csv`: original Shenoy base data from Table 8.1. Process U*f is 0.2 kW/(m² K); heating 605 kW, cooling 525 kW; overall ΔTmin 20 K.
- `streams-table8-2-modified.csv`: modified stream-specific heat-transfer coefficients and 2.5 K shifts from Table 8.2. Heating 200 kW, cooling 120 kW.
- `streams-table8-3-crisscross.csv`: final shift pattern from Table 8.3 for 185 kW heating target: H1=0, H2=1, C1=0, C2=8 K; cooling 105 kW.

The source reports stream heat duties and supply/target temperatures but not mCp in Tables 8.1–8.3. The `mCp_kW_K_derived_from_Q_dT` column is calculated as Q/|ΔT| from the stated stream values; it is not a directly transcribed measurement. Table 8.5 of the source later reports the same mCp values (10, 40, 20, 15 kW/K) for the optimized grid.

## Reported design results
- Table 8.1: trade-off cost minimum near 350 kW heating, approach temperature 12.5 K; eight integration bands and 15 exchangers are reported before network simplification.
- Table 8.2/8.3 discussion: with classic pinch, 200 kW heating; crisscross optimization reduces target heating to 185 kW.
- Area target: 669.94 m² without crisscross and 636.70 m² with crisscross.
- Table 8.5: final network has six exchangers, area 677.33 m² and HEN cost 88.38 (source's reported units/scale).

## Interpretation
This is an academic benchmark used by multiple authors and an algorithm-comparison test, not refinery operating data. The Case 21 PINCHCO four-stream file shares the same underlying process stream temperatures and duties; keep source variants and utility/cost settings separate rather than counting them as independent industrial cases. Table 8.2 uses a different utility and exchanger-cost specification from Table 8.1.
