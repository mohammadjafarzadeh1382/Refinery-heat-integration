# PTA engine v0.1.0

The repository-root \`pta.py\` implements the constant-CP sensible-heat Problem Table Algorithm. It reports interval heat balances, the heat cascade, minimum hot/cold utility, heat recovery, and internal pinch candidates/zones. It is not an HEN network synthesizer or a fouling simulator.

## Reproduce the reference cases

From the repository root:

\`\`\`bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m compileall -q pta.py tests scripts
python scripts/run_pta_reference_cases.py
\`\`\`

The case runner verifies the Git blob SHA-1 of each source CSV before calculating. It writes a combined JSON batch containing seven runs (one Shiraz baseline, five Zawia reformer ΔTmin sensitivity runs, and one Zawiya CDU case at ΔTmin=20 °C), a summary CSV and a SHA-256/Git-blob provenance manifest under \`results/pta/\`.

## Run an individual case

\`\`\`bash
python pta.py \\
  --input datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv \\
  --dtmin 22.3 \\
  --case-id SHIRAZ_DISTILLATION_2016 \\
  --source-ref 'Khorshidi et al. (2016), Table I, printed p.1270' \\
  --output results/pta/shiraz-dtmin-22_3.json
\`\`\`

The CSV reader detects the archived Shiraz and Zawia header variants. Required fields are stream ID, role, supply temperature, target temperature and CP. Blank or invalid required fields stop the run; values are not imputed. The output schema is \`schema/pta_output_schema.json\`.

## Method and claim limits

Hot stream temperatures are shifted down by \`ΔTmin/2\`; cold streams are shifted up by the same amount. Intervals are processed from highest to lowest shifted temperature. For each interval:

\`ΔH = (ΣCP_hot − ΣCP_cold) × ΔT_interval\`

The initial heat cascade is zero. \`QHmin\` is the minimum non-negative correction needed to keep the cascade from going below zero; \`QCmin\` is the final corrected cascade. Pinch candidates are internal zero-cascade boundaries with both shifted composites present. A terminal zero alone is not called a pinch. A flat zero-cascade overlap is reported as a pinch zone.

The engine is restricted to constant-CP sensible-heat streams. It does not infer CP from Q and ΔT, impute missing properties, or reconstruct phase-change enthalpy curves. Published case runs are algorithmic reproductions from transcribed tables, not raw historian analyses or independent sensor validations. See \`research-management/PTA-IMPLEMENTATION-AND-CASE-RUN-REPORT-2026-12-18.md\` for results and caveats.
## NRCan delayed-coker regression

The composite NRCan 2012 case has a dedicated automated table/utility regression. Run:

```bash
python -m pytest -q tests/test_nrcan_delayed_coker_regression.py
python scripts/run_nrcan_benchmark_regression.py
```

The test reconciles published utility, cross-pinch and selected-project totals; checks segmented 9 barg steam enthalpy accounting; and exercises PTA on the local E2 exchanger pair at ΔTmin=30°C. E2 effective CP values are derived from published duty and terminal temperatures, not measured. This is not a whole-network PTA reproduction. EXP-23 subsequently added a native isothermal enthalpy-segment cascade API. The EXP-22 regression itself remains a source-table arithmetic and local E2 pair test, not a whole-network PTA reproduction.

Hosted CI note: NRCan regression runs 50481915638 and 50481953129 failed before runner allocation (runner_id=0, no steps). The implementation is not CI-verified yet.


## Native enthalpy-segment API

The companion module `pta_segments.py` is exposed through `pta.py` as `EnthalpySegment`, `SegmentInputError` and `analyze_enthalpy_segments`. It supports both finite-span sensible segments and exact isothermal enthalpy jumps. Hot latent heat is applied at the hot shifted temperature; cold latent demand is applied at the cold shifted temperature. No artificial epsilon temperature span or very large CP is used.

Example:

```python
from pta import EnthalpySegment, analyze_enthalpy_segments

segments = [
    EnthalpySegment("BFW_SENSIBLE", "cold", 107, 180, 1923.0,
                    segment_class="utility", utility_grade="9_barg_steam"),
    EnthalpySegment("STEAM_LATENT", "cold", 180, 180, 12347.0,
                    segment_class="utility", utility_grade="9_barg_steam"),
]
result = analyze_enthalpy_segments(segments, delta_T_min_C=10)
```

The example is an enthalpy-accounting test for the published 14.270 MW 9 barg steam-generation duty. Utility-class segments are preserved as part of the supplied thermodynamic boundary; callers must decide whether they belong inside the process composite before interpreting process QHmin/QCmin.

## Full-table refinery regression

The Nynas 2011 distillation-area benchmark runs all 22 published Table 5 segment rows through the new engine. It preserves the original source labels and flags stream 9's Hot/Cold conflict. Three short-span high-CP records (5B, 10B, 11B) remain finite-span source-simulated proxies and are not represented as exact isothermal latent segments. The 10°C approach is an explicit computational scenario, not a source-reported optimum.

Run:

```bash
python -m pytest -q tests/test_pta_segments.py tests/test_nynas_pta_benchmark.py
python scripts/run_nynas_pta_benchmark.py --dtmin 10
```

The test suite compares the new implementation with the legacy sensible-stream API and a separately coded reference cascade/event sweep. This is numerical implementation cross-checking, not third-party solver equivalence or independent field validation. See `research-management/EXP-23-NATIVE-SEGMENT-PTA-AND-NYNAS-FULL-TABLE-VALIDATION-2026-12-19.md`.
