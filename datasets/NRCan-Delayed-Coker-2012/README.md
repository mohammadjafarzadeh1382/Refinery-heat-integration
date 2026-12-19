# Natural Resources Canada — delayed-coker Pinch benchmark (2012)

## Primary source
Natural Resources Canada / CanmetENERGY, *Pinch Analysis: For the Efficient Use of Energy, Water & Hydrogen — Oil Refining Industry: Energy Recovery at a Delayed Coker Unit* (2012). Catalogue M154-60/3-2005E-PDF; ISBN 978-1-100-19818-7. Official PDF: https://natural-resources.canada.ca/sites/nrcan/files/canmetenergy/files/pubs/delayed-coker-unit.pdf

## Critical provenance
The report explicitly states that the simplified data are an amalgamation of four different existing delayed-coker units. The example is typical of many delayed cokers but identical to none. It describes a nominal 30,000 BPD unit and is intended as a step-by-step industrial Pinch retrofit example. It is therefore a composite literature benchmark, not a single identified refinery, not a raw historian dataset, and not an independent field-validation case.

## Archived transcriptions
- published-exchanger-data.csv: 18 Table 1 records (17 exchanger services plus fired heater F1), preserving source equipment labels, duty, hot/cold stream names, supply/target temperatures and utility/process classification.
- published-utility-data.csv: Table 2 utility temperature and enthalpy segments and source utility-cost assumptions.
- published-pinch-targets.csv: Table 4 existing/target utility loads, scope and annual savings.
- published-cross-pinch-summary.csv: Table 5 cross-pinch duties and source totals.

All values are source transcriptions. No unreported stream flow rates, Cp values, compositions, exchanger areas, U values, pressure drops, or time series are inferred. In particular, Table 1 is an exchanger-service summary, not a complete canonical process-stream inventory. Several process streams appear across multiple exchanger services, so do not count exchanger rows as independent streams.

## Published operating and Pinch assumptions
- Nominal case size: 30,000 BPD.
- Process-to-process ΔTmin: 30°C.
- Process-to-steam and process-to-cooling-water ΔTmin: 10°C.
- Process-to-air-cooling ΔTmin: 15°C.
- Process pinch: 323°C; steam utility pinch: 175°C; air-cooling pinch: 35°C.
- Furnace duty: 39.51 MW, reported on target.
- Total hot demand: 42.66 MW existing; 39.51 MW target.
- Total cold demand: 69.04 MW existing; 65.89 MW target.
- Total annual utility-cost savings at targeting: CAN$1,615,000.

## Retrofit scenario, not measured operating results
The selected project set includes a new HGO steam generator (4.20 MW), using HGO product after N1 to drive the T2 reboiler (3.15 MW steam saving), and a T1-bottoms BFW preheater (2.22 MW). The report states 9.57 MW combined selected project duty, CAN$1,293,000/year credit, CAN$1,640,000 investment and 1.3-year simple payback. It describes this as about 80% of target savings. These are engineering scenario calculations, not measured post-retrofit data.

## Eligibility in this project
Suitable for:
- deterministic regression tests for heat/utility classification and Pinch target calculations;
- source-faithful reconstruction of published exchanger-service and cross-pinch tables;
- testing segmented steam utility handling (BFW sensible preheat plus latent heat);
- benchmarking arithmetic and evidence/provenance handling.

Not suitable for:
- time-series fouling model training or validation;
- independent measured energy-balance closure;
- claiming a named refinery or one of four specific plants;
- asserting that the composite HEN represents any one real unit exactly.

## Rights
The report states Crown copyright (Government of Canada, 2012). This repository stores attributed numerical table transcriptions for research traceability; no open licence or blanket redistribution permission is assumed. Review applicable Crown copyright and third-party material terms before public redistribution or commercial use.

## Source version and transcription QA
The official PDF was accessed and the relevant pages reviewed: Table 1 (printed page 12), Table 2 (page 13), Table 4 (page 16), Table 5 (page 19), and the selected-project summary (page 25). The exchanger table has 18 records, not 18 independent process streams. Utility totals and the source's own cross-pinch totals are retained as published; independent code-based reconstruction and CI validation are still pending.

Independent arithmetic checks are archived in qa-arithmetic-checks.csv. The source-reported existing utility sums (42.66 MW hot; 69.04 MW cold), target cold utility (65.89 MW), cross-pinch totals (8.88 MW steam pinch; 10.58 MW air-cooling pinch), and selected-project totals (9.57 MW; CAN$1.293 million/year credit; CAN$1.640 million investment) reconcile to the displayed precision. These checks do not constitute a full thermodynamic balance because the source is a composite and Table 1 is an exchanger-service summary, not a complete stream inventory.
- published-selected-projects.csv: Table 6 selected retrofit projects, duties, annual credits, investment and payback.
- qa-arithmetic-checks.csv: independently summed Table 1/4/5/6 arithmetic.
- Automated regression: nrcan_benchmark.py, tests/test_nrcan_delayed_coker_regression.py and scripts/run_nrcan_benchmark_regression.py.

## Automated PTA regression scope

Run from the repository root with:

```bash
python -m pytest -q tests/test_nrcan_delayed_coker_regression.py
python scripts/run_nrcan_benchmark_regression.py
```

The automated check reconciles utility totals, Table 5 cross-pinch totals and Table 6 selected-project totals. It also decomposes the 14.27 MW steam-generation load into BFW sensible and latent portions using the published 314 and 2,015 kJ/kg enthalpy increments. The corresponding steam mass flow is back-calculated, not measured or source-reported.

The PTA algorithm is run on E2 as a local two-stream exchanger-pair test at ΔTmin=30°C. Effective CP values are calculated from duty divided by each published terminal temperature span. This verifies local duty/temperature consistency and the engine's cascade calculation; it is not a full network PTA reproduction and does not establish measured CP.

Native isothermal enthalpy-segment cascade support was added in EXP-23. The EXP-22 NRCan regression remains limited to source-table arithmetic and the local E2 pair; it does not reconstruct the complete NRCan network. The source case remains a four-unit composite and is not a single refinery.

CI status note (2026-12-19): the first PTA workflow attempts for this regression (runs 50481915638 and 50481953129) failed before allocating a runner (runner_id=0; zero steps). This does not establish a code/test failure or a passing result. Hosted execution remains unverified until a runner actually executes the test steps.
