# Large-scale MNM benchmark generation provenance

**Upstream repository:** https://github.com/cog-imperial/min_matches_heuristics  
**Pinned revision:** `669fd082c747f886c949aacc427f00e80d0c5291`  
**Primary reference:** Letsios, Kouyialis & Misener (2018), *Computers & Chemical Engineering*, 113, 57–85. DOI: https://doi.org/10.1016/j.compchemeng.2018.03.002  
**Upstream file:** `lib/instance_generation/large_scale_instance_generator.py`

## What the upstream source establishes

At the pinned revision, the upstream generator explicitly calls:

```python
for i in range(4, 7):
    inst = large_scale_random_instance(
        n, m, DTmin, TSmax, TSmin, Fmax,
        TUmax, TUmin, Cmax, Cmin
    )
    write_large_scale_min_utility_dat_file(dat_files_path, inst, i)
```

with the following settings:

| Parameter | Value |
|---|---:|
| Number of hot process streams | 80 |
| Number of cold process streams | 80 |
| Minimum approach temperature | 10 |
| Process stream temperature limits | 30–400 |
| Maximum stream heat-capacity flow | 15 |
| Hot utility temperature | 500 → 499 |
| Cold utility temperature | 20 → 21 |
| Hot utility cost parameter | 80 |
| Cold utility cost parameter | 20 |

The generator creates three MUC files numbered 4, 5 and 6. The current upstream archive contains the corresponding MNM files `large_scale4.dat`, `large_scale5.dat` and `large_scale6.dat`, but does not contain their generated MUC snapshots in `data/original_instances/large_scale/dat_files/`. The MUC samples are generated at runtime by random functions, so the exact generated input cannot be reconstructed from the MNM files alone.

## Research handling

- The three MNM files are not treated as unknown benchmark lineage: their upstream generation procedure is documented.
- They are also not described as having a preserved raw MUC input. The missing generated MUC snapshots are a reproducibility boundary.
- The generator uses Python's `random.randint` and `random.random`; the function shown in this revision does not explicitly set a fixed seed inside `generate_large_scale_instances`. Exact regeneration therefore requires the original random state/parameter snapshots or preserved generated MUC files.
- Keep the derived MNM inputs for algorithmic benchmarking, but don't claim exact end-to-end MUC-to-MNM regeneration for these three entries.
- No replacement or synthetic MUC files have been created in this archive.

The independent audit records the three files with status `generated_from_upstream_large_scale_generator_no_raw_snapshot` in `validation/raw-muc-to-mip-crosswalk.csv`.
