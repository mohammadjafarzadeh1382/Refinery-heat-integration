# Processed data and derived QA outputs

No normalized or transformed time-series dataset has been created. The original CSV/YAML files remain inside the immutable source ZIP under `datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/`.

Derived audit/profiling outputs are written separately under `../validation/`, including:
- CSV file and column profiles;
- timestamp precision / interval tables;
- duplicate and label-domain flags;
- YAML structure, extracted anomaly event and experiment-condition metadata;
- anomaly event-to-CSV candidate crosswalk and advanced phase profile;
- scenario coverage summary and archive integrity manifest.

These outputs are metadata and QA derivatives, not a normalized process-time-series export. No row has been removed or imputed; no sensor signal, timestamp, label, material balance or synthetic replacement data has been generated.

Do not merge these laboratory mini-plant records into the refinery canonical stream table. They are an auxiliary time-series / anomaly-detection resource only.
