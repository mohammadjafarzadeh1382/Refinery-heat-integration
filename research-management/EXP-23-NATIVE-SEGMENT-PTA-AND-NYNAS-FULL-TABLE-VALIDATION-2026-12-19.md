# EXP-23 — Native enthalpy-segment PTA and full-table Nynas cross-validation

**Date:** 2026-12-19  
**Status:** IMPLEMENTED; hosted CI execution pending  
**Branch:** `feature/pta-engine-v0.1`

## Objective

Close three linked engineering tasks: (1) represent exact isothermal latent-heat segments without epsilon temperature spans or artificial high CP, (2) run PTA on a complete published refinery stream table rather than one local exchanger pair, and (3) compare the new cascade implementation against a separately coded reference sweep and the legacy sensible-stream API.

## 1. Native enthalpy-segment cascade

Added `pta_segments.py` and exported `EnthalpySegment`, `SegmentInputError`, and `analyze_enthalpy_segments` through the public `pta.py` module.

- Sensible segments use their finite temperature span and duty-derived segment-average CP.
- Isothermal hot segments are exact positive enthalpy jumps at (T-\Delta T_{min}/2).
- Isothermal cold segments are exact negative enthalpy jumps at (T+\Delta T_{min}/2).
- Segment IDs, segment class, utility grade, event ledger, interval ledger and energy-identity residual are retained.
- No epsilon temperature span or artificial CP is introduced.
- Utility-class segments are reported but are not automatically inserted into or excluded from the process boundary. The caller must define the thermodynamic boundary correctly before interpreting QHmin/QCmin.

A dedicated test represents the NRCan 9 barg steam generation as 1.923 MW BFW sensible heating (107→180°C) plus 12.347 MW latent heat at 180°C, totaling 14.270 MW. This is a unit/algorithm test based on the source enthalpy increments and published total duty; the mass flow remains back-calculated, not measured.

## 2. Full published refinery stream-table case

Added `nynas_pta_benchmark.py` and `scripts/run_nynas_pta_benchmark.py`. The benchmark reads all 22 rows from Gunnarsson and Magnusson (2011), Table 5, printed page 22, Nynas Gothenburg distillation section.

- All 22 source rows are retained and run as a single segment inventory.
- CP flow is calculated as published mass flow × published mass-specific Cp (kg/s × kJ/kg/K = kW/K); duties are calculated from that CP flow and the published temperature span.
- Original Hot/Cold labels are preserved in a row-level audit. Stream 9 remains a visible source-label conflict and is provisionally normalized hot from its falling temperature and negative signed duty.
- Segments 5B, 10B and 11B are retained as source-simulated high-CP finite-span proxies. They are **not** silently converted into exact isothermal segments.
- ΔTmin=10°C is a declared computational scenario, not an asserted source-reported optimum.
- Source CSV SHA-256 is embedded in the JSON report. A deterministic calculation from the archived 22 rows at the declared 10°C scenario gives QHmin=3,577.270 kW, QCmin=2,730.866 kW, hot enthalpy=15,426.578 kW, cold enthalpy=16,272.982 kW, and energy-identity residual approximately 0 kW. These are model outputs from published mass-flow/Cp inputs, not source-reported targets or measured plant performance.

This is the complete published Table 5 stream-segment inventory for the distillation-area case, not a whole-refinery stream table, not a complete HEN topology, and not a historian time series.

## 3. Independent numerical checks

Added tests for:
1. Sensible-only equivalence between the new segment engine and legacy `analyze_streams`.
2. Mixed sensible/isothermal cases compared with a separately written reference interval/event sweep in the test suite.
3. Exact isothermal hot/cold event behavior at zero approach.
4. Full 22-row Nynas cascade compared with the independent reference sweep for QHmin, QCmin, total hot/cold enthalpy and energy closure.
5. Explicit preservation of the Nynas stream-9 source-label conflict and phase-change proxy flags.

The test oracle is an independent implementation in the repository test suite, not a third-party commercial solver. No external solver equivalence or industrial measurement validation is claimed.

## CI integration

The PTA workflow path filters, compile step, full pytest step and benchmark runner now include the segmented engine and Nynas case. Run 50482562394 was created by the workflow update and is queued at report preparation time. The run was subsequently marked failed before allocating a runner; its jobs contain zero execution steps. Follow-on runs 50482681206 and 50482849404 also ended before any step executed. This is an Actions infrastructure/runner-start failure, not a test assertion result. Implementation remains NOT CI-VERIFIED.

## Scientific boundaries

- Nynas source values are mixed: published plant averages, HYSYS-simulated condensing curves, and a source-derived specific-heat value.
- Stream 9 source label conflict is unresolved; provisional role follows thermodynamic direction and remains flagged.
- 5B/10B/11B high-CP short-span proxies are not exact latent segments.
- The independent oracle validates algorithm arithmetic, not source measurement accuracy.
- No raw Historian export, timestamps, uncertainty bounds, longitudinal fouling/cleaning data, independent field validation or complete exchanger-network reconstruction is added.
- NRCan EXP-22 remains a composite of four delayed-coker units and remains limited to source-table arithmetic plus the local E2 pair.

## Reproduction

```bash
python -m pytest -q tests/test_pta_segments.py tests/test_nynas_pta_benchmark.py
python scripts/run_nynas_pta_benchmark.py --dtmin 10 --output results/benchmarks/NYNAS-2011-FULL-STREAM-TABLE.json
```
