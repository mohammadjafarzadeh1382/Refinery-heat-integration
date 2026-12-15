# Brazilian crude distillation unit — 2023 constrained Kalman fouling monitoring

## Status
The paper confirms a real industrial refinery CDU preheat-train case, but the accessible publication record does not disclose raw time-series duration, sampling cadence, row count or a public dataset repository. No raw file was found.

## Source
Apio, A., Martinelli, G.B., Trierweiler, L.F., Farenzena, M. & Trierweiler, J.O. (2023). “Fouling monitoring of a heat exchanger network of an actual crude oil distillation unit by constrained extended Kalman filter with smoothing.” Chemical Engineering Communications 210(12), 2229–2248. DOI https://doi.org/10.1080/00986445.2023.2202316
Full article: https://www.tandfonline.com/doi/full/10.1080/00986445.2023.2202316
Corresponding author listed in article metadata: Andressa Apio, andressaapio@hotmail.com.

## Data interpretation
The study explicitly addresses lack of some process measurements and incomplete knowledge of oil physical/chemical properties. A constrained Kalman filter with smoothing estimates unavailable measurements and fouling resistance.

For independent validation, request:
- original measured tags only;
- a separate mask identifying unavailable/missing tags;
- Kalman-estimated values in a separate file;
- the observed/estimated distinction for every variable;
- timestamps, units, sampling frequency, process events and cleaning history.

Never treat Kalman-estimated measurements as raw plant Historian observations.
