# PINCHCO Case 24 — transcription, energy-balance and benchmark QA

**Audit date:** 2026-12-17  
**Dataset:** PINCHCO Case 24 — Crude Fractionation Unit  
**Source:** Declercq / PINCHCO, *Benchmark solutions for a crude fractionation unit*, 21-page PDF: https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf

## 1. Scope and evidence boundary

This audit checks the existing Table 24.1 process-stream and utility transcription, reconstructs the stream heat-duty arithmetic, reconciles the overall process/utility energy balance, and transcribes the published network results in Tables 24.2–24.4 and Figure 24.5. It does **not** solve the HEN superstructure again, independently regenerate exchanger matches, or establish a globally optimal network.

The case is a published steady-state heat-exchanger-network benchmark, not an operating historian dataset and not longitudinal fouling evidence. It has no time stamps, raw sensor history, cleaning events or independently measured fouling target.

## 2. Source transcription inventory

| Artifact | Coverage | Status |
|---|---|---|
| processed/streams.csv | 13 process streams: 11 hot, 2 cold; Table 24.1 | Existing transcription rechecked |
| processed/utilities.csv | Heating and cooling utilities; Table 24.1 | Existing transcription rechecked |
| processed/network-results.csv | Table 24.2, Table 24.3, Table 24.4 software area comparison, Figure 24.5 | Newly transcribed source-reported network metrics |
| processed/reduced-grid-bands.csv | 13 process streams + 2 utilities; Table 24.4 reduced-grid temperature bands | Newly transcribed source-reported grid temperatures |
| validation/stream-duty-reconciliation.csv | One independent mCp·ΔT check per process stream | Newly calculated from Table 24.1 transcription |

Source tables and results are reproduced as attributed numerical transcriptions. The 21-page original PDF is linked rather than copied into the repository. Do not redistribute transcribed material beyond the source's applicable terms without checking reuse permissions.

## 3. Process-stream arithmetic

For hot streams, ΔT = Tsupply − Ttarget. For cold streams, ΔT = Ttarget − Tsupply. The arithmetic check is Qcalc = (mCp) × ΔT.

| Check | Result |
|---|---:|
| Process streams | 13 |
| Hot / cold streams | 11 / 2 |
| Maximum absolute |Qcalc − Qsource| | 0.05 kW |
| Maximum relative residual | < 0.0014% |
| Rows with |residual| > 0.1 kW | 0 |

All 13 rows are PASS_WITH_SOURCE_ROUNDING under a 0.1 kW tolerance. The small differences are consistent with the precision to which the source reports mCp and Q; the source values have not been overwritten by calculated values.

Row-level results are in validation/stream-duty-reconciliation.csv.

## 4. Overall process / utility energy balance

Summed hot process duty = 72,249.40 kW.  
Summed cold process duty = 84,030.40 kW.  
Heating utility = 20,375.00 kW.  
Cooling utility = 8,593.98 kW.

The correct balance convention for these aggregate source duties is:

`cold_process_duty − hot_process_duty − heating_utility + cooling_utility = 0`

Calculated residual = 84,030.40 − 72,249.40 − 20,375.00 + 8,593.98 = **−0.02 kW**. This passes a 0.1 kW absolute tolerance and is consistent with the reported decimal rounding.

Do not use the opposite sign convention or interpret the 11.781 MW gross process-duty difference as a balance failure: it is balanced by heating minus cooling utility (20,375.00 − 8,593.98 = 11,781.02 kW).

## 5. Reproduction of Table 24.2 economic totals

### Utility cost

Using the utility cost assumptions in Table 24.1:

`20375 kW × 100 USD/(kW·y) + 8593.98 kW × 10 USD/(kW·y)`

= 2,123,439.8 USD/y = **2,123.4398 kUSD/y**, matching the published 2,123.44 kUSD/y after rounding.

### Investment/area cost

Using the stated cost expression already recorded in the dataset README (55 USD/(m²·y) plus 25,000 USD/(unit·y)), the Table 24.2 criss-cross area of 12,943.94 m² and 18 units give:

`12943.94 × 55 + 18 × 25000 = 1,161,916.7 USD/y`

= **1,161.9167 kUSD/y**, matching the published 1,161.92 kUSD/y after rounding.

### Total annual cost

2,123.4398 + 1,161.9167 = **3,285.3565 kUSD/y**, matching the published 3,285.36 kUSD/y after rounding.

These checks reproduce the displayed economic arithmetic; they do not independently validate the source's cost model assumptions, annualization basis, or physical exchanger sizing.

## 6. Network results transcribed

Table 24.2 records the pinch target at 210°C on MCR, 20,375 kW heating, 8,593.98 kW cooling, vertical area 13,059.61 m², criss-cross area 12,943.94 m² and a feasible unit count of 8 above plus 10 below the pinch. It reports 1,161.92 kUSD/y investment cost and 3,285.36 kUSD/y total annual cost.

The Table 24.2 subcase “split at 130°C and KERO and LVGO pushed down” lists 13,421.97 m², 9 feasible units above and 8 below the split, 1,163.21 kUSD/y investment cost and 3,286.65 kUSD/y total annual cost. The source's surrounding text also describes other intermediate/rejected topologies with 19 units and a later reduced-grid design with 29 units before smart optimization. These are different topology stages; without a complete match-level crosswalk, they must not be collapsed into one count.

Table 24.3 contains 18 rows split between no minimum approach (no EMAT) and EMAT = 10°C. Those groups are different constraints and must be compared separately. In the reported no-EMAT results, the lowest listed total cost is 3,321.53 kUSD/y at 9 splits, 17 units. In the EMAT-10°C results, the lowest listed total cost is 3,330.85 kUSD/y at 9 splits, 17 units. These are source-reported best listed results, not proof of global optimality.

The article states that more than 50 networks were within 0.5% of the optimum, while also noting that it was not clear whether the optimum had been found. Treat this as a report about the authors' search, not an independently proven global optimum.

Figure 24.5 reports an intermediate network after systematic development, re-piping and fine-tuning: 20,768 kW hot utility, 8,987 kW cold utility, 13,398 m² area, 17 units, 11 splits and 3,328.57 kUSD/y total annual cost. The following text describes further fine-tuning to 10 splits and 3,324.61 kUSD/y; this corresponds to the 10-split no-EMAT result transcribed in Table 24.3.

Table 24.4 reports reduced-grid software area metrics: Heatit 13,444.45 m², 17 units, 1,164.44 kUSD/y area cost; Designit 13,607.31 m², 29 units, 1,473.40 kUSD/y area cost. The mini-table does not state their utility or total annual cost, so those fields remain blank in the machine-readable result file.

## 7. Reduced-grid band table

The 15 rows (13 process streams plus heating and cooling utilities) from Table 24.4 are stored in processed/reduced-grid-bands.csv. The source reports rounded integer mCp values in this reduced-grid table; those values are kept separate from the more precise mCp data in Table 24.1.

The cold-stream band sequence is preserved exactly as printed, including descending temperature order, rather than silently reversing it to fit supply/target naming. Empty band cells mean that the source table has no value in that band for that stream. These are temperature band boundaries, not exchanger-match assignments.

## 8. Source inconsistencies and limitations

1. Source text discusses multiple network-generation stages with 17, 18, 19, 29 and 80 exchanger counts. These refer to different topologies or search stages and should be reconciled only against the corresponding network figures/matches; a unit count alone does not identify a network.
2. Table 24.2's 130°C split alternative lists 9 + 8 feasible units, while separate narrative passages describe other 130°C or reduced-grid topologies. Do not treat all as one case.
3. Table 24.3 reports rounded areas and costs; small differences from recalculation are retained. The validator checks reported utility + area cost against reported total within 0.02 kUSD/y.
4. EMAT 0 and EMAT 10°C rows are not directly comparable as if they were the same design constraints.
5. The source says many networks are close in annual cost and does not establish that a global optimum was found.
6. The reduced-grid table's mCp is rounded; do not overwrite the higher-precision Table 24.1 values.
7. Source utility labels/cost basis and assumptions are adopted only as a benchmark definition; their transfer to a real refinery study needs separate justification.
8. This is a steady-state HEN benchmark, not plant historian data, fouling data, or independent industrial validation.

## 9. Acceptance status

- Table 24.1 transcription arithmetic: PASS_WITH_SOURCE_ROUNDING.
- Overall process/utility energy balance: PASS (−0.02 kW residual).
- Table 24.2 utility/area/TAC arithmetic: PASS within source rounding.
- Table 24.3, Figure 24.5 and Table 24.4 metrics: TRANSCRIBED; cost component arithmetic checked by validator; topology-level reproduction not completed.
- Full HEN optimization reproduction / independent exchanger-match validation: NOT COMPLETED.
- Scientific use: eligible as an attributed steady-state algorithmic HEN benchmark; not refinery measurements or fouling validation data.

## 10. Reproducibility

Run `python scripts/validate_pinchco_case24.py`. The dedicated GitHub Actions workflow runs the same checks when Case 24 data, validation files or the script changes.

**Audit conclusion:** STRUCTURE_AND_SOURCE_TRANSCRIPTION_REVIEW_COMPLETE; STREAM_DUTY_AND_AGGREGATE_ENERGY_BALANCE_PASS; TABLE_24_2_COST_CHECK_PASS; NETWORK_RESULT_TRANSCRIPTION_COMPLETE; INDEPENDENT_NETWORK_SYNTHESIS_REPRODUCTION_PENDING; NOT_HISTORIAN; NOT_FOULING.

## Source citation

Declercq, D. / PINCHCO, *Benchmark solutions for a crude fractionation unit*, Case 24, 21-page PDF: https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf.

Related published methods cited in the source include Kim & Bagajewicz (2016), Kim et al. (2017; DOI 10.1021/acs.iecr.6b04686), Pavão et al. (2018; DOI 10.1016/j.applthermaleng.2018.07.075), Nair & Karimi (DOI 10.1021/acs.iecr.8b04490), and PINCHCO Case 21 smart optimization (DOI 10.13140/RG.2.2.26429.51683).
