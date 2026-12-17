# Provisional synchronized pressure/temperature candidate panel

Source: Zenodo 18755474, version DOI 10.5281/zenodo.18755474, CC BY 4.0.
Domain: mobile particulate-fouling test rig at Mokrá cement production plant; not a refinery.

## Join method
- Exact normalized session match within SS or TS configuration first.
- A suffix-free session may match a suffixed session only when the date/configuration has exactly one session on each side.
- Nearest timestamp only; no interpolation, no cross-session joins and no SS/TS mixing.
- Approximately 1-second temperature sessions use a 0.51-second tolerance; slower sessions use half the measured median interval plus 0.1 seconds.
- Negative pressure readings, extreme temperatures and missing values are retained with source quality flags.

## Interpretation boundary
The panel is a synchronized candidate table for exploratory pressure/temperature response analysis. Repeated pressure readings across temperature channels are not independent samples. scientific_model_training_eligible is deliberately false for every row until sensor calibration, SS/TS semantics, equipment geometry, flow, particle loading and cleaning/event history are resolved.

## Outputs
- pressure-temperature-candidate-panel-part-*.csv.gz: gzip-compressed 50,000-row shards of long-form nearest-time candidate pairs; verify against candidate-panel-manifest.json.
- session-join-summary.csv: matched session coverage and time-offset diagnostics.
- unmatched-session-inventory.csv: pressure-only and temperature-only sessions excluded from joining.
- unmatched-pressure-temperature-pairs.csv: pressure/channel pairs not matched within tolerance.
- candidate-panel-manifest.json: machine-readable provenance, join policy and limitations.
