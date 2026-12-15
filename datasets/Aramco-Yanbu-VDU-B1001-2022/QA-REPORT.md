# Aramco / Luberef Yanbu VDU B-1001 (2022) — QA report

**Review date:** 2026-12-16  
**Dataset ID:** `ARAMCO-YANBU-VDU-B1001-2022`  
**Status:** REVIEWED AND CLOSED FOR AGGREGATE CASE-STUDY USE; NOT ACCEPTED AS A REPRODUCIBLE STREAM-LEVEL HEN BENCHMARK.

## 1. Source and data classification

Two Oil & Gas Journal articles by Farooq and Almutairi (3 January and 7 February 2022) describe the same industrial VDU case. The articles report use of historian-derived operating information and process simulation; the full raw historian and the stream table are not present in the repository.

Current data classes:
- 23 source-reported aggregate/target/economic records in `processed/aggregate-results.csv`.
- 6 source-reported unit context records in `processed/unit-context.csv`.
- 43 source-reported narrative temperature observations in `processed/process-temperature-observations.csv`.
- No raw time series, full stream Table 1, measured flow rows or source model files.

## 2. Numerical QA

### Base crude-heating split

The article reports 57.3 Gcal/h required from storage to T-1001, split between 35.8 Gcal/h for B-1001 feed preheating and 21.5 Gcal/h for furnace heating.

[
35.8 + 21.5 = 57.3 mathrm{Gcal/h}
]

Calculated shares:
- Preheater: 62.478%, which rounds to the published 62.5%.
- Furnace: 37.522%, which rounds to the published 37.5%.

This is an arithmetic reconstruction of the published aggregate split, not independent energy-balance reconciliation from raw plant measurements.

### Existing and retrofit utility targets

| Target configuration | ΔTmin | Hot utility | Cold utility |
|---|---:|---:|---:|
| Existing VDU HEN | 34°C | 21.53 Gcal/h | 17.13 Gcal/h |
| Selected retrofit | 22°C | 19.5 Gcal/h | 15.1 Gcal/h |

The arithmetic difference in both reported utility targets is 2.03 Gcal/h. The 25°C result is the economic range-analysis optimum; 22°C is the selected design target, not a correction to the original 34°C base case.

### Steam-generation heat

[
2.5 + 2.1 = 4.6 mathrm{Gcal/h}
]

The MP and LP steam-generation heat figures sum to the separately reported 4.6 Gcal/h heat available from vacuum residue. The article also reports 4.4 t/h MP steam and 3.8 t/h LP steam. These are source-reported estimates, not independently calculated from steam conditions.

### Project-level estimates

The article reports:
- 9.2 MMBtu/h fuel-gas reduction for the third (steam-generation) modification.
- 21.7 MMBtu/h or 0.54 MMcfd reduction for all three proposed retrofits.
- NPV about USD 9.1 million and average IRR about 11%.

The 9.2 MMBtu/h estimate is a component of the overall programme and is not added to the 21.7 MMBtu/h total. The public article does not provide complete cash-flow, fuel-gas heating-value or standard-volume assumptions needed for independent recalculation of the economic/fuel results.

### Different energy metrics are not forced into one inferred balance

The 6.6 Gcal/h potential HEN heating-duty reduction, 2.0 Gcal/h furnace-duty reduction and 4.6 Gcal/h vacuum-residue heat availability are described for different scopes. The QA validator checks their presence and provenance but does not impose an unsupported equality or sum between them.

## 3. Unit context and temperature QA

The Part 1 article reports the Yanbu VDU at 40,000 b/d, with feed temperature 65°C at storage exit, 318°C after the HEN and 418°C after fired heater B-1001. It describes 17 existing heat exchangers and several air coolers, and reports a 42 mmHg column pressure.

The 43 narrative temperature observations are checked for:
- unique observation IDs;
- equipment and stream identity;
- explicit source and section;
- plausible numerical screening range;
- correct direction for paired hot-side and cold-side inlet/outlet temperatures.

The 700 SN temperature of 315°C at E-1005 is held as a single reported temperature point because the article does not explicitly state the outlet at that exchanger. No outlet is inferred. No duties, flow rates or Cp/mCp values are reverse-engineered from these temperature-only points.

## 4. CI and reproducibility

A dedicated GitHub Actions workflow runs `validate_aramco_yanbu.py` when this dataset folder changes. The script uses only the Python standard library and does not modify the source data. The run log is archived as a workflow artifact.

The validator checks:
1. All 23 aggregate metrics and their units/source fields.
2. The 57.3 Gcal/h heating split and rounded percentages.
3. The 2.03 Gcal/h differences between existing and selected retrofit utility targets.
4. The 4.6 Gcal/h MP+LP steam heat sum.
5. The six unit-context records and 65→318→418°C temperature progression.
6. All 43 temperature observations, duplicate IDs, provenance and paired hot/cold temperature directions.

Passing CI means the stored transcriptions and internal arithmetic checks pass. It does not validate the missing source Table 1 or the underlying historian.

## 5. Missing data and next acquisition route

The hot/cold Table 1 in Part 2 is embedded as an image, and its values could not be reliably transcribed from the accessible image rendition. The repository does not contain its row-level stream data or raw historian series.

A structured request draft for the authors/data owner is at:
`requests/08_ARAMCO_YANBU_B1001_STREAM_DATA_REQUEST.md`

The request status remains **DRAFT / NOT SENT**. No external party has been contacted through this workflow.

## 6. Acceptance decision

| Criterion | Status |
|---|---|
| Two-part source lineage and industrial context recorded | PASS |
| Original 13 aggregate metrics retained | PASS |
| Additional retrofit targets/steam/economic metrics transcribed | PASS |
| Base crude-heating arithmetic and shares | PASS |
| Existing vs retrofit utility-target comparison | PASS |
| MP/LP steam heat reconciliation | PASS |
| Unit-context and narrative temperature transcription | PASS |
| Dedicated reproducible validator and CI | PASS |
| Raw historian data acquired | NOT AVAILABLE |
| Full Table 1 stream-level data acquired | NOT AVAILABLE |
| Stream-level composite curves/pinch independently reproduced | NOT POSSIBLE WITH CURRENT FILES |
| Independent measured plant energy-balance validation | NOT PERFORMED |
| Redistribution licence for OGJ article images/tables established | NOT ESTABLISHED |

**Final disposition:** ACCEPTED FOR AGGREGATE INDUSTRIAL CASE-STUDY CONTEXT AND SOURCE-BACKED TARGET COMPARISON. NOT ACCEPTED AS A REPRODUCIBLE STREAM-LEVEL HEN BENCHMARK OR RAW HISTORIAN VALIDATION DATASET.

The missing Table 1 and historian inputs are an external data-access limitation, not a reason to fabricate stream rows. The current public evidence has been fully catalogued and validated within its stated scope; the dataset-specific review can be closed while the request remains recorded as an unsent draft.

## 7. Continuous integration evidence

Dedicated workflow: `.github/workflows/validate-aramco-yanbu.yml`

Successful GitHub Actions run:
- Run ID: `49673709574`
- Commit tested: `daaff2c8d21fc0dd4a3c000047e5aa2bb0670242`
- Result: **success**
- Run URL: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49673709574
- Archived validation artifact ID: `16941403500`

The run passed 23 aggregate-metric checks, the heating split and percentages, base-to-retrofit utility target deltas, the MP/LP steam heat sum, six unit-context checks, and 43 narrative temperature observations with 21 consistent paired endpoint groups. The log explicitly records that stream duties, flow rates and Cp were not inferred.

The workflow is triggered by changes to the three validated CSV inputs, the validator script or workflow file. Documentation-only updates do not trigger unnecessary numerical reruns.
