# Delayed Coker Egyptian refinery — source and dataset eligibility audit (2026-12-20)

## Source identity

Alazmi, R. H., Gadalla, M., Wang, B., Shahin, M., Elazab, H. A., Majozi, T., & Ashour, F. (2024). “Graphical revamping of a delayed coker unit: A case study from an Egyptian refinery.” *Thermal Science and Engineering Progress*, 55, 102913. https://doi.org/10.1016/j.tsep.2024.102913

- Publisher landing page: https://www.sciencedirect.com/science/article/pii/S2451904924005316
- Institutional record: https://scholarsmine.mst.edu/che_bioeng_facwork/1916/
- SSRN preprint (26 pages; posted 2024-05-15): https://papers.ssrn.com/sol3/Delivery.cfm/daf3b729-369b-4e14-9b09-89c6a861a940-MECA.pdf?abstractid=4829777&mirid=1
- DOI is the canonical citation. The SSRN preprint is an earlier version of the same study, not a second dataset.

## Evidence verified from accessible publisher/institutional records

- The case is an Egyptian refinery delayed-coker unit; the refinery is anonymized in the accessible records.
- The journal abstract reports 29 exchanger units and approximately 36 process streams.
- The process converts vacuum residue into LPG, naphtha, light gas oil, heavy gas oil and coke.
- Journal abstract results: 4.72 MW hot-energy savings; 4.83 MW equivalent electricity savings; annual energy-cost savings of US$3,390,388; capital investment US$321,819; annual CO2 reduction 32,184 t; relative energy and carbon reductions of 11% and 13%.
- The SSRN preprint describes the unit as dating from 2000 and rounds the savings to 4.8 MW hot energy and 4.8 MW equivalent electricity. These are version/rounding differences for the same case, not independent observations. Use the final journal abstract values for citation, while preserving the preprint values only in provenance notes.
- The publisher's indexed Results snippet identifies a proposed modification replacing hot-utility exchangers E-27, E-28 and E-29 with heat integration below the pinch using stream #11.
- The article describes Pinch Analysis and a commercial simulation package among its methods. The introduction also describes the proposed graphical revamp procedure as not requiring commercial simulation packages. Until the full Methods section is inspected, do not characterize the simulation package's precise role.
- Acknowledgement in the publisher record identifies Zhejiang “Pioneer” and “Leading Goose” R&D Program 2024C04049.

## Full-text and extraction status

The publisher abstract and indexed section snippets were inspected. The 26-page SSRN preprint PDF was located but could not be retrieved for page-by-page review in this audit. Consequently, the following have **not** been verified or transcribed:
- complete stream-level table (stream IDs, hot/cold classification, supply/target temperatures, heat-capacity flow rates and duties);
- exact table/figure/page locators for the stream inventory and exchanger network;
- all utility targets, pinch temperature, ΔTmin and source energy-balance tables;
- whether the approximately 36 streams can be recovered completely and unambiguously from tables/figures;
- data availability statement and any supplementary workbook;
- raw time-series, historian tags, timestamps, fouling resistance, pressure-drop histories, cleaning events or maintenance logs.

Do not create a 36-row CSV from the abstract or infer stream values from the graphical figures. Do not treat 29 exchanger units as 29 process streams.

## Eligibility decision

**Classification: industrial steady-state HEN retrofit case; extraction pending.**

Potential use after full-text verification:
1. a second delayed-coker HEN literature case alongside the existing NRCan composite benchmark, while keeping their different provenance explicit;
2. source-faithful PTA reconstruction if the complete stream data, heat-capacity flow rates, temperature intervals and utility assumptions can be recovered;
3. a qualitative industrial retrofit example for the discussion.

Not eligible on current evidence:
- canonical stream-level PTA input;
- independent measured energy-balance validation;
- raw refinery historian or temporal fouling dataset;
- independent validation of a fouling/ML model;
- proof that the proposed retrofit was installed or that the predicted savings were measured after implementation.

## Relationship to the existing NRCan delayed-coker benchmark

Keep this Egyptian refinery case separate from `datasets/NRCan-Delayed-Coker-2012`. The NRCan report explicitly describes an amalgamation of four existing delayed-coker units and is a composite training/benchmark case, not one identified refinery. The 2024 Alazmi et al. paper describes one anonymized Egyptian refinery case. The two sources are not the same case and neither supplies raw historian evidence in the materials inspected here.

## Required next extraction gate

Before adding normalized inputs or a regression benchmark:
1. obtain a readable complete version of the final journal article or author-posted preprint;
2. inspect every relevant table and figure at full resolution;
3. transcribe the full stream inventory and exchanger-service table separately;
4. preserve source units, printed page/table/figure locators and exact source version;
5. independently recompute each duty as (Q=CP\,|T_s-T_t|) only where the source defines CP and the units support that identity;
6. reconcile stream-side and exchanger-side energy totals without forcing discrepancies to zero;
7. record all missing values as missing; do not impute CP, duty, flow or temperature;
8. add PTA regression tests only after the stream table and assumptions are independently cross-checked.

## Decision log

- 2026-12-20: accepted into the source-audit queue; not promoted to the normalized dataset registry.
- No repository stream CSV, model input, or numerical regression result is created by this audit.
