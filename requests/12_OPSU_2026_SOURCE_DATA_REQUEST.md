# Request 12 — OPSU 2026 source workbook and supporting data

**Status: DRAFT — NOT SENT**  
**Publication:** Kaldybayeva et al. (2026), “Energy-Efficient Retrofit of Heat Exchange Networks for Oil Treatment and Stabilization Units at Oil Fields,” *Energies*, 19(3), 685.  
**DOI:** https://doi.org/10.3390/en19030685  
**Case classification:** oil-field preparation and stabilization unit (OPSU), not a petroleum refinery.

## Purpose

Request the original, full-precision engineering inputs and calculation material underlying the published six-stream OPSU HEN case. The repository currently contains only transcriptions of published Tables 1–4, derived QA and explicitly documented source discrepancies. No raw historian series or author workbook has been obtained.

## Requested materials

1. Original native stream-data workbook or source file for Table 1, including full-precision temperatures, mass flows, specific heats, heat-capacity flow rates, heat duties, heat-transfer coefficients and stream direction/type.
2. Original calculation workbook or machine-readable tables underlying Tables 2 and 3, including exchanger-side inlet/outlet temperatures, duties, LMTD, overall heat-transfer coefficients, correction factors, areas and costs.
3. Full machine-readable Table 4 and Table 5, including the economic assumptions, cash-flow series, discounting convention, IRR/NPV/DPP calculations and units.
4. Any available source measurements or operating records used to construct the stream table, with timestamp/period, instrument or source identifier, measurement-versus-estimate status and data dictionary. If the study uses only a design case rather than historian measurements, please confirm this explicitly.
5. The underlying data source referenced for the stream table and targeting values (including Ref. [40] in the article), and any crosswalk between the original case and the 2026 article.
6. Confirmation of reuse and redistribution conditions for the original workbook and any supporting records, including whether anonymized files may be deposited in a public research repository with full attribution.

## Specific clarifications identified during independent review

- Table 1 stream 4 reports the heat duty as “15.373”. The mass-flow/Cp and CP×ΔT calculations support approximately 15,373 kW, but the original notation and intended unit should be confirmed.
- Table 1 streams 5 and 6 show CP rounded to 0.3 and 0.7 kW/K. Their published duties reproduce those rounded values, while CP recalculated from mass flow and specific heat is approximately 0.2868 and 0.6735 kW/K. Please provide full-precision inputs.
- Table 4 lists hot-utility capacities of 177,780 / 40,811 / 136,969 kW. The annual utility cost rows and the stated USD 200 per kW-year suggest a possible factor-of-ten scaling issue. Please confirm the intended values and units.
- Table 4 current minus project annual energy costs gives USD 2,739,440, whereas the printed saving is USD 2,739,380 (USD 60 difference).
- The discussion/conclusion reports project hot utility around 4,076–4,076.1 kW, while a scale-normalized reading of Table 4 suggests 4,081.1 kW.
- The total area is reported as approximately 8,025 m² in the Table 2 discussion, while 6,917 m² is described as the recuperative-exchanger area and also appears in the conclusion wording. Please confirm the area boundary.
- The evolved-network NPV values differ slightly between the discussion and conclusion at both 15% and 21% interest rates. Please identify the final calculation values.

## Intended handling

All published source values will remain unchanged. Any author-provided corrections will be stored as a separate version with provenance and will not overwrite the published transcription. Derived calculations will remain distinguishable from measured values and author-supplied values. The OPSU case will remain separate from refinery-only data.

**No request has been sent.**
