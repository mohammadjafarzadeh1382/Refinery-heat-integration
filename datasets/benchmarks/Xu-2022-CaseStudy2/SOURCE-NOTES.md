# External HEN benchmark: Xu et al. (2022), Case Study 2

Source: Xu et al. (2022), *Processes*, 10(8), 1459, Section 5.2, Table 4 and accompanying text. DOI: https://doi.org/10.3390/pr10081459.

The article reports five hot streams, one cold stream, ΔTmin = 10 °C, minimum hot utility 10,958 kW and minimum cold utility 0 kW. The stream table is transcribed into `streams.csv`.

The source table reports integer-kW duties and one-decimal CP values. Recalculation from displayed CP and temperatures gives:
- Hot stream duties: 18,490.0; 3,830.6; 4,248.1; 3,172.5; 3,623.2 kW.
- Cold stream duty: 44,321.2 kW.
- The independent shifted-interval result is QHmin = 10,956.8 kW and QCmin = 0.0 kW.
- Differences from published rounded utility targets: 1.2 kW and 0.0 kW.

A ±2.0 kW acceptance tolerance is used to account for rounded CP, temperatures and duties; no values are adjusted to force agreement. This is a literature benchmark, not a refinery Historian record or a field validation case.
