# QA report — REF-X dynamic refinery preheat-train model (2022)

**Audit date:** 2026-12-17  
**Scope:** primary-source evidence, published model/network parameters and data-availability boundaries. No raw historian panel.

## Source evidence
Lozano-Santamaria and Macchietto (2022), DOI 10.1080/01457632.2021.1963537, describes the hot end of a real refinery preheat train: five physical exchangers, four double-shell units represented as nine model sections. It reports 1,240 daily-average time points, five flow indicators and seventeen temperature indicators (22 channels; 27,280 potential channel-time values if rectangular). The timestamped panel is not publicly available as a downloadable file.

## Data and model classification
- The 2022 paper's 37 exchangers across eight networks are model-comparison cases, not 37 measured refinery exchangers.
- The reported 1.4% operating-cost difference is a comparison between model workflows, not a measurement prediction error against a published historian holdout.
- Table 3 has a publisher CSV download control; the numerical source export is not archived here.
- Table 4 is displayed by the publisher as HTML; its numerical coefficients are not transcribed because the source is CC BY-NC-ND 4.0 and adaptation/redistribution rights are restrictive.
- The related 2020 Processes case describes the same hot-end refinery network. Keep the two publications linked as one evidence family.

## Disposition
**ACCEPTED** as a source-lineage, model-structure and acquisition-specification dossier.  
**BLOCKED** as a complete stream-property dataset or raw historian validation cohort. No values are inferred from plots, and no model-generated values are re-labelled as measurements.
