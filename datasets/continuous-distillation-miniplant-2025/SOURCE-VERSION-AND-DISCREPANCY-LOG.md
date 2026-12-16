# Source version and discrepancy log

Review date: 2026-12-16  
Dataset: Zenodo DOI 10.5281/zenodo.17628963  
Paper: Scientific Data DOI 10.1038/s41597-026-08308-7

## Identity and chronology
- Zenodo version v1 is listed as published on 17 November 2025; record metadata lists created 20 November 2025 and modified 5 August 2026.
- The peer-reviewed Scientific Data article was published on 1 October 2026.
- Dataset record title: Time series data from a continuous distillation plant with and without anomalies for developing machine learning anomaly detection methods.
- Article title: Time series data with and without anomalies from a continuous distillation plant. These are related but not identical titles; cite both at their respective DOI/version.

## Unresolved duration discrepancy
- Zenodo record description states 28 experiments spanning 630 hours.
- The 2026 article's indexed Background & Summary text says the resulting dataset comprises around 580 hours.
- An earlier 2025 preprint version reports a Table 1 whose scenario durations sum to 630 hours (520 + 80 + 30). This supports the Zenodo metadata but does not erase the discrepancy with the 2026 journal article.
- Do not silently select one total. Record the version and wording alongside any later calculated row-duration sum. The exact duration represented by the deposited ZIP must be established after acquiring and inspecting the binary.

## Unresolved file-volume discrepancy
- Zenodo file list identifies a single ZIP, ContinuousDistillationData.zip, displayed as 3.6 MB and gives MD5 9d57e894374486e130ff9885cd741f7e.
- Separate Zenodo indexed snapshots display record-level data-volume statistics of 2.5 GB (newer snapshot) and 263.7 MB (older snapshot), while the file listing identifies the ZIP as 3.6 MB.
- These are distinct metadata observations and their relationship is not explained by the accessible record. Do not interpret either record-level statistic as the ZIP size or claim the archive has been expanded until the original ZIP is downloaded and examined.

## Download and archive status
- The official Zenodo record and file metadata were accessible and inspected.
- Direct access to the ZIP endpoint failed in this execution environment; the runtime's network error was DNS name resolution for zenodo.org. The web retrieval path also could not open the binary endpoint.
- No local archive bytes were obtained. Consequently no MD5/ZIP integrity check, no extraction, no CSV/YAML inventory, no row counts, no duplicate/timestamp checks, and no label-quality validation have been performed.
- GitHub contains metadata and audit documentation only. The raw ZIP has not been committed.
- Preserve the exact source ZIP unchanged after acquisition and record both MD5 and SHA-256. Extract only to a separate derived-data directory.

## Scientific-use boundary
The 2026 article explicitly says the data represent constant-operating-condition mini-plant records after startup/shutdown removal. It states the anomalies develop over minutes to hours and does not cover long-term degradation faults such as coking, corrosion, fouling, packing damage, foaming, leaks or maldistribution. This is therefore a real measured laboratory process dataset for multivariate anomaly-detection pipeline tests, not evidence for refinery exchanger fouling or long-horizon HEN degradation.

## Rights
Zenodo metadata specifies CC BY 4.0. Preserve author credit, dataset DOI, paper DOI and note modifications. The MIT licence mentioned in the article applies to the two cited software repositories, not to the dataset ZIP.
