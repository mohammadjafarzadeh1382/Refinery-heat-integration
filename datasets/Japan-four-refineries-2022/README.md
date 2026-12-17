# Japan four-refinery industrial fouling evidence (Kansha et al., 2022)

**Dataset ID:** JAPAN-FOUR-REFINERIES-2022  
**Status:** CLOSED FOR PUBLISHED-EVIDENCE AUDIT; RAW DATA ACQUISITION OPEN  
**Primary source:** Kansha, Y., Horikoshi, S., Kiyomoto, H., Kato, S., & Mei, X. (2022), “Fouling Management in Crude Oil Heat Exchangers using Plant Data,” *Chemical Engineering Transactions*, 94, 937–942. DOI: https://doi.org/10.3303/CET2294156  
**Full text:** https://www.cetjournal.it/cet/22/94/156.pdf  
**Detailed audit:** [JAPAN-FOUR-REFINERIES-2022-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md](../../literature/JAPAN-FOUR-REFINERIES-2022-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md)

## What is actually available

The paper reports operating-data analysis from four Japanese oil companies and four anonymized refinery sites A–D. Table 1 reports 31 data sets in aggregate: A=14, B=12, C=3, D=2. **These are source-reported case/data-set counts, not raw CSV row counts, exchanger counts, or 31 independent refinery sites.**

The companies acknowledged are Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil. The paper does not map company names to refinery labels A–D. Target equipment is the final/highest-temperature shell-and-tube crude-oil exchanger before the furnace at each site.

## Variables and model

Described plant inputs include exchanger inlet/outlet temperatures and flow rates. Overall heat-transfer coefficient is calculated as U=Q/(A·LMTD). Fouling resistance is calculated using either the conventional Rf=1/U−1/U0 or the paper's approximation Rf≈1/U. Cumulative processed crude volume since cleaning, Psum (m³), is used in Rf=a·Psum+b.

The paper's threshold is Rf,max=0.01 m²·h·K/kcal (approximately 8.6×10⁻³ m²·K/W). Quantitative cleaning-time validation covers seven threshold-crossing records from refinery A only. Option 1 has three predictions within ±10%; Option 2 has six within ±10%, with one error above ±20%. A non-monotonic Rf decrease is a documented failure case with unknown cause.

## Data and rights status

- No row-level plant historian data, raw CSV, timestamps, cadence, row counts, tag dictionary, detailed cleaning work orders, or per-case model coefficients are published in the article.
- No raw records have been acquired or committed in this repository.
- No author/company data request has been sent.
- No explicit redistribution licence for the underlying industrial data is established. Keep the extracted evidence attributed and do not represent it as raw data.
- The evidence register in `source-evidence.csv` stores source-reported facts and explicit limitations only; it does not fabricate observations.

## QA and reproducibility

Run:

```bash
python datasets/Japan-four-refineries-2022/validate_source_evidence.py
```

This checks the evidence ledger's schema, count totals, site-level counts, reported correlation magnitudes, threshold, and explicit raw-data limitations. It is source-evidence QA, not time-series/model reproduction or industrial validation.


## Cross-publication lineage note (2026-12-17)

A 2023 IEEE Sensors Journal paper by the same research group is related: Mei et al., “Data-Driven Soft Sensor for Crude Oil Fouling Monitoring in Heat Exchanger Networks,” DOI 10.1109/JSEN.2023.3317936. The relationship is recorded in the canonical literature audit. Shared authors and topic do not prove that the 2023 study uses the same four sites or all 31 source-reported cases. Keep it as a linked publication, not a second independent dataset, until site/tag/date/row overlap is established.

## Additional model limitations

- The source says IQR screening was used, but the IQR multiplier and excluded row IDs are not supplied.
- The seven-case cleaning-time assessment is from refinery A only; it is not external validation across four sites.
- The conventional Rf=1/U−1/U0 and modified Rf≈1/U definitions must remain separate.
- The 2023 related publication is not proof of new raw data acquisition.
