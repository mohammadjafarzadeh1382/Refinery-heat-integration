# Kuwait refinery CDU crude-oil preheat train (2021)

## Primary source

Ibrahim H. Alhajri, Mamdouh A. Gadalla, Omar Y. Abdelaziz and Fatma H. Ashour (2021), “Retrofit of heat exchanger networks by graphical Pinch Analysis – A case study of a crude oil refinery in Kuwait,” *Case Studies in Thermal Engineering*, 26, 101030. DOI: https://doi.org/10.1016/j.csite.2021.101030.

- Official article: https://www.sciencedirect.com/science/article/pii/S2214157X21001933
- Open access under Creative Commons Attribution 4.0 (CC BY 4.0).
- Scope: a real Kuwait refinery CDU preheat train; article describes Kuwaiti crude API 32 and approximately 170,000 bbl/day for the preheat-train context. A separate >400,000 bbl/day capacity statement appears earlier in the article without an explicit scope reconciliation; see the scientific review.
- Source tables: Appendix Table A1 (crude assay), A2 (existing exchangers), A3 (CDU process streams), Table 1 (energy targets), Tables 3 and 4 (retrofit area / capital cost).

## Archived and processed content

- processed/streams.csv — eight hot process streams plus one crude-feed path represented by four sequential stages (HEN1, HEN2, HEN3 and fired furnace). The four crude rows are stages of one feed path, not four independent cold streams.
- processed/exchanger-matches.csv — all 19 existing exchanger records from Table A2, including both parallel-train records.
- processed/pinch-crossing-bottlenecks.csv — six equipment records identified in Table 2 as crossing/partly crossing the pinch (E1/E2/E3, C1/C2 and E0).
- processed/cooling-utility-inventory.csv — individual C1/C2 cooler duties and a separate unallocated C3-C6 aggregate residual; no individual values are invented for C3-C6.
- processed/crude-assay-tbp.csv — all 16 liquid-volume / true-boiling-point pairs from Table A1; original °F retained and °C derived.
- processed/energy-targets.csv — Table 1 hot/cold utility targets and potential savings at ΔTmin 12.5–30°C.
- processed/retrofit-results.csv — current operation and two retrofit alternatives.
- processed/limited-retrofit-area-cost.csv — nine detailed area and cost records from Table 3.
- processed/extensive-retrofit-area-cost.csv — fifteen detailed area and cost records from Table 4; repeated rows are retained in source order.

## Stream data and modelling notes

The source reports stream supply/target temperatures and enthalpy changes in MW, but does not publish an independent CP column in Table A3. This repository calculates interval-average CP as |ΔH|/|ΔT| and labels it as derived. The paper describes its graphical method as accounting for variable heat-capacity flow, so constant CP per tabulated temperature interval is a simplifying segment average.

A 17 December 2026 re-audit corrected two previously stored derived fields:
- H8: 0.12810 → 0.12795 MW/K.
- C1-HEN1: 0.57921 → 0.58020 MW/K.

The Table A3 temperature and enthalpy values were not changed. Prior derived values and exact differences are preserved in validation/derived-cp-reconciliation.csv. See validation/QA-REPORT.md.

The crude feed is heated in HEN1, passes through a desalter, is heated further in HEN2, then the flash drum separates vapours before the liquid enters HEN3, followed by the fired furnace. The article reports a flash vapour fraction of 7.5 wt%. The crude feed is split into two parallel trains.

The correct heat-recovery boundary is HEN1-HEN3 crude preheat (160.61 MW), excluding the fired furnace, plus total current cooling duty (75.50 MW). The eight hot process streams sum to 236.23 MW; this aggregate reconciliation leaves 0.12 MW residual (0.0508% of the hot sum), subject to source rounding. Separately, the Table A2 19 exchanger-load inventory sums to 158.61 MW, 2.00 MW below the Table A3 HEN1-HEN3 demand; this cross-table difference remains unresolved and is not forced to zero. See validation/aggregate-energy-reconciliation.csv and validation/SOURCE-DISCREPANCY-REGISTER.md.

## Source-reported targets and retrofit

At existing ΔTmin=12.5°C, hot and cold utility targets are 68.07 MW and 50.66 MW. The pinch temperatures are 135.8°C (hot) and 123.3°C (cold).

The limited retrofit relocates E1, adds a new exchanger in Train 1 and reports furnace duty reduction from 93 to 89 MW, annual operating savings USD 783,360, total capital USD 443,763 and payback 0.57 years. The extensive retrofit adds New 1, New 2, E1+ and E1++, relocates E1 and modifies Train 2; reported furnace savings are 10.38 MW, annual operating savings USD 2,032,819, capital USD 1,774,598 and payback 0.87 years.

The detailed cost tables were independently summed:
- Table 3 row-cost sum equals the reported USD 443,763 total. Two additional-area entries differ by 1 m² from subtraction of the displayed rounded new and existing areas.
- Table 4 row-cost sum equals USD 1,774,514, USD 84 below the USD 1,774,598 total stated in the body text. The discrepancy and repeated equipment entries are preserved, not silently corrected.

## Validation and scientific suitability

Run the reproducible validators:
- python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_cdu.py
- python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_retrofit_costs.py

GitHub Actions workflow: .github/workflows/validate-kuwait-cdu.yml.

The dataset is highly relevant for published CDU HEN retrofit benchmarking, exchanger-match reconstruction, Pinch / graphical retrofit algorithm regression, utility targeting and retrofit economics. It is not a raw historian export, does not contain longitudinal fouling/cleaning data, and does not provide complete exchanger hydraulic/performance parameters or uncertainty bounds. CP values are derived interval averages, not independent measurements.

The publisher page lists a separate 44 KB supplementary Word document, but its external endpoint was not retrievable in this acquisition pass. The Appendix A1 assay is directly visible in the article and has been transcribed.

Table 2 also identifies six pinch-crossing bottlenecks: E1 (5.45 MW), E2 (6.34 MW), E3 (1.81 MW), coolers C1 (3.24 MW) and C2 (21.27 MW), and E0 (19.27 MW). These are separate from the complete Table A2 inventory; E0c is a parallel A2 record but is not explicitly named in Table 2.

The article has two additional text discrepancies: >400,000 bbl/day vs about 170,000 bbl/day for the studied CDU; and one sentence says 356°C after the furnace while Table A3/repeated text state 365°C. Canonical Table A3 remains 365°C; see validation/SOURCE-DISCREPANCY-REGISTER.md.

See SCIENTIFIC-SUITABILITY-REVIEW.md and validation/ for detailed source/derived distinctions and discrepancy registers.

## Licence and citation

The paper is open access under CC BY 4.0. Attribute Alhajri et al. (2021), preserve the DOI and article URL, and retain this licence note when redistributing transcriptions.
