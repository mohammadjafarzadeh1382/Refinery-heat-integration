# Source and scientific-scope review — DLR CoBra high-temperature heat-pump demonstrator

**Review date:** 17 December 2026  
**Zenodo record:** https://zenodo.org/records/15862451  
**Dataset DOI:** https://doi.org/10.82481/cobra.2025  
**Version:** 1.0.0 (published 29 September 2025)  
**Creator:** German Aerospace Center (DLR)

## Associated research

- Yücel et al., design, commissioning and closed-loop operation of the CoBra high-temperature Brayton heat pump, Applied Thermal Engineering (2025), DOI [10.1016/j.applthermaleng.2025.127947](https://doi.org/10.1016/j.applthermaleng.2025.127947).
- Dynamic Modelica simulation and experimental validation of a high-temperature Brayton heat pump, Applied Thermal Engineering (2025), DOI [10.1016/j.applthermaleng.2025.126536](https://doi.org/10.1016/j.applthermaleng.2025.126536). The paper reports NRMSE of 0.12–1.46% for selected temperatures, pressures and mass-flow variables; underlying experimental data are available on request.
- Oehler et al., ASME GT2025-152419, DOI [10.1115/GT2025-152419](https://doi.org/10.1115/GT2025-152419). The evaluated operating point reports up to 55 kW heating capacity, 170 °C heat-sink delivery and COP 1.39.

## 1. Source scope and provenance

The record publishes 1-Hz sensor and actuator readings from the DLR CoBra closed-loop Brayton heat-pump demonstrator in Cottbus. The full record describes 23 test days from June 2024 through February 2025. Each test-day ZIP is described as containing a full-day CSV, test protocol, experiment summary, P&ID and overview plot. The record also provides an overview CSV and a ZIP of overview plots.

Only three representative test-day ZIPs are mirrored in this repository:

| Test day | Local archive | Zenodo table-of-contents description |
|---|---|---|
| 25 Nov 2024 | CoBra20241125.zip | 70 krpm steady-state operation, transition from non-recuperated to recuperated operation |
| 17 Feb 2025 | CoBra20250217.zip | COP sensitivity to fluid inventory at nominal 200 °C delivery temperature |
| 18 Feb 2025 | CoBra20250218.zip | Carnot-battery charging/discharging; two-hour charge and 30-minute discharge, without steady state |

These are selected examples, not the complete 23-day dataset. The three ZIPs are retained unchanged under raw/15862451/. Their Zenodo MD5 values and repository SHA-256 values are recorded in ACQUISITION-MANIFEST.csv and checked by the acquisition workflow. The selected ZIPs total 40,817,557 bytes; the complete Zenodo record is approximately 326.9 MB.

## 2. Physical system and measured quantities

CoBra is a closed-loop Brayton high-temperature heat pump using dry air as its working fluid. The demonstrator contains a two-stage radial compression system, a turbine, three shell-and-tube heat exchangers and an optional recuperator. Two secondary circuits represent the industrial heat source and heat sink. The dataset includes temperatures, pressures, rotational speeds, accelerations/derived velocities, humidity, valve positions, mass-flow readings and control/actuator signals.

The DLR facility page describes current facility capabilities and development targets; these must not be confused with performance demonstrated in every selected test. The ASME 2025 experimental paper reports up to 55 kW heating capacity and 170 °C heat-sink delivery with COP 1.39 for its evaluated operating point.

The ASME paper provides a useful measurement and calculation reference:
- type-K MIMS thermocouples, stated accuracy ±1.5 K;
- Brayton-loop mass flow: Coriolis sensor, stated average uncertainty 1.07%;
- heat-source and heat-sink mass flow: SPINDLE flowmeters, stated accuracy 0.5%;
- low-/high-pressure absolute measurement uncertainty: approximately 55.4 Pa / 346 Pa;
- reference operating point: 70 krpm compressor speed, 1.0 bara compressor inlet pressure and turbine/compressor speed ratio 66%.

These values are reference conditions from the associated paper, not automatically valid for every 2025 test day. Verify sensor tags and calibration against each test-day P&ID and protocol before calculating derived performance.

## 3. Selected test-day interpretation and documentation issues

- **20241125:** the CSV timestamps cover 25 November 2024. The embedded experiment description documents a 70 krpm test with non-recuperated and recuperated operation. It also says the final steady-state phase was interrupted after 45 minutes by an emergency shutdown. Do not treat the interrupted final segment as a complete one-hour steady state.
- **20250217:** the embedded experiment description matches the CSV date and experiment ID. It documents COP sensitivity to fluid inventory at 0.85, 1.0, 1.1 and 1.2 bar, a 200 °C delivery setpoint, and a sink mass-flow setpoint of 0.245 kg/s. Segment each inventory setpoint separately.
- **20250218:** the Zenodo table of contents labels the CSV as a Carnot-battery charging/discharging test. The CSV timestamps are 18 February 2025. However, the embedded file named Experiment_description_CoBra20250218.pdf has internal experiment ID CoBra20241218 and date 18.12.2024; its text describes a 70–80 krpm high-speed steady-state test, not a Carnot-battery test. Treat this PDF as misattached or stale. Do not use it to segment the 20250218 CSV. Retain the Zenodo table-of-contents description as the current test-purpose metadata, pending DLR confirmation.

The P&ID file is PID_CoBra20241015.pdf, a shared six-page drawing dated 15 October 2024, not a test-day-specific diagram. Text extraction finds tag BFB003 in the drawing near a flow-control symbol and the process-heat extraction section, but visual verification is still required before assigning it conclusively to the heat-sink circuit. The 20250218 protocol PDF is a one-page scanned document with no selectable text.

## 4. BFB003 sensor and correction policy

The three CSV headers contain BFB003-[Kg/s]. The tag is therefore a recorded mass-flow signal in kg/s in all three selected test days. Its per-day values and zero counts are recorded in COBRA-BFB003-QA.csv.

No primary-source November 2026 correction appendix for BFB003 has been verified in the Zenodo file list, DLR sources or associated ASME paper. The P&ID text confirms the tag exists, but does not establish a correction factor. Therefore:
- do not alter BFB003 readings;
- do not apply a guessed scale factor, offset or calibration curve;
- retain raw values and record any future DLR-authored correction as a separate, versioned transformation with source URL, date, formula and before/after checksums.

The previous unverified correction claim has been removed from the dataset README and literature index.

## 5. Research suitability

**Suitable for:**
- high-frequency thermal-system time-series and transient analysis;
- heat-pump control and operating-envelope validation;
- sensor consistency, time alignment and missing-data diagnostics;
- independent heat-source/heat-sink and Brayton-cycle energy-balance checks;
- thermal inertia and start-up/transition analysis.

**Not suitable by itself for:**
- refinery operating-data claims;
- refinery-specific fluid-property assumptions;
- direct validation of a refinery heat-exchanger network;
- treating the three selected test days as a complete 23-day campaign.

Keep CoBra in the separate process_dynamic_experimental class. It can validate general dynamic thermal methods, but it is not refinery data and must not be merged into refinery-specific training or validation splits without explicit domain labels.

## 6. Review disposition

Source provenance and physical scope reviewed. Three selected archives are checksum-verified. CSV structural and timestamp checks are complete: all three CSVs have zero missing cells, all timestamps parse and are strictly increasing, and the median sampling interval is 1 s. The 20250218 embedded experiment-description mismatch remains open. Sensor-to-P&ID mapping and energy-balance calculations remain pending. No correction has been applied.
