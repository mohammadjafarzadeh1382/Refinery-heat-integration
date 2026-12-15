# Refinery heat-integration data acquisition – verified status

Status date: 15 December 2026  
Repository: https://github.com/Japharzadeh/Refinery-heat-integration

This file is the current evidence-based status of the eight requested acquisition workstreams. It separates data actually present, public summaries/transcriptions, files that are linked but not mirrored, and datasets that require permission from a third party. An article mentioning a dataset is not evidence that the underlying file has been acquired.

| Requested item | What is actually in the repository | What is still missing | Status |
|---|---|---|---|
| Full raw Preem LYR refinery workbook | 2013 report provenance; separate 2015 HCU appendix transcription (19 stream records + 32 temperature measurements) | Full 2013 all-unit workbook “Pinch Analysis at LYR-Data”, PFD tag crosswalks, supporting worksheets and original data-quality annotations | Author/CIT access required |
| Rijeka 61,170-point series | Six-channel published descriptive statistics, crude-property summaries, exchanger geometry; 5-minute sampling and study metadata | The actual timestamped 61,170-row operating series, raw + preprocessed files, imputation/outlier log and sensor/event metadata | Corresponding-author request required |
| Swedish refinery 212 streams | Site-level stream totals, 122 hot / 90 cold count and energy-target Table 1 transcription | The complete row-level 212-stream table and unit/area mapping | Author/refinery-owner request required |
| Thermophysical stream properties | Data dictionary, normalized canonical table, and source-specific property fields where reported; EPA selected feed HHV/density/API/elemental extract | Per-stream pressure, composition, phase, Cp(T), enthalpy, density/viscosity/conductivity, basis and provenance across target refinery datasets | Incomplete; source-specific requests required |
| 1,240-day refinery fouling series | 2020/2022 fouling case metadata, nine exchanger sections, geometry, deposition/removal and cleaning economics; paper describes daily averages | Timestamped daily plant measurements and associated operating/cleaning events | Author/plant permission required |
| Suez ADU stream table | Publicly reported aggregate scenario data, heat-savings/economics and source inconsistency notes | Supplementary Table S1 detailed hot/cold stream data, subject to SOPC confidentiality and permission | Plant-owner permission required |
| Primary-source PDF/Excel files | Direct source links and licensing/status register; Preem HCU appendix and open papers transcribed where permitted | Original PDF/XLSX/ACCDB/ZIP binaries not successfully downloaded and archived in this environment | Transfer blocked in this session; links documented |
| Public EPA ICR files and extraction | Official non-CBI component register; EPA Component 3 memo reviewed; selected 9-row paired Table IV-1A/IV-1B transcription added | Full Component 1 ACCDB, Component 2 ZIP/ACCDB, Component 3 Excel workbook, and full Component 4 file set | Partial extraction completed; source binaries not mirrored |

## Completed public-source extraction this pass
1. EPA Component 3: a traceable nine-record paired extract from the official non-CBI facility-average tables in the EPA 2012 memorandum is in datasets/EPA-2011-Refinery-ICR/processed/component3-feed-chemistry-selected-9-records.csv; method and limits in COMPONENT-3-EXTRACTION-NOTES.md.
2. Existing public refinery data were rechecked against their provenance: Preem HCU 2015 appendix, Swedish site summaries, Rijeka 2025 process summaries and exchanger geometry.
3. Data requests 01–07 already exist under requests/. These are drafts only. No emails have been sent and no third-party data has been received during this pass.
4. The EPA overview and public paper links are recorded. Original binary files were not imported.

## Exact boundary of what cannot be self-completed
- Full Preem, Rijeka raw series, Swedish 212-stream rows, 1,240-day measurements and Suez Table S1 are not included as public machine-readable datasets in the primary sources reviewed. Access requires an author, refinery owner, or data administrator to supply the material and approve its research/reuse terms.
- No CBI data are requested, reconstructed or included.
- The public EPA Component 3 extract is feed-level refinery chemistry/physical properties. It does not provide complete process-stream pressure, Cp(T), enthalpy, flow, exchanger duty or HEN network connectivity.
- Original PDF/XLSX/ACCDB/ZIP transfer to this session's working environment failed; therefore no binary is described as downloaded or archived. The primary-source binary register records the actual state and source links.

## Recommended sequence when external responses/files become available
1. Preserve every received original file unchanged, record source URL/provider, date, licence, byte size and SHA-256.
2. Extract into a separate processed directory; never overwrite the source binary.
3. Keep measured, estimated, calculated, reconciled, imputed and simulated values in separate provenance fields.
4. Require the data dictionary, source units, sensor IDs, timestamp basis and quality flags before normalizing time-series data.
5. Run independent stream energy balances and unit checks before adding rows to datasets/normalized/core-streams-canonical-v1.csv.


## Property-field completeness
A field-by-field source matrix is archived at datasets/normalized/THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv. It records source-reported, derived, partial, aggregate-only and unavailable fields without filling gaps with assumed values.

## Additional verification and deposited material (15 December 2026)
- The nine facility-level Component 3 examples in the EPA paired-table CSV were checked against the public memorandum Tables IV-1A and IV-1B.
- Three new machine-readable EPA Component 3 sector-level tables were committed: Table V-1 equal-weight averages/ranges (16 component rows), Table V-2 throughput-weighted averages and estimated annual throughputs (16 rows), and Table V-3 analyte-range facility counts (24 rows). These are public non-CBI aggregate results, not raw process-stream data.
- A six-variable Rijeka raw-time-series dictionary and an explicit acquisition/QA specification were added. The existing six-variable summary statistics and exchanger/crude metadata remain the only numerical Rijeka data in the repository; the 61,170 timestamped observations have not been received.
- EPA Component 3 structure and grouped totals can be checked with `datasets/EPA-2011-Refinery-ICR/validate_component3_public_extracts.py`.

**The overall acquisition is still incomplete.** No new author/refinery-owner datasets or original binary PDF/XLSX/ACCDB/ZIP files were received in this session. No access requests were sent.

## EPA public file locator update
The official EPA landing page links were followed to record specific public docket IDs. The full component-by-component artifact index is now stored in `datasets/EPA-2011-Refinery-ICR/EPA-DOCKET-ITEM-CROSSWALK.csv`. It includes the Component 1 and 2 memoranda, Component 3 memo/workbook, all eight Component 4 unit-level source-testing summaries, and the 0064–0069 facility submission range. Original binaries remain unmirrored.
