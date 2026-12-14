# Dataset acquisition status

Updated after source review and benchmark-table extraction.

## Files successfully added
- PINCHCO Case 24: all 13 process stream rows and utility assumptions from Table 24.1 are in CSV form.
- PINCHCO Case 23: all 16 process stream rows and utility assumptions from Table 23.1 are in CSV form.
- Energy-balance check reports are included for both cases.

## Important validation findings
- Case 24 stream heat duties agree with (mC_p |\Delta T|) to the precision expected from rounded source values.
- Case 23 contains discrepancies that must be resolved against the original PDF and/or its underlying cited source before using affected rows: C4 (~0.117%), C8 (~0.380%), and especially C10 (~13.044%). The source values have been preserved exactly as transcribed; they have not been silently "fixed".
- For Case 23, do not treat C10 as validated until the discrepancy is explained.

## Binary source files not yet stored in this repository
- PINCHCO Case 23 PDF: https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf
- PINCHCO Case 24 PDF: https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf
- EU28 Mendeley workbook: https://data.mendeley.com/datasets/gyxjmvzbx8/1

The Case 23 and Case 24 PDF contents were readable through the research source, allowing complete transcription of their main stream tables. The binary downloads could not be transferred into the GitHub repository in this execution. The EU28 workbook is listed as an openly licensed CC BY 4.0 dataset (verify its live record before redistribution), but its binary file has not been committed.

## Sources that are papers rather than confirmed open raw datasets
- Swedish refinery: 212 streams are reported in the paper, but a complete downloadable 212-row machine-readable source file has not been verified.
- Refinery fouling study: the paper reports 61,170 time-series observations, but a public raw-data file has not been verified.
- CDU preheat-train reconciliation study: raw data availability has not been verified.
- 10SP1: benchmark reference identified; complete data extraction remains pending.

## No fabrication policy
No missing source data have been invented. Any future reconstruction or generated scenario must be labelled as reconstructed or synthetic and must include its assumptions and provenance.
