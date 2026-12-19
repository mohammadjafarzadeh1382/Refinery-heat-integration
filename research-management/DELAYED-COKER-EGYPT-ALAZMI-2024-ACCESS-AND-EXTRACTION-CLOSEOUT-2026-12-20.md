# Egyptian delayed-coker case — public-access and extraction close-out (2026-12-20)

## Purpose

This note closes the current public-source retrieval pass for the Alazmi et al. Egyptian delayed-coker HEN case and its related Shahin et al. Springer chapter. It distinguishes what can be verified from public metadata/abstracts from what remains unavailable for defensible stream-level transcription.

## Sources and access attempts

### 1. Final journal article

Alazmi et al. (2024), *Thermal Science and Engineering Progress*, 55, article 102913. DOI: https://doi.org/10.1016/j.tsep.2024.102913.

- ScienceDirect article preview is accessible at https://www.sciencedirect.com/science/article/abs/pii/S2451904924005316.
- The accessible publisher preview includes the complete abstract, visible Introduction, and selected section snippets. It explicitly offers organizational access or PDF purchase for the full article.
- The accessible Introduction states that the graphical procedure is intended to avoid commercial simulation packages; the Research Method snippet nevertheless mentions a commercial simulation package. Its exact role cannot be resolved from snippets, so no claim is made about whether it generated, checked, or merely supported the process model.
- The Results snippet identifies modification #1: hot-utility exchangers E-27, E-28 and E-29 are proposed to be replaced by below-pinch integration with stream #11. This is a proposed retrofit, not evidence that the retrofit was installed.
- The visible publisher text does not expose the stream inventory, exchanger-service table, utility target table, or full figures.

### 2. Author-posted SSRN preprint

Alazmi et al., SSRN 4829777, 26 pages, posted 15 May 2024:
https://papers.ssrn.com/sol3/Delivery.cfm/daf3b729-369b-4e14-9b09-89c6a861a940-MECA.pdf?abstractid=4829777&mirid=1

- The SSRN landing/search record exposes the abstract and bibliographic metadata, including the 29-unit/about-36-stream description and the preprint-only statement that the unit dates from 2000.
- Direct PDF retrieval was attempted in this pass but did not succeed. The PDF could not be inspected page by page.
- The abstract is not a substitute for the 26-page article. No stream values, table numbers, figure labels, page locators, or raw data are transcribed from it.

### 3. Related Springer chapter

Shahin et al. (2024), “Maximizing Energy Efficiency in Petroleum Refining: Case Study—Delayed Coker Unit in an Egyptian Refinery,” pp. 837–849, DOI https://doi.org/10.1007/978-3-031-46491-1_53.

- The Springer chapter record and abstract metadata confirm the bibliographic identity and page span.
- A third-party Scribd upload of the entire proceedings volume was located. Its page extraction is visibly contaminated/interleaved with unrelated text and does not provide a reliable, continuous chapter transcription. The upload itself identifies the material as © Springer Nature under exclusive license and “All Rights Reserved.” It is not treated as an authoritative source, is not used to transcribe tables, and is not copied into this repository.
- The proceedings table of contents locates the chapter start at printed page 837. The available, reliably attributable public material does not expose the chapter's stream-level table or a verifiable table/figure/page locator within pp. 837–849.
- The chapter abstract's product rates remain product rates only; they cannot be transformed into the 36 HEN process streams.

## Evidence that can be retained

| Item | Verifiable evidence | Use limit |
|---|---|---|
| Case identity | One anonymized Egyptian delayed-coker case; 29 exchanger units; about 36 process streams | One probable research lineage across chapter, preprint and journal article; not three cases |
| Product rates | Chapter abstract: LPG 6.6, naphtha 12.1, LGO 35.6, HGO 48.9, coke 44.1 t/h | Product material balance context only; not HEN stream mass flow |
| Journal outcomes | 4.72 MW hot-energy savings; 4.83 MW equivalent electricity savings; US$3,390,388/y cost savings; US$321,819 capital; 32,184 t/y CO2 reduction | Reported study outcomes, not independently measured post-installation results |
| Chapter outcomes | 4.8 MW hot-utility savings; US$3,128,854/y cost savings; 13,426 t/y CO2 reduction | Preserve as chapter-version figures; discrepancy unresolved |
| Preprint outcomes | 4.8 MW hot-energy and equivalent-electricity savings; US$3,390,388/y cost; US$321,819 capital; 32,184 t/y CO2 reduction | Earlier version of the journal study, not independent evidence |
| Retrofit detail | E-27/E-28/E-29 proposed replacement and below-pinch integration with stream #11 | Proposed modification only; no installation/commissioning evidence |

## Extraction gate outcome

**Not passed.** The current public-access pass does not provide a readable, attributable full text containing the stream-level input data. Therefore:

- No 36-row process-stream CSV is created.
- No exchanger-service dataset is created.
- No CP, duty, inlet/outlet temperature, ΔTmin, pinch temperature, QHmin or QCmin is inferred.
- No energy-balance reconciliation or PTA reproduction is claimed for this Egyptian case.
- No raw Historian, time-series fouling, pressure-drop, cleaning-event or maintenance dataset is claimed.
- The case remains a literature-based industrial steady-state retrofit example with stream extraction pending.

## What would close the remaining gap

One of the following is required:
1. a legitimate readable copy of the complete journal article and Springer chapter, supplied by the user or obtained through institutional/publisher access; or
2. author-supplied stream/exchanger tables and clarification of the chapter-versus-journal outcome discrepancies.

Once obtained, the next audit must transcribe stream inventory and exchanger services separately, preserve source units and printed locators, recompute duties only where source definitions permit, and compare the chapter, preprint and final article row by row. Do not populate missing cells from product rates or figures without legible numerical labels.

## Sources inspected

- ScienceDirect publisher preview: https://www.sciencedirect.com/science/article/abs/pii/S2451904924005316
- SSRN preprint record/PDF endpoint: https://papers.ssrn.com/sol3/Delivery.cfm/daf3b729-369b-4e14-9b09-89c6a861a940-MECA.pdf?abstractid=4829777&mirid=1
- Springer chapter: https://link.springer.com/chapter/10.1007/978-3-031-46491-1_53
- Institutional article record: https://scholarsmine.mst.edu/che_bioeng_facwork/1916/
