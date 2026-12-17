# Kaduna VDU — independent PDM utility-target reconstruction

**Purpose:** independently reconstruct the minimum hot/cold utility targets using a shifted-temperature heat cascade over the eight published PFD-derived streams.

- Source: Bello and Zangeri (2021), Table 1 and Figures 3–6.
- Source PDF: https://www.iosrjen.org/Papers/vol11_issue8/Series-2/D1108022026.pdf
- Units below: million kJ/h.
- Primary basis: CP values printed in Table 1.
- Sensitivity basis: CP = published ΔH / |Tt − Ts|, which forces each stream duty to the source's rounded ΔH.
- The sensitivity basis is not an independent dataset because the paper's ΔH values are themselves defined from CP and temperature difference.

## Results

| ΔTmin (°C) | CP basis | Utility | Reconstructed | Paper target | Relative difference (%) |
|---:|---|---|---:|---:|---:|
| 10 | published_CP | hot | 41.313000 | 41.26 | 0.128454 |
| 10 | published_CP | cold | 18.169000 | 18.08 | 0.492257 |
| 10 | CP_normalized_from_published_deltaH | hot | 41.286326 | 41.26 | 0.063805 |
| 10 | CP_normalized_from_published_deltaH | cold | 18.086326 | 18.08 | 0.034988 |
| 25 | published_CP | hot | 49.668000 | 49.62 | 0.096735 |
| 25 | published_CP | cold | 26.524000 | 26.44 | 0.317700 |
| 25 | CP_normalized_from_published_deltaH | hot | 49.645467 | 49.62 | 0.051323 |
| 25 | CP_normalized_from_published_deltaH | cold | 26.445467 | 26.44 | 0.020675 |

## Interpretation

The cascade reconstruction is close to, but not identical to, the utility targets reported by the paper. The primary published-CP basis has differences arising from the limited precision of the published stream table and possibly the source model's unreported internal precision. The duty-normalized CP sensitivity is closer, but it does not provide an independent validation because it is algebraically derived from the same source CP, temperatures and ΔH.

A 0.6% screen is used only to flag gross reproduction mismatches. It is not a measurement uncertainty interval, confidence interval, or proof of the Aspen model's correctness. All residuals remain explicitly visible in the CSV.

## Source-reported targets

| ΔTmin | Hot utility | Cold utility |
|---:|---:|---:|
| 10°C | 41.26 × 10⁶ kJ/h | 18.08 × 10⁶ kJ/h |
| 25°C | 49.62 × 10⁶ kJ/h | 26.44 × 10⁶ kJ/h |

## Literature discrepancies retained

- At ΔTmin=25°C, the paper's trade-off prose on printed page 22 gives TAC = 1.662 × 10⁶ USD/year. The abstract, evaluation text and Figure 6 give 1.663 × 10⁶ USD/year. Both are retained; the 1.663 value implies a 27,000 USD/year reduction from 1.690, while 1.662 implies 28,000.
- The front matter lists Received 10 August 2021 and Accepted 05 August 2021, an internally inconsistent chronology.
- The PDF provides PFD-derived values and discusses operating/lab data and Aspen tools, but this stream table does not provide raw historian tags, timestamps, uncertainty bounds or measured exchanger duties.

## Decision

**PASS WITH REVIEW FLAGS:** the heat-cascade implementation executes and reproduces the article's order of magnitude within the explicit 0.6% screen. Differences are not silently corrected and must be discussed if the paper uses these results. This does not constitute independent plant-data validation.
