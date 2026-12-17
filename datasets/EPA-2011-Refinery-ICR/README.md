# US EPA 2011 Petroleum Refinery Information Collection Request (ICR)

## Official source
US Environmental Protection Agency, *Comprehensive Data Collected from the Petroleum Refining Sector*:
https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector

The 2011 ICR was sent to U.S. petroleum-refining facilities to collect:
1. facility questionnaire on processing characteristics and controls;
2. emissions inventories;
3. distillation-feed sampling and analysis;
4. source testing at selected refinery emission sources.

The EPA publishes non-confidential (non-CBI) compiled data and identifies individual facility submissions in federal docket documents 0064–0069. Some data submitted by refineries were designated confidential business information (CBI) and are not public. This repository does not seek or include CBI.

## Direct public files identified on EPA page
- Component 1 non-confidential compiled database (Access): https://www.epa.gov/sites/default/files/2016-06/petroleumrefineryicr_component1_non-cbi_master_copy_to_post.accdb (56.75 MB).
- Component 2 non-CBI final emission inventory (ZIP): https://www.epa.gov/sites/default/files/2016-07/petrefactualemissionshapcapotherthru20140131.zip (31.88 MB).
- Component 3 distillation-feed composition analysis: EPA page links to the non-CBI consolidated spreadsheet and a separate aggregate file that incorporates CBI data without identifying facility-specific records.
- Component 4 includes unit-specific source-test memoranda and spreadsheets for FCC, delayed coker, catalytic reformer, hydrogen plant, sulfur recovery, cooling water, fuel gas and wastewater.
- The raw facility submissions are in Regulations.gov docket EPA-HQ-OAR-2010-0682, documents 0064–0069.

## Relevance to HEN / refinery data
This is a valuable multi-refinery data source for facility/unit mapping, process configuration, crude-feed chemistry, FCC/reformer/coker context, cooling systems, and some process/control questionnaire fields. It is **not guaranteed to include complete hot/cold HEN stream tables, exchanger-level inlet/outlet histories or fouling time series**. Use it as a cross-source and unit-context dataset until individual field names and coverage have been inspected.

## Acquisition status
The official landing page and direct public file URLs have been verified. The Access/ZIP binaries and docket attachments were not downloaded in this session because the execution environment could not resolve external download hosts. This folder contains source metadata and an acquisition plan, not those raw files.

## Contact
For questions about the petroleum refining sector, EPA lists Brenda Shine:
- `shine.brenda@epa.gov`
- +1 919-541-3608

A draft request for a field crosswalk and confirmation of process variables in the public files is available in `requests/03_EPA_REFINERY_ICR_CROSSWALK_REQUEST.md`. Only publicly releasable non-CBI data should be used.


## Official component-level register
See [COMPONENT-REGISTER.md](COMPONENT-REGISTER.md) for the current EPA Component 1–4 file list, sizes, data scope, CBI boundaries and repository download status.

## Exact public EPA docket crosswalk
- `EPA-DOCKET-ITEM-CROSSWALK.csv` lists the docket IDs for each currently linked Component 1–4 public document, its artifact type, use and acquisition status.
- The Component 4 docket items include FCC 0086, Delayed Coker 0085, Catalytic Reformer 0084, Hydrogen Plant 0079, Sulfur Recovery 0080, Cooling Water 0083, Fuel Gas 0081 and Wastewater 0082.


## Verified archive correction — 17 December 2026

This section supersedes the earlier provisional statements above that the EPA binaries had not been downloaded in this session. A direct GitHub tree and acquisition-manifest inspection confirms that **15 original EPA binary files are already committed** under `datasets/raw-public-binaries/EPA/`: one Component 1 ACCDB, three Component 2 ZIP packages, and eleven docket memorandum PDFs (0074, 0076 and 0078–0086). The manifest records each file's source URL, HTTP result, byte count and SHA-256.

The Component 3 workbook itself and the separate Component 4 summary spreadsheets remain unmirrored. The two large Component 2 ACCDB files remain unmirrored. Facility submissions must be screened individually for public/non-CBI status before use. No CBI material is included.

A dataset-specific QA report is now available at `QA-REPORT.md`. The new `validate_epa_icr_archive.py` checks the 15 binary files against the manifest, verifies signatures/integrity and runs the Component 3 transcription checks. The dedicated workflow is `.github/workflows/validate-epa-icr.yml`. Its first run is pending at the time of this documentation update.

## CI verification — 17 December 2026

The dedicated EPA ICR workflow completed successfully: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49936085138 (tested commit `0d5958d99c306dda103f96d7c6b57028b8fabdab`). It verified the 15 archived EPA binary files against the acquisition manifest, checked PDF/ZIP/ACCDB signatures and integrity, validated the docket crosswalk, and ran the Component 3 CSV checks. This confirms archive integrity and transcription consistency, not missing raw historian or stream-level HEN data.


## Component 1 schema and scientific suitability

A read-only inventory of the public Component 1 ACCDB is complete. It identifies facility/process-unit context, throughput and steam-demand fields, process-heater and boiler capacity/operating fields, cooling-water flow/make-up fields and facility fuel-consumption categories. It does not expose a complete set of hot/cold process streams, exchanger-level data or historian time series.

See `component1-schema/SCIENTIFIC-SUITABILITY-REVIEW.md` for the interpretation and limitations, and `component1-schema/generated/` for the schema outputs. CI run [49959125872](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872) passed. This schema pass did not export or validate any database row values.
