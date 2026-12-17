# QA report — EORC / Esfahan refinery fouling evidence family

**Review date:** 2026-12-17  
**Scope:** source-lineage verification, published-table transcription QA and dataset suitability. No raw historian file was acquired.

## 1. Lineage decision

This is one EORC refinery publication family with multiple related assets and evidence types, not multiple independent refinery datasets.

- **E155AB:** 2013/2015 field-study context; 2017 Applied Energy analysis reports 1,256 operating days with temperature, flow and tube-side pressure-drop data; 2019 IECR paper analyses fouling-rate behaviour from the same four-year E155AB operating-data lineage.
- **E155X:** 2019 IECR intact-tube study, a separate exchanger in a parallel preheat train at the same refinery, same crude feed and similar operating conditions. Its four-year period partially overlaps the E155AB operating-data period. It is not the same exchanger.
- **Seven foulant samples:** 2018 Fuel paper reports five VGO and two VB samples from EORC after a four-year operating period. Table 1 exchanger labels E1A–E5 are not directly crosswalked to E155AB/E155X in the public paper.

Do not count these publications as independent refinery datasets, and do not merge records without tag/date/sample-level evidence.

## 2. Source verification

The canonical evidence ledger contains 25 source-attributed facts. Primary-source cross-check confirms:
- 2013 field study: scattered mechanical/operational records, E155AB as a severe-fouling PDPF case.
- 2015 study: eight-year field investigation, two shutdowns, deposit chemistry and operating context.
- 2017 Applied Energy: 1,256 days of E155AB operation, measured temperature/flow/pressure-drop data, 52 wt% modelled versus 59 wt% measured inorganic content in E155AB deposits.
- 2019 IECR intact tube: E155X, 529 tubes, 4-year operation, crude SG 0.86, 20°C temperature-difference decline, 4 bar pressure-drop increase, one removed tube and SEM-EDX radial profiles.
- 2018 Fuel: seven deposit samples, five VGO and two VB; >75 wt% inorganic material in all samples, FeS prominent.

## 3. Machine-readable data already present

| File | Records / structure | Type |
|---|---:|---|
| e155x-intact-tube-published-summary.csv | 17 parameter rows | Published engineering summary for E155X plus two E155AB comparison metrics |
| eorc-foulant-sample-operating-context.csv | 7 sample rows | Deposit-sample context |
| eorc-foulant-solvent-fractions.csv | 3 fraction rows × 7 samples | Solvent-extraction chemistry |
| eorc-foulant-elemental-analysis.csv | 13 numeric element rows + 1 qualitative compounds row × 7 samples | Elemental and crystalline-compound analysis |
| source-evidence.csv | 25 source-evidence rows | Provenance ledger |

These are published summary/table transcriptions and sample chemistry, not a row-level process historian dataset.

## 4. Independent numerical checks

- Solvent fraction totals: maltenes + asphaltenes + insoluble reconcile to 100 wt% for all seven samples within rounding. The five VGO asphaltenes source em dashes are preserved literally; for arithmetic only, the article's statement that VGO is asphaltenes-free and minor measured increases were adjusted into insoluble is respected.
- Elemental values C, H, N, O, S, Fe, Na, Mg, Ca, Si, Cl, V and Ni sum to approximately 100 wt% for each sample, within 0.03 percentage points of rounding.
- E155X summary now assigns the correct 2019 DOI (10.1021/acs.iecr.9b01202); the E155AB 52/59 wt% comparison rows correctly cite the 2017 Applied Energy DOI (10.1016/j.apenergy.2017.10.018).
- Source table labels are not harmonized: Table 1 says VBTI-1 and VBTO-2; Tables 2–3 and figures use VBTO-1 and VBTI-2. The mismatch remains open.
- No graph-derived values were digitized from the 2019 ACS Figure 10. The article itself reproduces Figure 10(a) with permission from the 2017 Elsevier article; no new derivative graph dataset was created.

## 5. Data availability and suitability

The 2017 article describes 1,256 days of E155AB operating data, but the complete timestamped raw measurements are not publicly linked or stored in this repository. The 2018 paper's seven samples are deposit chemistry records, not time-series operating records. The E155X 17-point radial line scans are shown graphically for four spots A–D; the numerical source data are not supplied as a table.

This evidence family can support:
- refinery fouling mechanism discussion;
- E155AB thermo-hydraulic method comparison when reported results are clearly marked model-derived;
- deposit chemistry and elemental mass-fraction checks;
- source-based geometry and operating-context assumptions.

It cannot independently support:
- raw-Historian temporal training or validation;
- full independent reproduction of the 1,256-day thermal/hydraulic history;
- plant-wide HEN stream targeting;
- a continuous cleaning-event-labelled fouling series;
- merging sample labels or treating E155X as E155AB.

## 6. Licensing and redistribution

The 2018 Fuel article states CC BY-NC-ND 4.0. Attribute the source and do not distribute altered figures or derivative visualizations without rights review. The 2019 ACS paper is copyright-protected and its figure includes material reproduced with permission from the 2017 Elsevier article. The repository stores factual summaries/transcriptions, not source PDFs or digitized graph traces. Confirm rights before public/commercial redistribution of structured extracts.

## 7. Acceptance

**PASS:** source lineage, published table structure, solvent-fraction arithmetic, elemental mass-fraction totals and DOI provenance.  
**ACCEPTED AS:** industrial refinery fouling evidence family with deposit chemistry and selected published operating summaries.  
**NOT ACCEPTED AS:** raw Historian, complete time series, independent HEN validation dataset or full reproduction of the reported 1,256-day analysis.

## 8. Open actions

1. Obtain the E155AB raw historian export, timestamps, tags, flow, temperature and pressure-drop channels.
2. Obtain E155AB/E155X cleaning, shutdown, desalter and feed-quality event logs.
3. Confirm the VB sample label mapping with the authors.
4. Obtain the 17-point A–D radial SEM-EDX numeric files if available; do not digitize copyrighted figure curves without permission.
5. Obtain the 2013/2015 original technical/maintenance reports and any supplementary spreadsheets.
6. Obtain written research-use and redistribution permissions where required.

## 2026-12-17 measurement-boundary extension

The 2017 Applied Energy full manuscript was rechecked. Its 1,256-day interval is explicitly between two major shutdowns. The measured set includes tube-side pressure drop, tube inlet/outlet temperatures and flow, shell-side flow, and intermittently available shell-side outlet temperature. About 9% of gross-error measurements were excluded; shell-side outlet temperatures were interpolated and shell-side inlet temperatures reconciled by heat balance. Thus the paper's analysis inputs are processed/reconciled data, not an untouched raw Historian export.

The article reports duty decreasing from about 30 MW to 9–10 MW after approximately 700 days and tube-side pressure drop increasing from about 1.7 bar to nearly 4.5 bar. These are source-reported trend values, not row-level raw data. Apparent deposit thickness, effective conductivity and radial composition histories are model-inferred outputs. Keep them separate from measured process tags and end-of-run laboratory chemistry. The measured tube-side inorganic content (58.6 wt% average) and the model-inferred estimate (e.g. 52.0 wt% for the co-continuous model) are not duplicate independent lab results.

The source-evidence ledger now has 32 rows and the validator checks the new data-state distinctions. Raw Historian remains not acquired; no cadence or timestamped rows are inferred from the plots.

Comparative audit: `literature/EORC-TOTAL-THERMOHYDRAULIC-FOULING-AUDIT-2026-12-17.md`.
