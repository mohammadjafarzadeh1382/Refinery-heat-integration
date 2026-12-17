# Minimum-Matches / MUC–MNM Benchmark Archive — Scientific Suitability Review

**Review date:** 17 December 2026  
**Canonical folder:** `datasets/min-matches-benchmarks/`  
**Classification:** ALGORITHMIC HEAT-EXCHANGER-NETWORK BENCHMARKS ONLY  
**Disposition:** ACCEPTED FOR MUC/MNM OPTIMISATION ALGORITHM DEVELOPMENT AND REGRESSION TESTING; NOT REAL REFINERY DATA; NOT HISTORIAN; NOT A PLANT-VALIDATION DATASET.

## 1. Upstream provenance

The archive is derived from the Computational Optimisation Group, Imperial College London repository:

- Upstream: https://github.com/cog-imperial/min_matches_heuristics
- Pinned branch: `master`
- Pinned commit: `669fd082c747f886c949aacc427f00e80d0c5291`
- Commit date: 18 February 2019.
- GitHub reports the pinned upstream commit signature as verified.
- Primary citation: Letsios, D., Kouyialis, G. and Misener, R. (2018), “Heuristics with Performance Guarantees for the Minimum Number of Matches Problem in Heat Recovery Network Design,” *Computers & Chemical Engineering*, 113, 57–85. DOI: https://doi.org/10.1016/j.compchemeng.2018.03.002.

The upstream README requests citation of this article when using its benchmark data, algorithms or source code. The upstream README and Apache License 2.0 text are retained in this folder. Apache 2.0 applies to the upstream repository work as stated there; it does not erase the need to cite individual literature sources from which manually digitised benchmark cases originated.

## 2. Inventory and archive integrity

The archived material comprises:

| Material | Count | Interpretation |
|---|---:|---|
| Raw MUC `.dat` files | 51 | Minimum-utility-cost input cases |
| Derived MNM `.dat` files | 54 | Minimum-number-of-matches interval-network instances |
| GAMS `.gms` sources | 18 | Source models / random-parameter generators |
| Total archived source files hashed | 123 | SHA-256 manifest covers the 51 + 54 + 18 files |
| Parsed MUC records | 1,537 | Line-oriented records across raw MUC inputs |

Breakdown:

- 26 Furman–Sahinidis literature cases, manually digitised from cited publications.
- 10 Chen–Grossmann–Miller literature cases.
- 12 Grossmann-random MUC cases.
- 3 additional large-scale MUC snapshots: `large_scale0.dat` to `large_scale2.dat`.
- MNM files: 26 Furman–Sahinidis + 10 Chen–Grossmann–Miller + 12 Grossmann-random + 6 large-scale cases.

The upstream README describes 48 core benchmark instances (26 + 10 + 12) and a separate randomly generated large-scale test set. The local archive's count of 51 MUC files includes three separately preserved large-scale MUC snapshots. Its 54 MNM files include six large-scale outputs.

## 3. MUC and MNM are different representations

### Minimum Utility Cost (MUC)

An MUC input stores:

- `DTmin` — minimum approach temperature;
- hot and cold process streams, each with inlet temperature, outlet temperature and heat-capacity-flow parameter FCp;
- hot and cold utilities, each with inlet/outlet temperature and a cost parameter.

The upstream file format does not state engineering units for these numeric fields. The audit deliberately does not infer, attach or convert units.

### Minimum Number of Matches (MNM)

An MNM input is a derived temperature-interval transportation-network representation obtained after solving the MUC problem. It stores:

- network dimensions `n`, `m` and number of intervals `k`;
- `QH` heat supplies and `QC` heat demands in each temperature interval;
- interval residual capacities `R`;
- the source-reported utility-cost objective.

The MNM file is not a new process-stream observation. Utility nodes may be represented as additional network streams, and unused utilities may disappear from the reduced instance. The audit accepts six crosswalks with one or more unused utility nodes omitted, provided the resulting dimensions and source correspondence remain consistent.

## 4. Independent audit results

The non-destructive audit script is:

`validation/audit_min_matches_archive.py`

The last verified audit summary, version `2026-12-17.1`, reports:

| Check | Result |
|---|---:|
| MUC files | 51 |
| MNM files | 54 |
| GAMS source files | 18 |
| SHA-256-covered files | 123 |
| MUC source records parsed | 1,537 |
| Valid same-name raw MUC ↔ MNM crosswalks | 51 |
| Crosswalks with unused utility omission | 6 |
| MNM without same-name raw MUC snapshot | 3 |
| MNM interval residual recurrence checks | 1,750 |
| Residual recurrence failures | 0 |
| MNM structural errors | 0 |
| Critical QA flags | 0 |
| Review flags | 10 |

For each interval, the audit checks the recurrence:

`R[t+1] = R[t] + ΣQH[t] − ΣQC[t]`

The 1,750 successful checks support internal consistency of the archived MNM interval representation. They do not prove optimality of the source objective, reproduce the original solver results, or validate any industrial process measurement.

## 5. Review flags retained without silent correction

### A. Furman–Sahinidis source anomalies

1. `raw/furman_sahinidis/6sp1.dat`: the HU1 hot-utility temperature pair is 450 → 499, opposite the usual hot-utility inlet/outlet direction. The same values appear in the pinned upstream original file. The archive retains them pending confirmation against the original primary publication.
2. `raw/furman_sahinidis/7sp4.dat`: HU1 and CU1 have a fifth numeric field (174.022 and 4.634) beyond the four-field MUC record format described in the upstream README. These extra columns are retained in the source-record audit and flagged without interpretation.

### B. Large-scale MNM snapshots without preserved MUC input

The three files `large_scale4.dat`, `large_scale5.dat` and `large_scale6.dat` are not unexplained orphans: the pinned upstream generator explicitly creates indices 4–6 using 80 hot and 80 cold random process streams, `DTmin=10`, process temperatures in 30–400, maximum FCp 15, and the specified utility conditions.

However, their generated MUC snapshots are absent from the upstream `original_instances/large_scale/dat_files/` path and from this archive. The generator uses Python random functions without a fixed seed in the shown function. The exact MUC inputs cannot be reconstructed from the MNM files alone. No replacement or synthetic MUC inputs have been fabricated.

### C. Random-parameter GAMS scripts

Four Grossmann-random GAMS parameter scripts use the wall-clock expression:

`execseed = 1 + gmillisec(jnow)`

These scripts do not regenerate an identical random parameter set from source text alone. This is a reproducibility limitation even though the archived random instances are preserved as static benchmark snapshots.

There is a documentation inconsistency to retain: the upstream README describes the Grossmann (2017) cases as generated with fixed seeds, while the four archived parameter scripts inspected here contain a wall-clock-based seed expression. Do not claim exact deterministic re-generation from those scripts without a separate seed/state record.

## 6. Methods and algorithmic use

The upstream repository describes exact and heuristic methods for the minimum-number-of-matches problem, including:

- LP / MILP exact formulations and solver-based methods;
- relaxation-rounding families: Fractional LP Rounding (FLPR), Lagrangian Relaxation Rounding (LRR), Covering Relaxation Rounding (CRR);
- water-filling methods: Water Filling Greedy (WFG), Water Filling MILP-based (WFM);
- greedy / matching methods: Largest Heat Match Greedy (LHM), Largest Heat Match LP-based (LHM-LP), Largest Fraction Match (LFM), and Shortest Stream (SS).

The collection is valuable for:
- regression testing MUC parsers and MUC→MNM conversion;
- validating temperature-interval network construction and residual recurrences;
- benchmarking minimum-match heuristics on literature and synthetic instances;
- testing scaling behaviour from small examples through 80H/80C cases;
- comparing heuristic outputs when exact solver baselines are available.

It is not a substitute for a plant-specific HEN dataset with measured exchanger duties, physical exchanger tags, area / U-value / pressure drop, operating timestamps, uncertainty or fouling/cleaning observations.

## 7. Software and solver reproducibility boundary

The pinned upstream README describes its original environment as Python 2.7.6, Pyomo 4.4.1, CPLEX 12.6.3, Gurobi 6.5.2 and Ubuntu 14.04. The current archive audit parses input files, profiles GAMS source and checks interval residual arithmetic; it does **not** compile GAMS, run CPLEX/Gurobi, rerun the original Python/Pyomo pipeline or reproduce heuristic solution logs.

No claim of solver optimality, runtime reproduction or performance-guarantee replication is made by this archive QA.

## 8. License, citation and reuse

- Upstream repository license: Apache License 2.0. Preserve the license and upstream attribution when reusing the repository materials covered by that license.
- Primary research citation: Letsios, Kouyialis and Misener (2018), DOI 10.1016/j.compchemeng.2018.03.002.
- The 26 Furman–Sahinidis instances are manually digitised from literature. The file `furman-sahinidis-references.txt` maps each case to its cited primary reference. Cite those sources where individual instances are used.
- Chen et al. cases should also be attributed to the 2015 publications identified by the upstream README.
- Grossmann-generated cases are synthetic; clearly label them as such.
- Do not infer a blanket data licence for separate third-party publications solely from the upstream source-code licence.

## 9. Reproducibility

- Audit command: `python datasets/min-matches-benchmarks/validation/audit_min_matches_archive.py`
- Machine-readable summary: `validation/audit-summary.json`
- Detailed flags: `validation/data-quality-flags.csv`
- Raw-to-derived crosswalk: `validation/raw-muc-to-mip-crosswalk.csv`
- Pinned upstream revision: `SOURCE-REVISION.txt`
- Large-scale generator provenance: `UPSTREAM-LARGE-SCALE-GENERATOR-PROVENANCE.md`
- CI run 1: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953005759 — SUCCESS.
- CI run 2: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953349492 — SUCCESS.

**Final decision:** KEEP IN THE RESEARCH REPOSITORY AS AN ALGORITHMIC MUC/MNM BENCHMARK SUITE. INCLUDE IN PINCH / MINIMUM-MATCHES ALGORITHM TESTS, BUT EXCLUDE FROM COUNTS OF REAL REFINERIES, REAL PROCESS STREAM MEASUREMENTS, HISTORIAN OBSERVATIONS AND INDUSTRIAL FOULING VALIDATION.
