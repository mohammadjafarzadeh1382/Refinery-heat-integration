# Validation outputs — pending raw archive acquisition

The source archive has not yet been downloaded. No row-level validation output is available.

The current validation gate only verifies:
- source DOI/title/version/date and declared licence;
- Zenodo archive filename and expected MD5 as metadata;
- the three process-scenario descriptions;
- the paper-described variable provenance distinctions;
- anomaly-label domains and semantics;
- explicit recording of duration and file-volume source discrepancies.

When the original ZIP is acquired, this directory must contain, at minimum:
- archive checksum/integrity and file inventory report;
- per-scenario/per-experiment row and duration inventory;
- schema/feature-description consistency report;
- timestamp and 30-second grid diagnostics;
- missingness, duplicate rows and sensor-range checks;
- anomaly-label and YAML annotation reconciliation;
- material-balance calculations by sample run, with direct-vs-derived signal provenance;
- independent QA report and CI artifact.

A successful metadata-only CI run must not be interpreted as raw file validation or a closed dataset gate.