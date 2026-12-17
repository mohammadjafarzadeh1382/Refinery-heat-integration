# Kuwait CDU source-discrepancy register

Source: Alhajri et al. (2021), Case Studies in Thermal Engineering 26, 101030. DOI 10.1016/j.csite.2021.101030.

## 1. Crude throughput scope

- Section 3.0 describes the atmospheric unit as nowadays estimated to process **more than 400,000 bbl/day**.
- Section 3.1 describes the studied CDU's **current processing capacity as about 170,000 bbl/day**.
- These may refer to different scopes (refinery/overall unit versus the specific studied CDU), but the article does not explicitly reconcile them in the text. Retain both source statements; use 170,000 bbl/day for the studied CDU context only, with the wider >400,000 statement separately attributed.

## 2. Fired-heater outlet temperature

- Section 3.1 once says the crude is heated to **356°C** before the furnace.
- Section 3.1 later describes the desired stream temperature as **365°C**, and Appendix Table A3 records the furnace stage as 265→365°C with enthalpy increase 93.06 MW.
- The canonical transcribed Table A3 value remains 365°C. The single 356°C prose value is retained here as a source-text inconsistency, not silently corrected.

## 3. Cooling duties

- Section 3.1 reports current cooling duties totaling **75.5 MW**, comprising two water coolers and four air coolers.
- Table 2 lists C1=3.24 MW and C2=21.27 MW as air coolers partly crossing the pinch.
- The combined remaining C3-C6 duty can be calculated as 50.99 MW (=75.5−3.24−21.27), but the four individual duties are not reported in the transcribed tables; no individual allocations have been invented.

## 4. Pinch-crossing equipment

Table 2 identifies six bottleneck records: E1 (5.45 MW, all across pinch), E2 (6.34 MW, almost all), E3 (1.81 MW, part), C1 (3.24 MW, part), C2 (21.27 MW, part) and E0 (19.27 MW, part). The bottleneck inventory is separate from the 19-record Table A2 equipment inventory. E0c is a parallel Train 2 exchanger in Table A2; Table 2 names E0 only, so E0c is not silently added as another Table 2 bottleneck.

## 5. Aggregate heat reconciliation

- Eight hot process-stream enthalpy changes in Table A3 sum to **236.23 MW**.
- Crude-feed heat demand in HEN1-HEN3 sums to **160.61 MW**, excluding furnace.
- Current total cooler duty in Section 3.1 is **75.50 MW**.
- These aggregate quantities yield a residual of **0.12 MW** (236.23−160.61−75.50), or approximately **0.0508%** of the hot-stream sum. This is a useful near-closure arithmetic reconciliation of the published aggregate boundaries, but is not independent measurement or uncertainty validation.
- The 19 Table A2 exchanger duties sum to **158.61 MW**, which is **2.00 MW lower** than the Table A3 crude HEN1-HEN3 heat demand (160.61 MW). This cross-table difference remains unresolved; no Table A2/A3 value has been modified to force closure.
- The Table A3 furnace-stage enthalpy increase is **93.06 MW**, whereas Section 3.1 rounds the current fired-heater duty to **93 MW** (0.06 MW difference).

## 6. Derived heat-capacity flow

The paper describes variable heat-capacity-flow treatment but Table A3 does not publish an independent CP column. Canonical interval-average values are derived as |ΔH|/|ΔT|. The previous archived H8 and C1-HEN1 derived values were corrected to match that formula; source temperatures and enthalpy deltas remain unchanged. No derived CP is treated as an independent measured property.

## 7. Boundary and limitations

- Four crude-feed entries in Table A3 are sequential stages of one crude-feed path, split into parallel trains, not four independent cold streams.
- The crude feed undergoes desalter and flash separation; the 7.5 wt% flash vapour fraction and latent heat/vapour properties are described in the linked supplementary material, which has not been obtained in this archive pass.
- No raw Historian, time series, sensor calibration/uncertainty, fouling/cleaning time history or complete refinery energy balance is provided in the paper transcriptions.
- All source values are preserved; calculations are separately labelled as derived.
