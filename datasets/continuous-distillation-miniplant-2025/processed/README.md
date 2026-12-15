# Processed data — not yet created

No source ZIP has been acquired into this repository, so no CSV/YAML records have been extracted, normalized or transformed. Do not create synthetic replacements or claim extracted row counts.

After source archive acquisition, store:
- exact unmodified file inventory under raw/extracted/;
- normalized time-series data and any transformations under this processed/ directory;
- file-level lineage, units, measurement-versus-derived flags, timestamp conventions and anomaly-label semantics;
- QA outputs separately under validation/.

Do not merge these laboratory mini-plant records into the refinery canonical stream table. They are a supplementary time-series / anomaly-detection resource only.
