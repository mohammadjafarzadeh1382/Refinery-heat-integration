# Source version and discrepancy log

**Review date:** 17 December 2026  
**Dataset:** Zenodo DOI 10.5281/zenodo.17628963  
**Paper:** Scientific Data DOI 10.1038/s41597-026-08308-7

## Identity and chronology
- Zenodo v1 published 17 November 2025.
- Peer-reviewed Scientific Data article published 1 October 2026.
- Dataset and article titles differ slightly; cite both at their respective DOI/version.
- Dataset licence: CC BY 4.0. The MIT licence in the article's Code Availability section applies to two software repositories, not to the dataset ZIP.

## Duration discrepancy — now measured from the deposited ZIP
- Zenodo description states 28 experiments spanning 630 hours.
- The 2026 journal article describes approximately 580 hours.
- An earlier 2025 preprint duration table sums to 630 hours (520 + 80 + 30).
- The committed ZIP contains 28 timestamped experiment CSVs with 69,528 rows. At the published 30-second cadence, this implies 579.4 hours.
- Sum of actual first-to-last timestamp durations across the 28 files is approximately 579.156 hours.
- The observed row-duration is consistent with the final article's “around 580 hours”; it does not explain the 630-hour Zenodo/preprint description. Source versions and wording remain distinct. Do not silently overwrite the Zenodo metadata with the calculated value.

## File-volume discrepancy
- The ZIP is displayed as 3.6 MB; actual committed archive size is 3,563,071 bytes.
- Expected MD5: 9d57e894374486e130ff9885cd741f7e; actual MD5 matches.
- SHA-256: 8076e5cec0c1137ab0902c305a2603a4c4ec672308db563ff9749a9b9a7a34ec.
- ZIP CRC passed; 98 members, including 45 CSV files and 28 YAML files.
- Separate indexed Zenodo snapshots display record-level data-volume statistics of 2.5 GB and 263.7 MB. Their relationship to the 3.6 MB ZIP is not explained by the accessible metadata. Do not interpret them as ZIP sizes or extracted bytes.

## Timestamp and data-label discrepancies
- Timestamp parse failures: 0 after DMY/MDY/ISO/time-only parser with Scenario A day-first preference based on unambiguous in-file examples.
- 38,478 timestamps have second precision; 31,050 have minute precision.
- 31,047 adjacent intervals are unresolved due minute-only timestamp precision; duplicate minute strings are not proof of duplicate measurements.
- Of 38,452 evaluable second-precision intervals, 38,434 are exactly 30s, 15 are near 30s, 3 are non-nominal longer intervals, 1 exact timestamp is repeated, and none are out of order.
- Six exact whole-row duplicates are found (five in Scenario A operating point 006 training series; one in Scenario B operating point 003 test series); all are preserved.
- One advanced hard-fault label value 0.5 is outside the published allowed values 0|1|2|3. It occurs in Scenario B operating point 002 test file, row 400, at 19:46:30. It is preserved; no rounding or recoding.

## Event/label alignment limitations
- All 37 YAML event records have a matching CSV file and clock-window candidate rows.
- 23 events are clock-only (no calendar date); 8 have one candidate day; 5 have multiple candidate days; one event has no candidate date in its paired CSV.
- 16,016 time-row candidates are within the 37 outer event windows. 10,232 are minute precision and 5,784 second precision; the minute-only candidate rows cannot be attributed to an exact 30-second sample.
- Only 3 events contain both perturbation start and end times. In those three, advanced candidate windows contain the expected code progression 1 (cause), 2 (visible effect), and 3 (recovery). This is a label-window consistency check, not an independent causal validation. The remaining 34 do not allow a complete three-phase check.

## Acquisition and archive status
- The original ZIP is present under `datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/`.
- The validator checks MD5/SHA-256, ZIP CRC, paths, CSV/YAML inventories and metadata profiles.
- The original ZIP is not duplicated under this dataset's `raw/` folder; no CSV/YAML source members have been extracted into a second copy.
- All profiles and event crosswalks are derived QA outputs under `validation/`.

## Scientific boundary
This is measured laboratory mini-plant data, not refinery HEN stream data or refinery historian data. The 2026 article explicitly excludes slow degradation such as fouling, coking and corrosion. It cannot provide direct evidence for refinery exchanger fouling or long-horizon HEN degradation.
