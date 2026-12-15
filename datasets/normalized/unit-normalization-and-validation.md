# Unit normalization and independent energy-balance validation

## 1. Canonical schema

The normalized table is a long-form stream/segment table. Each row represents a stream interval or a clearly identified exchanger-side segment, not necessarily a separate physical process stream.

| Column | Meaning |
|---|---|
| dataset_id | Stable case identifier |
| data_class | Industrial refinery case, petrochemical case, academic HEN benchmark, etc. |
| site | Plant/site or published benchmark identity |
| process_unit | CDU, reformer, aromatics, crude fractionation, etc. |
| stream_id | Original source stream label or exchanger-side segment label |
| stream_role | Hot/cold process stream, utility-related service or stream segment |
| segment_or_match | Exchanger match/stage ID where appropriate |
| supply_temperature_C / target_temperature_C | Temperatures normalized to °C |
| heat_duty_kW | Positive heat-duty magnitude in kW |
| heat_duty_signed_kW | Hot streams negative, cold streams positive under this archive convention |
| process_HEN_recovery_kW | Process-to-process recovery separated from heater duty |
| hot_utility_contribution_kW | Fired-heater / external hot-utility contribution where known |
| post_HEN_cold_utility_duty_kW | Utility cooler duty where explicitly available |
| cp_kW_per_K | Heat-capacity flow, not specific heat Cp |
| cp_basis | `reported_in_source_table`, `reported_in_source_figure`, `derived_from_enthalpy_and_deltaT`, etc. |
| U_or_UF_kW_m2_K | Overall heat-transfer coefficient or U·F value when published |
| mass_flow_kg_s | Mass flow, normalized when source values exist |
| phase_or_service | Sensible, isothermal/phase change, utility-related, or other source service |
| temperature_source_unit | Original temperature unit before normalization |
| duty_basis | Whether duty is directly transcribed, converted from source units, or derived |
| source_file / source_table / source_license | Provenance and reuse information |
| validation_note | Specific limitations and interpretation notes |

## 2. Conversion rules

- (T_{°C}=T_K-273.15).
- (Q_{kW}=1000 Q_{MW}).
- (Q_{kW}=Q_{MJ/h}/3.6).
- (CP_{kW/K}=1000 CP_{MW/K}).
- (U_{kW/(m^2K)}=U_{W/(m^2K)}/1000).
- (dot m_{kg/s}=dot m_{t/h}	imes1000/3600).

Do not convert a value based only on a column heading if the source itself has conflicting units. Preserve the source number and create an explicit ambiguity note (e.g. PINCHCO Case 6 MAGNETS).

## 3. Independent sensible-heat check

For a single-phase sensible stream with independently reported heat-capacity flow, temperatures and heat duty:

[
Q_{calc}=CP,|T_s-T_t|
]

[
epsilon_Q(%)=
100rac{|Q_{calc}-Q_{source}|}{max(|Q_{source}|,arepsilon)}
]

The audit uses 0.1% as a **triage threshold**, not a universal scientific tolerance:
- (epsilon_Qle0.1%): consistent with rounding for the cases reviewed.
- (0.1%<epsilon_Qle1%): flag for review.
- (epsilon_Q>1%): major inconsistency; trace the source table and units.

The tolerance must be adapted to source precision, measurement uncertainty and study context before publication.

## 4. When not to use CP·ΔT as independent validation

Do **not** call the following independent checks:
- CP was calculated from (Q/|Delta T|), then multiplied back by (|Delta T|).
- Q was calculated from CP·ΔT, then compared to CP·ΔT.
- Latent-heat / condensation / evaporation / isothermal streams for which sensible CP is not applicable.
- Crude-feed total heating load compared against process exchanger recovery only.
- An exchanger match's hot-side and cold-side duties when one side's duty was defined from the other side's rounded data.

For those cases, record the algebraic consistency, source-derived basis and independent evidence still needed.

## 5. System boundary and sign convention

- Hot process streams: negative signed duty; cold process streams: positive signed duty.
- Utility services are kept separate from process streams.
- A cold feed that passes sequentially through multiple exchangers is represented as multiple temperature segments only when the source explicitly gives segment boundaries. The segments remain one physical stream path.
- Process-to-process heat recovery, external hot utility (e.g. fired furnace), and post-HEN cooling are separate quantities.
- Do not use a system-wide energy sum until all process/utility boundaries, bypasses, flash/separation loads, losses and steam export/import are reconciled.

## 6. Source-level corrections are not authorized by mathematical mismatch alone

A failed CP·ΔT check does not tell us which field is wrong. Possible causes include transcription error, rounded values, incorrect CP, temperature measured at a different point, phase change, or a source table error. Retain the source values and log the issue. Correct a value only when a primary-source correction or author confirmation is obtained.

## 7. Known exceptions in this repository

- **PINCHCO Case 23:** C4 0.1174%, C8 0.3800%, C10 13.0444%. C10 needs source-author clarification.
- **PINCHCO Case 24:** maximum 0.00135%; consistent.
- **Zawia 2026 reformer:** maximum 0.00753%; consistent with rounding.
- **Kuwait CDU 2021:** CP fields are derived; not independent checks.
- **Azzawiya CDU 2026:** source CP is reported for the crude side; six individual duties and hot-side CP are derived. Aggregate duty is consistent with the paper.
- **6H1C preheat train:** six hot exchanger duties check against reported CP; full crude duty 192.4 MW equals 111.98 MW HEN recovery plus 80.418 MW fired-heater input (within rounding). Do not label 111.98 MW as the full cold-stream duty.
- **Case 9 Castillo:** utility-related services are explicitly flagged. Keep them out of a pure process-stream HEN unless the model boundary includes utility heat recovery.
- **Case 26 Example 1:** isothermal evaporation/condensation streams excluded from sensible-heat CP checks.


## Additional Preem HCU appendix transcription (2015)
The canonical table includes 19 HCU stream records transcribed from Table 9.1 of Cristina Murcia Mayo's Chalmers thesis (2015). The original transcription is retained in `datasets/Preem-LYR-HCU-2015-transcription/`.

- Source Tstart, Ttarget and Q are retained, with MW converted to kW for the canonical table.
- `cp_kW_per_K` is derived as Q / |Ttarget − Tstart| and is labelled `derived_from_source_Q_and_endpoint_temperatures`. It must not be interpreted as an independently measured heat-capacity flow rate.
- The printed source FCP unit is inconsistent between the table header and the thesis notation. The raw transcription preserves the source unit literally as printed.
- The source `ΔT` column (10 or 15 °C) is retained in the raw transcription and is not substituted for the endpoint temperature span.
- Pressure, mass flow, composition, phase details and exchanger matches are not supplied in these two appendix tables and remain blank/unspecified in the canonical table.
- The separate 32-row temperature-measurement table is preserved as measurement-level data; it is not expanded into additional independent process streams.
- This is a numeric transcription and standardization, not independent field validation or a complete Preem refinery dataset.


## 8. Nynas refinery 2011 transcription — source-specific QA boundary

The canonical table includes the 22 stream segments from Gunnarsson and Magnusson (2011), Table 5, for the Nynas distillation section. The source describes PI ProcessBook data supplemented by energy/mass balances, simulations and site measurements; average process data cover May–August 2010 and the common operating mode 160/220. It explicitly states that some stream data were assumed when no measurement was available or the measurement range was too wide. No row-level measured/estimated flags are available.

Source-specific exceptions:
- Streams 5A/5B/5C represent a condensing stream modelled using Aspen HYSYS. The 5B segment is the condensation interval; do not apply a simple sensible CP·ΔT check to 5B.
- Streams 10A/10B/10C and 11A/11B/11C represent steam streams condensed between ejectors. The 10B and 11B segments are the condensation intervals; exclude them from sensible CP·ΔT checks. Adjacent A/C segments are simulation-based.
- Stream 8 is multi-component condensing; the thesis says its specific heating value was solved through an energy balance over the stream. Treat its CP as source-derived, not independent.
- Stream 9 is labelled Cold in Table 5, but Figure 14 depicts stream 9 in red/hot; its temperature falls from 110 to 45 °C and its source duty is negative. The canonical role is provisionally hot, but the original table's Cold label is preserved in the raw transcription and the discrepancy requires source clarification.
- The canonical heat-capacity-flow field is calculated as published mass flow × published specific heat. It is not a directly reported CP measurement. The separate `Nynas-refinery-2011/streams/duty-reconciliation.csv` is a table-consistency screen only; it is not proof of independent measurement validation.

Do not revise source values to force the energy balance. Keep raw Table 5 values, derived CP and reconciliation results separate.


## 9. Zawiya Unit 10 CDU — published 2026 stream-table version

The nine hot/cold streams reported in Table 1 of Ali et al. (2026) are included in the canonical table. The article explicitly says the data refer to the same crude atmospheric-distillation unit previously studied by Rahouma et al. (2022).

- Table 1 reports supply/target temperatures, CP and enthalpy-change magnitude. The canonical table applies a hot-negative/cold-positive sign convention without altering the source table.
- All nine CP·|ΔT| checks pass at the printed precision. C-1 and C-2 have differences of 0.006 and 0.008 kW, attributed by the authors to displayed CP rounding.
- This is a source-table arithmetic consistency check, not validation against independent historian measurements.
- The paper reports a 374.4 kW lower hot-utility target than the earlier Rahouma et al. version, while cold-utility targets are nearly identical. This points to an unresolved data-version discrepancy. Preserve both publications separately and do not average them.
- No timestamped historian file, row-level measurement/estimate status, stream composition, mass flow, exchanger area, U-value or fouling history is supplied in this source.


## 9. Zawiya Unit 10 CDU — published 2026 stream-table version

The nine hot/cold streams reported in Table 1 of Ali et al. (2026) are included in the canonical table. The article explicitly says the data refer to the same crude atmospheric-distillation unit previously studied by Rahouma et al. (2022).

- Table 1 reports supply/target temperatures, CP and enthalpy-change magnitude. The canonical table applies a hot-negative/cold-positive sign convention without altering the source table.
- All nine CP·|ΔT| checks pass at the printed precision. C-1 and C-2 have differences of 0.006 and 0.008 kW, attributed by the authors to displayed CP rounding.
- This is a source-table arithmetic consistency check, not validation against independent historian measurements.
- The paper reports a 374.4 kW lower hot-utility target than the earlier Rahouma et al. version, while cold-utility targets are nearly identical. This points to an unresolved data-version discrepancy. Preserve both publications separately and do not average them.
- No timestamped historian file, row-level measurement/estimate status, stream composition, mass flow, exchanger area, U-value or fouling history is supplied in this source.


## 10. Shiraz Oil Refinery distillation-unit preheat section (2016)

Khorshidi et al. (2016) state that actual operating data were used to extract stream temperature and flow information, and that heat duty for each stream was calculated. The canonical table therefore preserves the source Q values while marking `duty_basis=derived_by_authors_from_operating_data`. These seven rows are counted as derived/non-independent in the audit summary, not as independent measurements of Q. The FCP·ΔT recomputation is only a consistency check against values derived by the same source.

The paper's Table I prints an `h` column with unit `kW/m²°C`; the values and unit label are retained literally in the raw transcription and not placed in the canonical overall-U field. Table III reports exchanger-level overall U in W/m²°C, areas and capital costs; these are stored separately. The study is a real refinery case as described by its authors, but no timestamped historian export or row-level measurement provenance is supplied.


## 11. Zawiya CDU 2022 / 2024 / 2026 source-version reconciliation

The original 2022 Rahouma et al. Table 1, the September 2024 Rashed et al. Table 1 and the 2026 Zawiya CDU table are archived as separate source versions. The 2024 and 2026 tables match for all nine stream temperatures, CP values and absolute enthalpy changes. The 2022 paper uses the same stream temperatures and CP values but has two material cold-stream duty inconsistencies:
- C-1 printed 17,296.8 kW vs CP·ΔT 19,308.096 kW (11.629%).
- C-2 printed 53,915.2 kW vs CP·ΔT 51,529.608 kW (4.426%).

For the other seven rows, differences are small and consistent with displayed precision. The 2022 paper explicitly states ΔH=CP(Ts−Tt), so its Q values must be treated as formula-derived, not independent calorimetric measurements. Do not overwrite or average source values. Preserve all three versions and seek an author-confirmed correction or original process material/heat-balance data.


## 12. Kaduna Refinery VDU 2021

The eight PFD-derived Table 1 streams are normalized from source units of million kJ/h and million kJ/(h K) to kW and kW/K using the factor 1000000/3600. Original source values and shifted temperatures at the initial DeltaTmin of 10 degrees C are retained in the source transcription.

The article explicitly defines enthalpy change as CP multiplied by the temperature difference. Thus the source Q values are formula-dependent. The eight CP·DeltaT residuals (all below 0.34 percent) are arithmetic consistency checks only and must not be reported as independent duty validation. No timestamped historian rows, tags, uncertainty intervals or measurement-versus-estimate flags are published.


## 11. Kaduna audit correction — 16 December 2026

The previous Kaduna VDU QA transcription contained a column-mapping error: shifted temperatures for the paper's initial DeltaTmin exercise were used where original source CP/enthalpy fields were required. The source stream table and canonical table preserve the original source values. The corrected row-level audit and `Kaduna-refinery-VDU-pinch-2021/validation/stream-duty-reconciliation.csv` now use original Table 1 CP values and unshifted supply/target endpoints. The largest recalculated arithmetic residual is approximately 0.3341%. All eight rows remain formula-derived/non-independent because the article defines enthalpy change from CP and endpoint temperatures. Shifted temperatures must be used only for pinch targeting, not for stream energy-balance checks. See `ENERGY-BALANCE-CONTROL-AND-DATA-AUDIT-2026-12-16.md`.
