# Independent industrial validation acquisition and protocol

**Date:** 2026-12-18  
**Current gate:** BLOCKED — no raw refinery Historian export with verified tags and event chronology is present in the repository.

## 1. What must be acquired

The minimum viable first external dataset is the INA/MOL Rijeka 2025 case described by Ujević Andrijić and Rimac (Sensors 25(16), 4936; DOI: 10.3390/s25164936). The paper reports 61,170 observations at five-minute cadence for one industrial shell-and-tube exchanger, with six channels: hot/cold mass flow and hot/cold inlet/outlet temperatures. The paper's Data Availability Statement says the data are available on request from the corresponding authors; the data are not an open direct download.

**Corresponding authors listed by the paper**
- Nikola Rimac — nrimac@fkit.unizg.hr
- Željka Ujević Andrijić — zujevic@fkit.unizg.hr

The repository already contains an email request draft in `datasets/industrial-refinery-fouling/data-request-templates.md`. It has not been sent. No author contact or data transfer is claimed.

## 2. Required delivery package

Request the following together, not just a processed CSV:

1. Original timestamped raw CSV/XLSX and the exact six measurement tags.
2. Cleaned/processed data as a separate file; never overwrite raw values.
3. Tag dictionary: tag name, side, sensor location, units, engineering range, calibration/accuracy and any tag changes.
4. Timestamp convention, timezone, daylight-saving treatment, sample cadence and duplicate/missing timestamp flags.
5. Missing-value and outlier masks, imputation/interpolation log and filtering code/settings.
6. Cleaning, overhaul, shutdown, startup, bypass and operating-mode event log with exact dates.
7. Crude-batch / laboratory sample identifiers and dates, if shareable.
8. Exchanger design data and geometry version, plus the source of each property used in heat-duty and U calculations.
9. Data-use licence, confidentiality terms, publication permission and redistribution restrictions.

A reduced anonymized extract is acceptable only if it preserves time order, physical units, event boundaries and all six measurement channels. A plot-digitized curve or statistics reconstructed from means/standard deviations is not raw Historian data.

## 3. Pre-registered validation protocol

### 3.1 Data integrity
- Verify monotonic timestamps, expected five-minute cadence, duplicate rows, missing intervals and tag-unit consistency.
- Retain raw and cleaned versions with immutable SHA-256 hashes.
- Quantify outlier and imputation fractions per channel and by operating regime.
- Check physically plausible ranges and hot/cold temperature ordering without silently deleting violations.

### 3.2 Thermodynamic consistency
- Calculate hot- and cold-side duties independently using documented heat capacities / property models.
- Report absolute and relative duty imbalance by timestamp, including the effect of flow and temperature measurement uncertainty.
- Separate measured channels from calculated quantities and inferred fouling resistance.
- Do not use a model-derived target as independent ground truth.

### 3.3 Leakage-resistant temporal evaluation
- Do not use random row-wise train/test splits.
- Define the training window chronologically and preserve complete cleaning/overhaul cycles.
- Use rolling-origin validation within the first acquired site; keep the final contiguous time window untouched until final evaluation.
- If an independent second refinery dataset is acquired, reserve it as a site-level external test and do not tune model structure on it.

### 3.4 Reported metrics
- Outlet-temperature MAE/RMSE and bias by channel and operating regime.
- Hot/cold duty imbalance and energy-balance residual distributions.
- Fouling-indicator trend agreement against independently measured or author-verified reference values.
- Event-level detection precision/recall and detection delay around cleaning/overhaul events, only if event labels are supplied.
- Uncertainty intervals and sensitivity to missingness, sensor error and crude-batch changes.

### 3.5 Acceptance gates
- **Gate A — traceability:** complete tag dictionary, units, timestamp convention and raw/cleaned distinction.
- **Gate B — physical QA:** energy balance and data-quality failures documented and explained, not hidden by preprocessing.
- **Gate C — temporal test:** untouched chronological holdout with no leakage from future observations or cleaning events.
- **Gate D — external transfer:** a second independent site/refinery with compatible measured channels and a confirmed data lineage.
- **Gate E — publication:** explicit permission/licence and a reproducible anonymization/data-access statement.

Passing A–C supports a single-site industrial temporal validation claim. Passing D is required for a cross-refinery external generalization claim.

## 4. Alternative datasets and their proper role

- REF-X (1,240 daily averages) and E04 (1,174 daily averages) remain author-request leads; the repository has no raw files and their exact overlap is unresolved.
- EORC/Esfahan is a valuable field-study lineage, but published papers do not provide the raw timestamped series in this repository.
- The 2026 continuous-distillation mini-plant dataset is openly accessible and can support a laboratory-process temporal robustness test. It is not a refinery, crude preheat train or refinery fouling dataset; it cannot satisfy the refinery industrial-validation gate.
- Synthetic refinery datasets and graph-digitized literature curves are not independent industrial validation.

## 5. Current status and next action

- Raw refinery Historian dataset acquired: **No**.
- Rijeka author request: **draft exists; not sent**.
- REF-X/E04, EORC, Preem/US, Brazil and Petrobras requests: drafts exist; not sent.
- Independent second-site raw validation: **blocked**.
- Do not mark EXP-06 or EXP-10 complete until the required raw data and acceptance gates are met.

The most direct next action is for the project owner to approve sending the Rijeka request (or send the prepared draft directly). Upon receipt, archive the untouched source file, checksum it, document permissions and execute Gates A–C before fitting any new model.
