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
3. Grossmann-random cases are generated using fixed seeds by the upstream project; they are synthetic benchmark instances, not real plant data.
4. The upstream README reports Python 2.7.6, Pyomo 4.4.1 and CPLEX for its original workflows. These archived data files can still be parsed independently, but reproducing the full original workflow may require adapting software and solver versions.
5. The dataset is suitable for testing pinch targets, utility-cost formulations, stream matching, topology heuristics and scaling. It is not a substitute for detailed refinery historian data, exchanger geometry or dynamic operating histories.

## License and attribution
The upstream repository contains an Apache License 2.0 notice, preserved as `LICENSE-APACHE-2.0.txt`. Retain the license and attribution when reusing the archived files. The underlying published benchmark cases should also be cited to their primary literature; the included references file provides the Furman–Sahinidis mappings.

## Data handling
All imported `.dat` and `.gms` files are archived as source text without normalization. Do not silently modify values. Any parser output, normalized tables, corrections or synthetic perturbations should be stored in a separate `processed/` or `scenarios/` folder with provenance and validation notes.
