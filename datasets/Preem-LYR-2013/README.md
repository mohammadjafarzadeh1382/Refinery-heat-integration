# Preem Lysekil refinery – full-site stream extraction archive (2013 report)

## Source report
Eva Andersson, Per-Åke Franck, Anders Åsblad and Thore Berntsson (2013), *Pinch analysis at Preem LYR*, Chalmers University of Technology / CIT Industriell Energi AB.
- Public report: https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf
- Chalmers publication record: https://research.chalmers.se/en/publication/193621
- The report describes a Preem–Chalmers research cooperation and says CIT Industriell Energi carried out the data inventory.

## Why this is a priority source
This is a full-refinery data-extraction project, not a generic benchmark. The report states that process-stream data were extracted for **all streams identified on PFDs across all refinery units**, excluding service areas and the tank farm. Source material included PFDs, process-computer screen captures, studies at Preem, and present/historical process-computer data. Each refinery unit had its own worksheet, with a calculation area for each stream explaining the information and choices used to establish the stream data.

The report's underlying spreadsheet is described as containing the stream start/target temperatures, heat load and heat-exchange minimum-temperature contribution. The file and its background material are administered by CIT Industriell Energi; scanned PFDs with stream identification tags are also held there. This is the best identified candidate for obtaining a multi-unit refinery stream dataset.

## Known limitations to retain
- The inventory used stable-operation process-computer screen captures taken on 23 April 2010 and information gathered during November–December 2011.
- Some values were estimated when required instrumentation or properties were unavailable; process engineers were involved in the most important estimates and questionable values.
- The report warns of uncertainty from missing instruments, measurement accuracy, uncertain composition/physical properties, phase change, and instrument-location mismatch.
- Stream rows must retain their data-quality/provenance notes. Do not silently treat every row as a direct historian measurement.
- Heat load was calculated from flow and physical-property information; mass flow and composition are not available for every stream.

## Reported refinery-level context
The report states a net refinery heat demand of 409 MW in the studied operating case, with 167 MW of internally generated steam used in process heating and about 16.8–17 MW expanded in turbines/used for other purposes. Its unrestricted theoretical targeting gave a 199 MW minimum heat demand, equivalent to 210 MW theoretical savings. These are total-site results, not a substitute for stream-level QA.

## Acquisition status
**The underlying workbook has not yet been obtained.** This folder is a source/provenance and acquisition record, not the stream dataset itself. A formal request is prepared in `requests/01_PREEM_LYR_STREAM_DATA_REQUEST.md`.

## Contact route
The original report names CIT Industriell Energi as administrator of the stream data file and supporting background material. A current public CIT contact listing identifies Per-Åke Franck:
- `per-ake.franck@cit.chalmers.se`
- CIT Industriell Energi / Chalmers Industriteknik public contact: https://chalmersindustriteknik.se/nyheter/1-100-svenska-foretag-omfattas-av-lagen-om-energikartlaggning/

The request asks for permission, a non-confidential/anonymized extract if needed, all stream worksheets and source-quality flags, and a licence statement before any redistribution or publication.

## Use in this project
If granted, the file can provide full-refinery hot/cold stream data with unit and stream identifiers and original calculations, enabling multi-unit pinch analysis and data-quality-aware HEN optimization. It would substantially increase the number and diversity of real refinery units, but it should be treated as a historical (2010/2011) operating snapshot rather than current refinery operation.


## Additional public partial HCU source (2015)
A separate Chalmers Master's thesis by Cristina Murcia Mayo (2015), *Process Stream Data Analysis: Data Reconciliation and Gross Error Detection for Process Integration Studies*, reproduces a Preem-provided HCU source dataset in Appendix 9.1. A 19-row Table 9.1 and 32-temperature Table 9.2 transcription are stored at `datasets/Preem-LYR-HCU-2015-transcription/`. This is a **partial HCU dataset**, not the all-site 2013 `Pinch Analysis at LYR-Data` workbook and not a time series. Its source-table unit ambiguities, slash-separated readings and text-extraction caveats are documented in the transcription README.


## Link to the Swedish 212-stream case (2020)

Svensson et al. (2020), *Energies* 13(4), 958, Section 2.2 (printed pp. 6–7), explicitly cite this 2013 Preem LYR report as reference 44 and the 2014 Part II report as reference 45 (printed p. 28). This establishes that the 2020 Swedish refinery case is the same Preem LYR site lineage, not a separate refinery. The paper states that most of its 212 hot/cold stream temperatures and heat loads were collected in 2008 with process-engineer support. However, the 2013 report says its process-computer screen dumps were captured on 23 April 2010 and the inventory work was performed in November–December 2011. The site identity is established, but the 212-row set's identity with the full `Pinch Analysis at LYR-Data` workbook and its exact snapshot date remain unproven.

Acquisition consequence: prioritize one request to CIT for the full workbook and its version/history, then crosswalk stream IDs, process units, dates and row counts against the 2020 paper's 212-stream case. Do not count the 2013 and 2020 publications as independent refinery sites or merge their rows without that comparison.

2020 paper: https://www.mdpi.com/1996-1073/13/4/958


## Additional public Part II stream tables (2014)

A separately published 2014 Chalmers report, *Pinch analysis at Preem LYR II — Modifications*, is now reviewed and transcribed:
- ICR 810 Table 5: 19 stream rows.
- MHC 240 Table 6: 12 stream rows.
- Total: 31 published steady-state rows, source pages 18 and 27.
- Source PDF: https://publications.lib.chalmers.se/records/fulltext/198580/198580.pdf
- Transcriptions and QA: `part-ii-2014/`.

Part II explicitly uses the stream data collected during Part I. These 31 rows are therefore a published subset of the same historical inventory, not an independent campaign and not the full-site 2013 workbook. The report's copyright status is retained; no open redistribution licence was identified. The MHC flue-gas row is a fictional/assumed cooler for waste-heat screening, not a measured process stream. The ICR Table 5 literal `R-1802` is preserved despite narrative use of `R-8102`.

The 2020 Swedish refinery paper cites both the 2013 Part I and 2014 Part II reports, but its 212-stream set is described as collected mainly in 2008. A shared site/source family is likely; identity of the row sets is unproven. Do not double-count the reports as independent refineries.
