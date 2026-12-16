# Primary-source review — continuous distillation mini-plant data

**Review date:** 2026-12-16  
**Dataset ID:** CONTINUOUS-DISTILLATION-MINIPLANT-2025  
**Disposition:** METADATA REVIEWED; ORIGINAL ZIP NOT ACQUIRED; PAYLOAD QA BLOCKED.

## Source identities and dates
### Data deposit
Aparna Muraleedharan, Alvaro Ferre, Justus Arweiler, Indra Jungjohann, Fabian Jirasek, Hans Hasse and Jakob Burger, *Time series data from a continuous distillation plant with and without anomalies for developing machine learning anomaly detection methods*, Zenodo, version v1.
- DOI: https://doi.org/10.5281/zenodo.17628963
- Record: https://zenodo.org/records/17628963
- Zenodo displays v1 publication date 17 November 2025, creation date 20 November 2025 and modification date 5 August 2026.
- Zenodo identifies a single ZIP, ContinuousDistillationData.zip, displayed size 3.6 MB, MD5 9d57e894374486e130ff9885cd741f7e.
- Zenodo record licence: CC BY 4.0.

### Peer-reviewed article
Muraleedharan, A., Ferre, A., Arweiler, J. et al., *Time series data with and without anomalies from a continuous distillation plant*, Scientific Data 13, Article 1369 (2026).
- DOI: https://doi.org/10.1038/s41597-026-08308-7
- Published 1 October 2026.
- The article is a later publication describing the Zenodo dataset; it is not the same version identifier as the 2025 data deposit.

## Dataset scope reported by Zenodo and the article
The Zenodo record describes 28 experiments spanning 630 hours across three process scenarios:
1. Single-component water distillation.
2. Heteroazeotropic n-butanol/water separation using two columns and a decanter.
3. Reactive distillation for polyoxymethylene ether (OME) synthesis.

The article describes operation under constant operating conditions and up to 38 sensors and 11 actuators, depending on scenario. Signals include temperatures, pressures, mass-flow-related signals, pressure differences, valve positions, actuator commands, controller/setpoint values and other instrumentation. Scenario B additionally includes offline concentration analyses by gas chromatography and Karl Fischer titration. Each experiment has metadata describing operating conditions and anomalies.

The Zenodo record says 28 experiments and 630 hours. The 2026 article's indexed Background & Summary says approximately 580 hours. A 2025 preprint table reports 12 water runs, 9 n-butanol/water runs and 7 OME runs, with durations 520, 80 and 30 hours respectively (630 hours total). These source-version statements are not silently reconciled. The archive content and exact duration must be inspected after the binary is acquired.

## Time axis and data-preparation behavior
- One row represents one 30-second time step in the published data description.
- Time values are clock times (HH:MM:SS) with no calendar date; rows in a file are consecutive.
- Startup and shutdown periods were removed, leaving records under nominally constant operating conditions, while routine disturbances, control actions and measurement variability remain.
- Scenario B uses two separate acquisition systems. The article states that timestamps were aligned to a common 30-second grid; early 20-second readings from one column were averaged within each 30-second window and stored at the beginning of that window.
- Do not concatenate separate experiment files as one chronological series without retaining scenario, operating point and experiment identifiers. Clock-time-only timestamps repeat across experiments and are not globally unique.
- The original time processing script is identified in the paper as DataProcessing v1.0, archived at https://doi.org/10.5281/zenodo.21814763. This code archive is not the data archive.

## Sensor and signal provenance
The article distinguishes direct and derived values:
- F-series signals identified as Coriolis meter readings include F104 (C1 feed), F102/F103 (C1/C2 distillates) and F101 (C1 reflux), in kg/h.
- M103 and M203 bottoms-flow signals are derived by differentiating mass balances under buffer vessels using vessel-mass readings; they are not direct flowmeter observations.
- A-series buffer-vessel mass signals are used in those balances.
- PDIC101/PDIC201 are differential-pressure measurements across reboilers and are used as proxies for reboiler liquid level, not direct level measurements.
- PDIC102/PDIC202 are differential pressures across packing.
- PIC101/PIC201 are column head pressures.
- TH settings are thermostat set temperatures/setpoints, not automatically fluid temperature measurements.
- Pump, valve, sensor and thermostat status fields are states/commands, not process response measurements.
These distinctions must be retained in any later feature inventory and data reconciliation.

## Anomaly semantics
The paper describes naturally occurring and manually induced anomalies. Common labels include binary hard-fault, soft-fault, hard-and-soft, controller-fault and all-anomaly flags. Advanced labels take values 0–3:
- 0: normal.
- 1: the cause has been induced but is not yet visible in the measured process data.
- 2: the anomaly is visible in the data.
- 3: recovery phase after the cause has been removed while effects remain visible.
Naturally occurring anomaly labels are binary. The exact CSV header names and per-file label consistency must be checked against the archive after acquisition.

Reported fault examples include feed/distillate/bottoms clogging, reboiler level instability, reboiler overheating, condenser-control or coolant failures, faulty instruments, pressure-control failures, and operator/control-system errors.

## Technical validation and measurement caveats
The article states that temperature, level and flow sensors were calibrated under manufacturer protocols. It also documents:
- Short-term weighing-scale instability causing occasional spikes in mass signals and corresponding derived flow signals.
- Bottoms flow variation can be a result of the level-control loop, not necessarily a fault.
- For sample runs, material-balance losses were approximately 7.9% in water experiments and 6.4% in n-butanol/water experiments. The authors attribute losses at this scale to withdrawn liquid samples, uncondensed vapour collected in cold traps and hold-up in buffer vessels.
These are source-reported sample-run figures, not a row-by-row correction factor. Do not normalize the dataset by applying a blanket 7.9% or 6.4% adjustment.

## Critical scientific exclusion
The article states that all included anomalies develop over minutes to hours. The dataset does not cover long-term degradation phenomena such as coking, corrosion, fouling of column internals, mechanical damage to packing, foaming, leaks or maldistribution. Startup/shutdown and transient operating phases were removed. It is an academic mini-plant dataset, not an operating refinery or a refinery exchanger network.

Accordingly:
- Accept it as an auxiliary real laboratory process time-series resource for testing parsing, sensor QA, multivariate anomaly-label handling, and time-series pipelines.
- Do not use it as evidence for refinery exchanger fouling, long-term heat-transfer deterioration, HEN retrofit performance or raw refinery Historian validation.
- Do not merge it into the canonical refinery stream table or count it as a new refinery/site/campaign.

## Acquisition status at review
Official Zenodo metadata was reachable, but the ZIP download endpoint could not be resolved from this execution environment (DNS resolution failure for zenodo.org). No archive bytes were received. The GitHub folder therefore contains source metadata, lineage and audit documents only. No checksum, extraction, file inventory, row counts, label QA or recomputed balances are claimed.

The next gate is to acquire the exact official ZIP, verify its MD5, compute SHA-256, inspect ZIP integrity and then inventory every CSV/YAML/feature-description/metadata file without modifying the source archive.
