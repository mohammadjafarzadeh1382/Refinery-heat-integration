# Alazmi et al. (2024) — Egyptian delayed-coker HEN case

**Status: source identified; stream extraction pending. Not yet a normalized PTA dataset.**

Primary source: Alazmi et al. (2024), *Thermal Science and Engineering Progress*, 55, 102913. DOI: https://doi.org/10.1016/j.tsep.2024.102913

Accessible records identify one anonymized Egyptian refinery delayed-coker unit, 29 exchanger units and approximately 36 process streams. The final journal abstract reports 4.72 MW hot-energy savings, 4.83 MW equivalent electricity savings, US$3,390,388 annual energy-cost savings, US$321,819 capital investment and 32,184 t/year CO2 reduction. These are reported retrofit-study outcomes; they are not verified post-installation measurements.

A related Springer conference chapter by overlapping authors was published online in January 2024: Shahin et al., DOI https://doi.org/10.1007/978-3-031-46491-1_53. Its abstract reports the same 29 exchangers and 36 streams, plus product flow rates (LPG 6.6, naphtha 12.1, LGO 35.6, HGO 48.9, coke 44.1 t/h). It is therefore treated as the same probable case lineage, not a second refinery. However, the chapter reports 4.8 MW hot-utility savings, US$3,128,854/year cost savings and 13,426 t/year CO2 reduction, which differ from the journal article's 4.72 MW, US$3,390,388/year and 32,184 t/year. The SSRN preprint aligns with the journal abstract on cost and CO2 and rounds the energy savings. These differences remain unresolved; preserve values by source and do not silently merge them. The preprint's year-2000 detail remains preprint-only pending full-text comparison.

## Files and provenance

- Final journal page: https://www.sciencedirect.com/science/article/pii/S2451904924005316
- Institutional metadata: https://scholarsmine.mst.edu/che_bioeng_facwork/1916/
- Related Springer chapter: https://link.springer.com/chapter/10.1007/978-3-031-46491-1_53
- SSRN preprint: https://papers.ssrn.com/sol3/Delivery.cfm/daf3b729-369b-4e14-9b09-89c6a861a940-MECA.pdf?abstractid=4829777&mirid=1
- Detailed source audit: `research-management/DELAYED-COKER-EGYPT-ALAZMI-2024-SOURCE-AUDIT-2026-12-20.md`

## Current eligibility

The source is an industrial steady-state HEN retrofit case, not a time-series fouling dataset. No stream-level CSV is included because the full text tables and figures have not yet been extracted and verified. The product mass-flow rates in the Springer abstract are product rates, not HEN stream data and must not be used to fabricate stream CP or duties. Do not use abstract-level figures as stream inputs, infer missing CP values, or claim historian/field validation.

Promotion to the normalized dataset registry requires full-text extraction, exact table/figure locators, source-unit preservation, independent duty checks and reconciliation of the complete stream inventory.


## Public-access close-out (2026-12-20)

A dedicated access/extraction close-out is recorded at:
`research-management/DELAYED-COKER-EGYPT-ALAZMI-2024-ACCESS-AND-EXTRACTION-CLOSEOUT-2026-12-20.md`.

The journal preview and SSRN abstract are accessible, but the complete SSRN PDF could not be retrieved in this pass. A third-party Scribd copy of the proceedings volume has contaminated/interleaved extraction and is not accepted as a reliable source for table transcription. The Springer record confirms chapter pages 837–849, but no attributable 36-stream table or exchanger-service table has been recovered. Accordingly, the extraction gate remains **not passed** and this case remains excluded from normalized PTA inputs. No stream values have been inferred or fabricated.
