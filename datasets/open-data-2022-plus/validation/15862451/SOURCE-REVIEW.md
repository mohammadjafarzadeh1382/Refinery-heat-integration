# Source and scientific-scope review — DLR CoBra high-temperature heat-pump demonstrator

**Review date:** 17 December 2026  
**Zenodo record:** https://zenodo.org/records/15862451  
**Dataset DOI:** https://doi.org/10.82481/cobra.2025  
**Version:** 1.0.0 (published 29 September 2025)  
**Publisher/creator:** German Aerospace Center (DLR)  
**Associated design/commissioning paper:** Yücel et al., *Design, commissioning and closed-loop operation of a high-temperature Brayton heat pump — CoBra*, Applied Thermal Engineering (2025), DOI https://doi.org/10.1016/j.applthermaleng.2025.127947.  
**Associated experimental-performance paper:** Oehler et al., ASME GT2025-152419, DOI https://doi.org/10.1115/GT2025-152419.

## 1. Source scope and provenance

The record publishes 1-Hz sensor and actuator readings from the DLR CoBra closed-loop Brayton heat-pump demonstrator in Cottbus. The full record describes 23 test days from June 2024 through February 2025. Each test-day ZIP is described as containing a full-day CSV, test protocol, experiment summary, P&ID and overview plot. The record also provides an overview CSV and a ZIP of overview plots.

Only three representative test-day ZIPs are mirrored in this repository:

| Test day | Local archive | Main purpose in the source table |
|---|---|---|
| 25 Nov 2024 | CoBra20241125.zip | 70 krpm steady-state operation, transition from non-recuperated to recuperated operation |
| 17 Feb 2025 | CoBra20250217.zip | COP sensitivity to fluid inventory at a nominal 200 °C delivery temperature |
| 18 Feb 2025 | CoBra20250218.zip | Carnot-battery charging/discharging; the discharge phase does not reach steady state |

These are selected examples, not the complete 23-day dataset. The three ZIPs are retained unchanged under raw/15862451/. Their Zenodo MD5 values and repository SHA-256 values are recorded in ACQUISITION-MANIFEST.csv and checked by the acquisition workflow. The selected ZIPs total 40,817,557 bytes; the complete Zenodo record is approximately 326.9 MB.

## 2. Physical system and measured quantities

CoBra is a closed-loop Brayton high-temperature heat pump using dry air as its working fluid. The demonstrator contains a two-stage radial compression system, a turbine, three shell-and-tube heat exchangers and an optional recuperator. Two secondary circuits represent the industrial heat source and heat sink. The dataset includes temperatures, pressures, rotational speeds, accelerations/derived velocities, humidity, valve positions, mass-flow readings and control/actuator signals.

The DLR facility description gives design/development targets and current facility capabilities; these must not be confused with performance demonstrated in each selected test. The ASME 2025 experimental paper reports up to 55 kW heating capacity and 170 °C heat-sink delivery with COP 1.39 for the operating conditions it evaluates.

The ASME paper provides a useful measurement and calculation reference:
- thermocouples: type-K MIMS, stated accuracy ±1.5 K;
- Brayton-loop mass flow: Coriolis sensor, stated average uncertainty 1.07%;
- heat-source and heat-sink mass flow: SPINDLE flowmeters, stated accuracy 0.5%;
- low-/high-pressure absolute measurement uncertainty: approximately 55.4 Pa / 346 Pa;
- the reference operating point uses 70 krpm compressor speed, 1.0 bara compressor inlet pressure and a turbine/compressor speed ratio of 66%.

These values are reference conditions from the associated paper, not automatically valid for every 2025 test day. Verify sensor tags and calibration against each test-day P&ID and protocol before calculating derived performance.

## 3. Selected test-day interpretation

- **20241125:** a steady-state test at 70 krpm with non-recuperated and recuperated operation. Segment the two modes separately and exclude the transition interval from steady-state comparison.
- **20250217:** sensitivity of COP to fluid inventory at nominal 200 °C heat delivery and several inventory pressures. Treat each inventory setpoint as a separate operating segment; do not merge them into one steady-state population.
- **20250218:** Carnot-battery charging/discharging test. The source description states approximately two hours of charging and a 30-minute discharge phase without reaching steady-state conditions. Use this file for transient/storage analysis, not a steady-state COP benchmark.

The ASME 2025 paper evaluates six earlier test days (June 2024 and 25 November 2024). Only the 20241125 local ZIP overlaps that six-day study; the two February 2025 test days require their own protocol-based segmentation and must not be assumed to have been validated by that paper.

## 4. Correction and data-integrity policy

A November 2026 correction appendix for heat-sink mass-flow sensor BFB003 was mentioned in an earlier repository note, but no such appendix or correction file has been verified in the published Zenodo file list or the associated ASME paper. A text search of the ASME paper also did not find BFB003. Therefore:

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

Source provenance and physical scope reviewed. Three selected archives are checksum-verified. Sensor-level time-series QA, tag-to-P&ID mapping, protocol segmentation and energy-balance calculations remain pending the generated CSV column dictionary and dedicated test-day audit. No correction has been applied.
