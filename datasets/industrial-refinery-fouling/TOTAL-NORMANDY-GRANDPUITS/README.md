# TOTAL Normandy and Grandpuits — SmartPM CDU preheat-train case studies

**Dataset ID:** TOTAL-NORMANDY-GRANDPUITS-SMARTPM-2019-2022  
**Status:** source-evidence review complete; raw historian not acquired.  
**Case boundary:** two distinct French refinery sites within one publication family. Do not treat them as one plant.

## Primary publications

1. Ishiyama, E. M., Juhel, C., Aquino, B., Hagi, H., Pugh, S. J., & Zettler, H. U. (2019). “Advanced Fouling Management through Use of HTRI SmartPM: Case Studies from TOTAL Refinery CDU Preheat Trains.” *Heat Exchanger Fouling and Cleaning — 2019*, pp. 237 onward. Proceedings PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/32_Ishiyama-et-al.pdf
2. Ishiyama et al. (2022). “Advanced Fouling Management through Use of HTRI SmartPM: Case Studies from Total Refinery CDU Preheat Trains.” *Heat Transfer Engineering*, 43(15–16), 1365–1377. DOI: [10.1080/01457632.2021.1963542](https://doi.org/10.1080/01457632.2021.1963542).

The 2019 conference paper and 2022 journal article have the same title and case-study family. They are treated as related versions, not independent refinery datasets.

## Site A — TOTAL Normandy

The source describes:
- CDU preheat train downstream of the desalter.
- Crude on tube side; heavy hydrocarbon products on shell side.
- Two parallel branches after desalter, then four parallel branches before the furnace.
- Twelve shells with tube inserts installed (this is not a claim of only twelve total shells in the network).
- Example fouling histories for E5A (crude/tube-side dominant) and E1A (heavy-product/shell-side dominant).
- Cleaning constraints: no bypass to isolate the final section; cleaning one exchanger requires shutting its branch and diverting flow.
- A generated cleaning schedule and associated savings/duty/CO₂ metrics.

**Critical qualification:** the generated Normandy cleaning schedule is explicitly for illustration and does not represent actual refinery operations. The cost/economic assumptions in the conference paper are also explicitly illustrative, not actual Normandy or Grandpuits economics.

## Site B — TOTAL Grandpuits

The source describes:
- A separate CDU crude preheat train with feed pump, booster pumps, desalter and furnace.
- Crude-side fouling as the dominant network impact.
- A comparison of E31AB plain tubes and E31CD tube-insert units; the source says their geometry and flow rates are similar, while E31CD has a hotter surface due to network location.
- Hydraulic limitation associated with pump capacity and minimum furnace-inlet pressure.
- Cleaning constraints requiring branch shutdown/flow diversion and coupled cleaning of some exchanger groups.

**Critical qualification:** the source explicitly states that the Grandpuits hydraulic simulation was preliminary and detailed results were still under validation with the refinery.

## Data availability and provenance

The SmartPM workflow connects to plant Historian data, performs data reconciliation and simulates detailed exchanger operation. However, the paper states that due to confidentiality it does not disclose plant exchanger geometry, monitoring data, physical properties or actual economic parameters. No row-level raw Historian export, timestamps, sampling cadence, tag dictionary, or cleaning work orders are included in the public paper.

The figures show historical performance and model/prediction profiles, but the figures are not raw Historian files. No plot digitization is stored here.

## Files

- `source-evidence.csv`: source-attributed facts and limits for both sites.
- `validate_source_evidence.py`: structural evidence-ledger validator.
- `QA-REPORT.md`: scientific scope, source lineage and model-readiness assessment.

Run:
```bash
python datasets/industrial-refinery-fouling/TOTAL-NORMANDY-GRANDPUITS/validate_source_evidence.py
```

**Acceptance:** industrial case-study evidence only; not raw Historian, not an independently reproducible HEN dataset, and not proof that the proposed cleaning schedules were implemented.

## 2026-12-17 chronology clarification

TotalEnergies announced on 2020-09-24 that crude refining at Grandpuits would stop in Q1 2021; its official site states that refining ceased in March 2021. The underlying SmartPM monitoring date range is not disclosed. The `2019-2022` dataset identifier refers to the 2019 proceedings / 2022 journal publication family, not a 2019–2022 continuous Historian series.

The 2019 and 2022 papers are related publication versions describing the same two distinct refinery sites (Normandy and Grandpuits). Do not count them as separate datasets or merge the two sites. The Normandy cleaning schedule is illustrative; the Grandpuits hydraulic simulation was preliminary and under refinery validation in the paper. See `QA-REPORT.md` and `literature/EORC-TOTAL-THERMOHYDRAULIC-FOULING-AUDIT-2026-12-17.md`.
