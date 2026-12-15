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

Svensson et al. (2020), *Energies* 13(4), 958, explicitly cite this 2013 Preem LYR report as reference 44 and state that most of the 212 hot/cold stream temperatures and heat loads were collected in 2008 with process-engineer support. The relationship strongly suggests a shared underlying Preem LYR stream-data source, but the public paper does not prove that the 212-row set is identical to the full `Pinch Analysis at LYR-Data` workbook.

Acquisition consequence: prioritize one request to CIT for the full workbook and its version/history, then crosswalk stream IDs, process units, dates and row counts against the 2020 paper's 212-stream case. Do not count the 2013 and 2020 publications as two independent refinery datasets until that comparison is complete.

2020 paper: https://www.mdpi.com/1996-1073/13/4/958
