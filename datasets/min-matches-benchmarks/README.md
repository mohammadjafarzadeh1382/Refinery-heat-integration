# Minimum-matches and heat-exchanger-network benchmark archive

## Upstream source
- Repository: https://github.com/cog-imperial/min_matches_heuristics
- Source revision inspected: `669fd082c747f886c949aacc427f00e80d0c5291`
- Research paper: Dimitrios Letsios, Georgia Kouyialis, and Ruth Misener, “Heuristics with Performance Guarantees for the Minimum Number of Matches Problem in Heat Recovery Network Design,” *Computers & Chemical Engineering*, 113 (2018), 57–85. DOI: https://doi.org/10.1016/j.compchemeng.2018.03.002
- The upstream repository explicitly asks users to cite this paper when using its data, algorithms, or source code. The upstream README and license are preserved in this folder.

## Archived content
### 1. Minimum-utility-cost (MUC) input cases
Path: `raw/`
- 48 core benchmark cases: 26 Furman–Sahinidis, 10 Chen–Grossmann–Miller, and 12 Grossmann-generated cases.
- 3 additional large-scale input files (`large_scale0.dat` to `large_scale2.dat`) present in the upstream `original_instances/large_scale` directory.
- Total archived MUC input files: 51.
- These files contain `DTmin`, hot/cold stream inlet and outlet temperatures, stream heat-capacity flow rates, and hot/cold utility data/costs. The upstream README describes the line-oriented `.dat` format.

### 2. Minimum-number-of-matches (MNM) instances
Path: `mip_instances/`
- 54 derived instances: 10 Chen–Grossmann–Miller, 26 Furman–Sahinidis, 12 Grossmann-random, and 6 large-scale instances.
- These are derived transportation-network representations, not 54 new refinery measurements or independent process stream datasets. They include stream heat supply/demand by temperature interval, residual capacities, dimensions, and utility-cost values, according to the upstream format.

### 3. GAMS model sources
Path: `gms-source/`
- 10 Chen–Grossmann–Miller transshipment model files.
- 8 Grossmann-random parameter/transshipment model files.
- Total: 18 `.gms` files.

## Provenance and data limitations
1. The 26 Furman–Sahinidis input files are manually digitized from published literature by the upstream authors. The included `references.txt` maps individual cases to primary literature citations.
2. The Chen et al. cases are identified in the upstream README as published cases from Chen, Grossmann and Miller (2015).
3. Grossmann-random MUC cases and parameter sets are synthetic benchmark instances, not real plant data. Four archived GAMS parameter scripts use a wall-clock-based `execseed` expression, so rerunning those scripts does not reproduce an identical random set from the source code alone. The three large-scale MIP instances 4–6 are created by the upstream large-scale generator from 80 hot and 80 cold random process streams; their generated MUC snapshots are not archived. See `UPSTREAM-LARGE-SCALE-GENERATOR-PROVENANCE.md`.
4. The upstream README reports Python 2.7.6, Pyomo 4.4.1 and CPLEX for its original workflows. These archived data files can still be parsed independently, but reproducing the full original workflow may require adapting software and solver versions.
5. The dataset is suitable for testing pinch targets, utility-cost formulations, stream matching, topology heuristics and scaling. It is not a substitute for detailed refinery historian data, exchanger geometry or dynamic operating histories.

## License and attribution
The upstream repository contains an Apache License 2.0 notice, preserved as `LICENSE-APACHE-2.0.txt`. Retain the license and attribution when reusing the archived files. The underlying published benchmark cases should also be cited to their primary literature; the included references file provides the Furman–Sahinidis mappings.

## Data handling
All imported `.dat` and `.gms` files are archived as source text without normalization. Do not silently modify values. Any parser output, normalized tables, corrections or synthetic perturbations should be stored in a separate `processed/` or `scenarios/` folder with provenance and validation notes.


## Independent archive audit — 17 December 2026

CI run [49953005759](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953005759) successfully parsed and profiled the archived MUC, MNM and GAMS inputs. The updated audit that clarifies large-scale generation provenance is being rerun under CI run [49953349492](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953349492).

Verified archive metrics:
- 51 MUC original inputs, 54 derived MNM instances, 18 GAMS source files, 1,537 parsed MUC records.
- 123 source files hashed (51 + 54 + 18).
- 1,750 MNM temperature-interval residual-cascade checks; zero recurrence failures.
- Zero MIP structural errors and zero critical QA flags.
- All 51 same-name raw/MNM pairs are dimension-compatible when the MNM active utility count is allowed to be lower than the available MUC utilities. Six instances omit one or more utilities that are unused in the optimized network; this is expected behavior, not a dimension error.
- Ten review flags remain: two source-level anomalies in Furman–Sahinidis digitized inputs, three large-scale MIP outputs with no archived generated MUC snapshot, and four random-parameter GAMS scripts using a clock-based seed.

### Source-level anomalies retained without correction

1. `raw/furman_sahinidis/6sp1.dat`: hot utility HU1 is transcribed as 450→499, opposite the usual hot-utility temperature direction. The same values appear in the upstream original file. Keep unchanged pending primary-source verification.
2. `raw/furman_sahinidis/7sp4.dat`: HU1 and CU1 have a fifth numeric field (174.022 and 4.634) beyond the four-field MUC record format described in the upstream README. The extra values are now preserved in `muc-source-records.csv` and flagged, not silently discarded or interpreted.
3. `Random_Parameters_*.gms` for the four Grossmann-random parameter scripts use `execseed = 1 + gmillisec(jnow)`; exact recreation from the scripts alone is not deterministic.

### Large-scale MNM provenance clarification

The upstream generator `lib/instance_generation/large_scale_instance_generator.py` explicitly creates instances 4, 5 and 6 using 80 hot and 80 cold random process streams, `DTmin=10`, process temperatures in 30–400, maximum FCp 15, and specified hot/cold utility conditions. Their derived MNM files are present, but the generated MUC snapshots are not archived. The generator lineage is known; the exact MUC inputs are not recoverable from the MIP files alone. Details are in `UPSTREAM-LARGE-SCALE-GENERATOR-PROVENANCE.md`.

### Interpretation boundary

- These are algorithmic MUC/MNM benchmarks, manually digitized literature cases and synthetic random test sets, not process historian records.
- The MUC file format does not state engineering units explicitly; the audit does not guess units or perform conversions.
- MNM is a derived network representation. Its files must not be added as new process-stream observations or independent plant cases.
- CI parsing and residual checks do not replace compilation/solving of the original Python 2.7.6/Pyomo 4.4.1/GAMS/CPLEX/Gurobi workflows. No solver run was performed in this audit.


## Upstream revision and scope confirmation (17 December 2026)

The pinned upstream commit `669fd082c747f886c949aacc427f00e80d0c5291` is dated 18 February 2019; GitHub reports its commit signature as verified. This is the archived source revision used for the inventory and the large-scale generator cross-check, not an assertion that it is the upstream project's latest revision.

The upstream collection describes 48 core cases (26 Furman–Sahinidis, 10 Chen–Grossmann–Miller, 12 Grossmann-random); the three archived `large_scale0–2` MUC snapshots are counted separately, giving 51 MUC source files. Six large-scale MNM outputs are archived: three have same-name MUC snapshots (0–2), while 4–6 have upstream generator provenance but no generated MUC snapshots.

The upstream README states that Grossmann random cases were generated with fixed seeds. Four archived GAMS parameter scripts nevertheless contain `execseed = 1 + gmillisec(jnow)`. This discrepancy is recorded as a reproducibility review flag; do not claim exact re-generation from those GAMS scripts alone.

The audit is intentionally limited to source-file integrity, record parsing, provenance crosswalks, MNM structure and interval residual recurrence. It does **not** compile GAMS, run CPLEX/Gurobi, execute the original Python 2.7.6 / Pyomo 4.4.1 solver workflow, or verify heuristic solution quality/optimality.

See [Scientific Suitability Review](SCIENTIFIC-SUITABILITY-REVIEW.md) for the full algorithmic-use boundary, limitations and source citation policy.
