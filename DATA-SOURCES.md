# Dataset and source register

## 1. PINCHCO Case 24 – Crude Fractionation Unit
- Source PDF (21 pages): https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf
- Source table: Table 24.1, PDF page 1.
- 11 hot and 2 cold process streams.
- Repository files: `datasets/PINCHCO-Case-24-Crude-Fractionation/processed/streams.csv` and `processed/utilities.csv`.
- Fields: supply/target temperature, duty, shift, corrected U*f, heat-capacity flow rate, utilities and cost assumptions.
- Source reports pinch at 210 °C (MCR), heating 20,375 kW, cooling 8,593.98 kW, and criss-cross area 12,943.94 m².
- Status: complete Table 24.1 transcription committed; validation/reproduction pending; original PDF binary not committed.

## 2. PINCHCO Case 23 – Bandar Imam Aromatics Plant
- Source PDF (13 pages): https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf
- Source table: Table 23.1, PDF page 1.
- 6 hot and 10 cold process streams.
- Repository files: `datasets/PINCHCO-Case-23-Bandar-Imam/processed/streams.csv` and `processed/utilities.csv`.
- Utilities: flue gas, steam and cooling water.
- Source describes the existing Bandar Imam plant case as studied as a grass-roots project with simplifying assumptions.
- Status: complete Table 23.1 transcription committed; validation/reproduction pending; original PDF binary not committed.

## 3. Swedish oil refinery – 212 thermal streams
- Paper: https://www.mdpi.com/1996-1073/13/4/958
- Reported: 90 cold + 122 hot streams. Most exchanger temperatures and heat loads were collected in 2008 with refinery process engineers. Aggregate cold load 1,226 MW; hot load 1,372 MW.
- Status: article identified; complete machine-readable 212-row table has not been verified or committed.

## 4. EU28 Industrial Process and Waste Heat Data (Mendeley/TNO)
- Landing page: https://data.mendeley.com/datasets/gyxjmvzbx8/1
- DOI: https://doi.org/10.17632/gyxjmvzbx8.1
- Public file identified: Dataset_Industrial_Process_and_Waste_Heat.xlsx, 81.4 KB.
- Mendeley reports SHA-256: c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e; license CC BY 4.0.
- Workbook covers paper, chemical, refinery and food sectors and includes references.
- Status: public XLSX verified on landing page, but binary has not yet been committed.

## 5. Refinery preheat-train fouling time series (2025)
- Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/
- DOI: https://doi.org/10.3390/s25164936
- Paper reports 61,170 historian observations sampled at five-minute intervals and six core temperature/flow variables.
- Status: raw public 61,170-row download not verified.

## 6. CDU preheat-train topology and data reconciliation
- DOI: https://doi.org/10.1016/j.applthermaleng.2018.10.081
- Status: industrial measurements described in paper; raw public file not verified.

## 7. Crude-oil preheat train with exchanger geometry
- Research record: https://www.research.manchester.ac.uk/portal/en/publications/data-reconciliation-and-gross-error-detection-in-crude-oil-preheat-trains-undergoing-shellside-and-tubeside-fouling-deposition(62399225-f144-412d-8ae6-423c30b7a4bd).html
- Status: paper identified; exact data tables and redistribution rights need checking.

## 8. 10SP1 benchmark
- Original reference: https://doi.org/10.1002/aic.690190615
- PINCHCO downloads page: https://pinchco.org/en/pinch-analyse/downloads.aspx
- Status: reference identified; structured extraction pending.

## Acquisition policy
A paper URL is not the same as a raw dataset. Verify licenses and checksums before committing third-party binaries. Do not redistribute PDFs unless publisher/author terms permit.
