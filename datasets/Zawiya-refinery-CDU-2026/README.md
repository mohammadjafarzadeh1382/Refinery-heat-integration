# Zawiya refinery CDU — published nine-stream data set (2026)

## Primary source

Areej Masoud Ali, Rabeeah Husayn Sultan Husayn, Najib Meftah Almukhtar Omar and Abduelaged Al-Bashir Abdullah (2026), “Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach,” *Alqalamalmoner Journal of Humanities and Applied Sciences*, Vol. 2, Issue 2, September 2026.

- Official article PDF: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/download/181/170/311
- Published: 2 September 2026.
- Source table: Table 1, printed pages 157–158.
- Process boundary: Atmospheric distillation Unit 10 at Zawiya Refinery, Libya.
- The paper states six hot streams (H-1 to H-6) and three cold streams (C-1 to C-3).

## Archived data

- `streams/published-stream-table.csv`: exact Table 1 transcription of stream IDs/type, supply and target temperatures, heat-capacity flow rates and absolute enthalpy changes. The source reports enthalpy-change magnitudes; it does not use a signed hot-negative/cold-positive convention.
- `validation/stream-energy-balance-check.csv`: non-destructive arithmetic screen of each row using (Q=CP\,|T_s-T_t|). Source values are not modified.

## Source-reported balances

- Total hot-stream duty: 58,683.205 kW.
- Total cold-stream duty: 71,257.533 kW.
- Net process heat deficit: 12,574.328 kW.
- Minimum hot utility target: 23,457.156 kW.
- Minimum cold utility target: 10,882.814 kW.
- Pinch temperatures: 126 °C hot / 106 °C cold, at (\Delta T_{min}=20\ ^\circ C).
- The source reports a 0.014 kW difference between the utility-target balance and the stream-data balance; it attributes this to rounding of the displayed cold-stream CP values.
- The row-level check agrees exactly to printed precision for all hot rows and C-3; C-1 differs by 0.006 kW and C-2 by 0.008 kW, exactly as discussed by the authors.

## Relationship to earlier Zawiya CDU work

The paper explicitly identifies its case as the same crude-distillation unit studied by Rahouma et al. (2022). The later full-text cross-version audit shows that all nine Ts/Tt/CP values are identical across the 2022, 2024 and 2026 tables at displayed precision. The 2024 and 2026 ΔH columns match; the 2022 C-1/C-2 ΔH entries are the material exception and conflict with CP·|ΔT|. Thus, the 374.344 kW hot-utility difference is consistent with the earlier enthalpy-column inconsistency and its net heat balance; it is not evidence of changed process temperatures/CP or a new operating campaign. No author correction notice was verified.

Therefore:
- This table is a second published data version for the same Zawiya CDU, not a second independent refinery or independent operating campaign.
- Keep this source's 9-stream table separate from the earlier study's source data.
- Do not average or merge the two versions until the stream definitions, process boundary and values are reconciled.

## Limitations

This is a published process-stream table, not a raw PI/historian export. The article does not provide a row-level measurement/estimate flag, source timestamps, stream compositions, mass-flow rates, exchanger areas, U-values, fouling history or the underlying data workbook. The authors also state that the TAC curve cannot be independently reproduced because cost and annualization assumptions are not itemized, and exchanger areas/operability data are unavailable.

The paper's enthalpy changes are tabulated as magnitudes. The normalized archive assigns negative signed duty to hot streams and positive signed duty to cold streams, but the original values and types remain unchanged in the transcription.

No explicit open-data licence was identified in the article. Cite the work and verify reuse permission before redistribution beyond this research archive.

## Recommended research use

Suitable for:
- reproducing nine-stream pinch targeting and energy balances;
- testing composite-curve / GCC and HEN-synthesis implementations;
- comparing published stream-data versions for the same Zawiya CDU;
- assessing how small changes in stream inputs alter utility targets.

Not suitable as an independent refinery validation site or as an operating historian time series.


## Provenance cross-check against the 2022 and 2024 publications

The same Zawiya CDU stream table appears in three publications:
- Rahouma et al. (2022), *International Science and Technology Journal*, Table 1. Its C-1/C-2 duties differ materially from its reported CP and temperatures.
- Rashed et al. (2024), *Journal of Applied Science*, Issue 13, Table 1. It reports C-1 ≈ 19,308.09 kW and C-2 ≈ 51,529.60 kW, consistent with CP·ΔT.
- Ali et al. (2026), this source's Table 1, reproduces the same nine stream values as the 2024 table.

The 2022, 2024 and 2026 publications concern the same Zawiya crude-distillation unit. Treat them as source/data versions, not three independent refineries. All nine Ts/Tt/CP values match across the three publications at displayed precision; the 2024 and 2026 ΔH values match, while the 2022 C-1/C-2 enthalpy values remain materially inconsistent with CP·|ΔT|. Do not replace the 2022 transcription or merge versions without a primary-source correction. The discrepancy does not demonstrate a changed plant operating campaign.


## PTA reproduction added — 18 December 2026

The archived Table 1 stream table is now included in the reproducible PTA runner at ΔTmin=20 °C. The calculation reproduces QHmin=23,457.156 kW, QCmin=10,882.814 kW, heat recovery=47,800.391 kW and pinch temperatures 126/106 °C. See [PTA reproduction QA](validation/PTA-REPRODUCTION-QA-2026-12-18.md) and [source-version audit](../../research-management/ZAWIYA-CDU-2026-PTA-SOURCE-AND-VERSION-AUDIT-2026-12-18.md). The 2022 version remains separate; no raw Historian or independent sensor validation is claimed.
