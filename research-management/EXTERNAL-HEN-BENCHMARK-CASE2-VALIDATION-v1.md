# External HEN benchmark validation — Xu et al. (2022), Case Study 2

**Status:** PASS — GitHub Actions run `50528173941` completed successfully on 2026-12-19. The dedicated job completed every step, including the Case 2 report generator and artifact upload. Artifact ID: `17326075870`; artifact SHA-256: `38fd954c3ef6fa51ab23cd3d9760945f3796b1c9a8a3a1f05d9d75e0409caaaf`.

## Benchmark provenance

Xu et al. (2022), *Processes*, 10(8), 1459, Case Study 2, Table 4. DOI: https://doi.org/10.3390/pr10081459. The six-stream table was transcribed to `datasets/benchmarks/Xu-2022-CaseStudy2/streams.csv`. The source-reported minimum hot utility is 10,958 kW and minimum cold utility is 0 kW at ΔTmin = 10 °C.

## Reproduction

The independent shifted-interval integration gives:

- QHmin = 10,956.8 kW; absolute difference from the displayed published target = 1.2 kW.
- QCmin = 0 kW; absolute difference = 0 kW.
- Heat recovery = 33,364.4 kW.
- Total hot duty = 33,364.4 kW; total cold duty = 44,321.2 kW.
- Energy identity residual = approximately −3.64 × 10⁻¹² kW.

The declared acceptance tolerance is ±2.0 kW for both utility targets. The small QHmin difference is retained rather than tuning the transcribed inputs to force equality. The source input SHA-256 is `c81cf46c4acaaf1d9d1b328d4aa5abc13da752a553bb67f8d41941b04a948d49`.

## Interpretation and limitations

This is a second case from the **same publication**, not an independent publication or an independent refinery site. Both benchmark cases use displayed, rounded literature inputs. Their agreement supports reproduction of published pinch targets within stated rounding tolerances; it does not validate plant measurements, raw Historian records, exchanger fouling trajectories, or field performance.
