# TotalEnergies / HTRI SmartPM — CDU fouling management project proposal audit (2023)

**Audit date:** 2026-12-17  
**Primary source:** Suarez, E. G. (TotalEnergies Research & Technology Gonfreville), Kennedy, J., Pugh, S. J., & Ishiyama, E. M. (HTRI). “Fouling Management at TotalEnergies Through Use of HTRI SmartPM™: Case Study of a Project Proposal for Cleaning Schedule Optimization.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2023* (peer-reviewed conference paper). PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/01_Suarez_Fouling-Management-at-TotalEnergies.pdf

## 1. Executive conclusion

This is one real TotalEnergies refinery CDU preheat-train application of the SmartPM monitoring/optimization workflow. The paper is explicitly a **project proposal** for cleaning schedule optimization, not a published report of savings measured after project implementation.

The source describes direct connection of SmartPM to the refinery historian and advanced data reconciliation. It discusses thermal/hydraulic process data and derived fouling resistance. Due to confidentiality, it does not disclose the refinery identity, exchanger geometry, detailed monitoring data, crude properties or project economic parameters.

The network schematic contains:
- **12 shell positions** in two branches upstream of the preflash section;
- **14 heat-exchanger elements** downstream of the preflash section;
- a proposed cleaning campaign covering **18 shells**.

These are different equipment-count categories (shells vs exchanger elements vs cleaning campaign scope). They must not be added into one “26 exchangers” count. The 18 shells represent proposed campaign scope, not necessarily every shell in the network.

## 2. Data inputs and reconciliation

The article identifies plant historian inputs including:
- process stream temperatures;
- flow rates;
- pressures;
- operating conditions for the CDU preheat network.

SmartPM data reconciliation uses process and exchanger models to check the consistency of plant measurements and infer otherwise unavailable values. The workflow derives exchanger performance and fouling-state variables.

The paper discusses shell- and tube-side fouling resistance separately:
- (R_{fo}): outer/shell-side fouling resistance;
- (R_{fi}): inner/tube-side fouling resistance.

These are data-reconciliation/model outputs, not direct instrument measurements of deposit mass or thickness. The publication does not provide the raw tag dictionary, row-level historian export, exact timestamp coverage, sampling cadence or units for every field.

## 3. Model / optimization scope

The paper considers current cleaning practice and alternative cleaning campaign scenarios:
- a single campaign;
- two campaigns;
- three campaigns;
- bypass alternatives to maintain acceptable operating conditions while cleaning.

The campaign options are evaluated with the SmartPM network simulator, which estimates the consequences of cleaning schedule changes under process constraints. The source's output should be described as a model-based project proposal / scenario comparison. It is not a measured post-implementation reduction in energy use or cleaning cost.

The article also discusses use of data reconciliation and fouling monitoring tools at TotalEnergies refineries since 2018. That company-wide deployment context is not itself a row-level dataset manifest or proof of multiple independent datasets.

## 4. Evidence classification

| Item | Class | Comment |
|---|---|---|
| Temperatures, flows, pressures from refinery historian | M | Real process input signals; raw records not published |
| Missing/reconciled exchanger state values | R | Reconciliation outputs; must not be called direct measurements |
| Shell/tube fouling resistance (R_{fo}, R_{fi}) | D | Calculated/estimated from reconciled operating data and model |
| Network heat-transfer performance under alternative campaigns | S | SmartPM simulation |
| Energy/cost impact of proposed campaigns | S | Project scenario estimate, not measured realized savings |

## 5. Limits and acquisition gaps

Not publicly disclosed:
- refinery/site identity;
- exact exchanger tags and geometry;
- timestamped raw historian records;
- time coverage, sample cadence and row count;
- complete temperature/flow/pressure tag dictionary;
- crude properties and blend histories;
- pressure-drop details/instrument quality;
- exact cleaning work orders and shell/side scope;
- economic parameters;
- realized post-implementation energy or cost results;
- data-use and redistribution rights.

Request should seek the raw historian series, asset crosswalk, process design basis, cleaning-event log, SmartPM input/derived schema, reconciliation details, scenario cost assumptions and permission for academic analysis/publication.

No author or TotalEnergies contact has been made by this audit. No raw TotalEnergies data were downloaded or committed.

## 6. Audit status

**Completed:** source-level review of project proposal; real historian/SmartPM linkage; process input classes; derived Rfo/Rfi; equipment-count distinction; 18-shell campaign scope; one-vs-two-vs-three campaign and bypass scenarios; project-proposal vs realized-savings distinction.

**Open:** raw data, site/tag/geometry identity, exact timestamps/cadence/row count, cleaning work orders, costs, realized results and permissions.
