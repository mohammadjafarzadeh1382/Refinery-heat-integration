# Session log — Preem/US refinery field data and E-03 candidate audit — 2026-12-17

## Work performed
- Reviewed the full Ishiyama et al. (2017) conference paper on deposit aging using refinery monitoring data.
- Extracted Preem Göteborg case details: exchanger groups E45, E5AB and E50ABC; crude tube-side; temperature, flow and pressure-drop measurements; E45 approximately 1,500 tubes per shell and four tube passes; inferred deposit conductivity and roughness/pressure uncertainty.
- Extracted US refinery case: one exchanger downstream of desalter, three-year monitoring, cleaning events including hydroblasting and gas-oil washes, and post-cleaning fouling-resistance changes. Raw sample count/cadence and exact refinery identity are not disclosed.
- Confirmed paper acknowledges Preem Raffinaderi AB as data provider. Raw data are not openly released in the paper.
- Inspected full text of Loyola-Fuentes et al. (2018): it generates operating data from HEN simulation, adds random noise/bias, then reconciles and fits fouling models. Classified as simulated method development, not raw plant historian data.
- Inspected the accessible accepted manuscript of Loyola-Fuentes & Smith (2019): it explicitly tests on a simulated case study. Corrected its evidence classification accordingly.
- Located original public student project bhalabalram/heat-exchanger-fouling-prediction and derivative qamarshafiq/FoulingAI. Fetched original README and notebook from GitHub.
- Notebook audit found 6,400 model rows vs README claim of about 64,000; local CSV path only; no raw CSV at inspected repository paths; no LICENSE.
- Notebook target HEPR is calculated from mass flow × Cp × outlet temperature difference / design duty, while those same source terms and engineered delta-T are supplied as model features. This makes the task algebraically circular for fouling prediction.
- Holdout uses default shuffled train_test_split; CV uses KFold(shuffle=True), so it is not time-ordered. A high R² cannot establish future fouling prediction.
- Derivative project documents a five-exchanger 49-column source and warns of no visible fouling/cleaning cycle in the E-03 record; treated as derivative claims, not independently verified raw data.
- No raw CSV was downloaded or committed; no licence permission was assumed.

## Outputs
- `literature/INDUSTRIAL-FIELD-DATA-AND-E03-AUDIT-2026-12-17.md`
- This session log.

## Decisions
- Add Preem and US refinery case studies as source-verified industrial evidence families, with no row-level data availability claim.
- Keep E-03 public project as a candidate teaching dataset only; reject for supervised fouling validation pending source data, license, leakage-free target and chronological revalidation.
- Keep Loyola-Fuentes 2018/2019 as method/simulation references, not independent raw refinery datasets.

## Next actions
1. Continue searching for openly accessible refinery monitoring data with explicit cleaning labels and pressure-drop channels.
2. Request the Ishiyama/Preem and US case data dictionary/time series only through authors/data owners under permitted access.
3. Request original E-03 CSV and permission from student authors if it is still of interest; do not mirror without licence.
4. Update central evidence matrix and dataset acquisition register with FOU-30 to FOU-33, then recheck all source claims.
