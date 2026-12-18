# Independent numerical benchmark check for PTA v0.1 — 2026-12-18

## Purpose and scope

Two externally published educational pinch-analysis examples were selected because each provides explicit hot/cold stream supply and target temperatures, heat-capacity flow rates, minimum approach temperature, and published utility/pinch targets. They are used as numerical implementation benchmarks only. They are not refinery datasets, experimental validation, or evidence of industrial performance.

## Benchmark A — NPTEL Tutorial-02, Problem 1

**Source:** NPTEL, *Tutorial-02: Problem Table Analysis*, based on Lecture 11, Problem Table Algorithm—1st Part. Problem 1, Table 1 gives seven streams and ΔTmin=10 °C; Table 4 and the accompanying extracted results report QHmin=3,025 kW, QCmin=3,575 kW, shifted pinch=35 °C, hot pinch=40 °C, cold pinch=30 °C.

Source URL: https://archive.nptel.ac.in/content/storage2/courses/103107094/module4/lecture2/Problem%20Table%20Analysis.pdf

### Input transcription

| Stream | Type | Ts (°C) | Tt (°C) | CP (kW/K) |
|---|---|---:|---:|---:|
| C1 | Cold | 10 | 45 | 120 |
| H1 | Hot | 45 | 15 | 110 |
| C2 | Cold | 50 | 85 | 5 |
| H2 | Hot | 85 | 15 | 5 |
| C3 | Cold | 10 | 75 | 25 |
| C4 | Cold | 45 | 80 | 20 |
| H3 | Hot | 40 | 10 | 120 |

### Independent calculation result

A separate interval-cascade calculation from the published stream inputs gives:

- QHmin = 3,025 kW
- QCmin = 3,575 kW
- shifted pinch = 35 °C
- hot actual pinch = 40 °C
- cold actual pinch = 30 °C

These values match the NPTEL reported targets and pinch temperatures exactly at the stated precision.

## Benchmark B — Cornell Process Design example (Towler & Sinnott data)

**Source:** Cornell University Process Design, *Pinch analysis*, Example problem. The page identifies the stream table as taken from Towler and Sinnott and gives ΔTmin=20 °C. It reports hot utility=2,900 kW, cold utility=600 kW, shifted pinch=90 °C, equivalent to hot actual=100 °C and cold actual=80 °C.

Source URL: https://design.cbe.cornell.edu/index.php?title=Pinch_analysis

### Input transcription

| Stream | Type | Ts (°C) | Tt (°C) | CP (kW/K) |
|---|---|---:|---:|---:|
| H1 | Hot | 180 | 40 | 40 |
| H2 | Hot | 150 | 60 | 30 |
| C1 | Cold | 30 | 180 | 60 |
| C2 | Cold | 80 | 160 | 20 |

### Independent calculation result

A separate interval-cascade calculation gives:

- QHmin = 2,900 kW
- QCmin = 600 kW
- shifted pinch = 90 °C
- hot actual pinch = 100 °C
- cold actual pinch = 80 °C

These values match the Cornell example's reported targets and pinch temperatures exactly.

## Reproducibility disposition

- Both benchmark input sets have explicit CP and endpoint temperatures; no heat-duty-to-CP inference is needed.
- Both were independently evaluated by interval shifting and heat cascading, rather than copied as expected outputs from the implementation.
- The two benchmark cases have been added as regression tests in `tests/test_pta_literature_benchmarks.py`. The tests assert both utility targets and all three pinch temperatures.
- The new regression tests have been committed to the research branch. GitHub Actions has not yet exposed executable step logs; therefore their execution on the repository runner remains unverified.
- These examples are institutional/educational numerical benchmarks, not peer-reviewed experimental validation. They validate the arithmetic/implementation against known examples only; they do not validate the refinery input transcriptions or the research hypothesis.

## Claim boundary

The appropriate manuscript statement is that the PTA implementation is checked against two published numerical teaching examples with explicit stream data and reported targets. Do not call these industrial validation, independent refinery validation, or experimental validation.
