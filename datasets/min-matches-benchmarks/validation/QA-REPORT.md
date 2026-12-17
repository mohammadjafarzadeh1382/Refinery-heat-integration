# Minimum-matches benchmark archive — independent audit

- MUC original instances: 51
- MNM derived instances: 54
- GAMS source files: 18
- MUC records parsed: 1535
- Files hashed: 123

## MUC/MNM provenance crosswalk

- Same-name raw MUC ↔ MNM crosswalks: 44
- MNM files without same-name raw MUC sources: 3
- Temperature-interval residual checks: 1750
- Residual recurrence failures: 0
- MIP structural errors: 0

MNM n/m are checked against MUC hot/cold process streams plus the respective utilities. Each interval checks R[t+1] = R[t] + ΣQH[t] − ΣQC[t]. Source interval heats and residuals are not rescaled or rewritten.

## GAMS source inspection

- GAMS source files: 18
- Random parameter scripts with clock-based execseed: 4
This is static text inspection, not GAMS compilation or solver execution. Reproducing original workflows requires legacy GAMS/Pyomo and commercial solver versions.

## Provenance and reproducibility cautions

- Raw MUC: 51 files = 26 Furman–Sahinidis, 10 Chen–Grossmann–Miller, 12 Grossmann-random, 3 large-scale.
- MNM: 54 files = 26 Furman–Sahinidis, 10 Chen–Grossmann–Miller, 12 Grossmann-random, 6 large-scale.
- Three additional MNM large-scale entries (large_scale4.dat, large_scale5.dat, large_scale6.dat) have no same-name raw MUC source in this archive; their lineage is unresolved. Do not invent missing MUC inputs.
- Grossmann-random files are synthetic benchmark data, not plant measurements. Wall-clock-based GAMS seeds do not reproduce the archived random data exactly.
- Furman–Sahinidis files are manually digitized from published literature; Chen et al. are literature examples; MNM is derived interval-network representation, not a new stream dataset.
- Units in source MUC .dat files are not explicitly stated in the file format; the audit does not guess units or convert values.

## Quality flags
- Critical flags: 10
- Review flags: 7
- CRITICAL: raw/furman_sahinidis/6sp1.dat row 11 HU1: hot inlet below outlet
- CRITICAL: raw/furman_sahinidis/7sp4.dat row 12 HU1: unknown record or wrong number of columns
- CRITICAL: raw/furman_sahinidis/7sp4.dat row 13 CU1: unknown record or wrong number of columns
- CRITICAL: mip_instances/furman_sahinidis/12sp1.dat row  : MNM n,m=10,3 differ from MUC hot/cold plus utilities 10,4
- CRITICAL: mip_instances/furman_sahinidis/37sp-yfyv.dat row  : MNM n,m=21,17 differ from MUC hot/cold plus utilities 22,17
- CRITICAL: mip_instances/furman_sahinidis/6sp-cf1.dat row  : MNM n,m=3,4 differ from MUC hot/cold plus utilities 4,4
- CRITICAL: mip_instances/furman_sahinidis/6sp-gg1.dat row  : MNM n,m=3,3 differ from MUC hot/cold plus utilities 4,4
- CRITICAL: mip_instances/furman_sahinidis/6sp1.dat row  : MNM n,m=3,4 differ from MUC hot/cold plus utilities 4,4
- CRITICAL: mip_instances/furman_sahinidis/7sp2.dat row  : MNM n,m=4,4 differ from MUC hot/cold plus utilities 4,5
- CRITICAL: mip_instances/furman_sahinidis/7sp4.dat row  : MNM n,m=7,2 differ from MUC hot/cold plus utilities 6,1
- REVIEW: mip_instances/large_scale/large_scale4.dat row  : no same-name raw MUC source in archive; provenance crosswalk missing
- REVIEW: mip_instances/large_scale/large_scale5.dat row  : no same-name raw MUC source in archive; provenance crosswalk missing
- REVIEW: mip_instances/large_scale/large_scale6.dat row  : no same-name raw MUC source in archive; provenance crosswalk missing
- REVIEW: gms-source/grossmann_random/Random_Parameters_Balanced_12H_12C.gms row  execseed: random parameter script uses wall-clock seed: 1 + gmillisec(jnow); exact regeneration is not deterministic from script alone
- REVIEW: gms-source/grossmann_random/Random_Parameters_Balanced_15H_15C.gms row  execseed: random parameter script uses wall-clock seed: 1 + gmillisec(jnow); exact regeneration is not deterministic from script alone
- REVIEW: gms-source/grossmann_random/Random_Parameters_Unbalanced_17H_17C.gms row  execseed: random parameter script uses wall-clock seed: 1 + gmillisec(jnow); exact regeneration is not deterministic from script alone
- REVIEW: gms-source/grossmann_random/Random_Parameters_Unbalanced_20H_20C.gms row  execseed: random parameter script uses wall-clock seed: 1 + gmillisec(jnow); exact regeneration is not deterministic from script alone

## Disposition

This collection is suitable for algorithmic MUC/MNM benchmarking after provenance review. It is not refinery historian evidence. Original .dat/.gms files remain unchanged; all parsed profiles are derived convenience outputs only.
