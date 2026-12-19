# Local self-hosted full test-suite verification — 2026-12-19

## Result

The full pytest suite was executed manually on the project's Ubuntu self-hosted host, using the dedicated `github-runner` account and the project virtual environment.

- Result: **73 passed, 1 skipped**
- Runtime: **95.72 seconds**
- Process exit code: **0**
- Test failures: **0**
- Working directory: `/home/github-runner/refinery-ci/repo`
- Python: **3.12.3**
- pytest: **9.2.0**
- NumPy: **2.5.5**
- SciPy: **1.18.1**
- jsonschema: **4.26.0**
- Thread limits: `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1`

## Nynas assertion repair

The Nynas interpretation-limit wording was aligned with the test assertion in `nynas_pta_benchmark.py`. The repaired source contains the phrase `not an exact isothermal` in `interpretation_limits[3]`.

The tested working-tree change is the same one recorded in commit [349285eaea489403b81c6dc687b68393567e8cd0](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/commit/349285eaea489403b81c6dc687b68393567e8cd0).

## Targeted test gate

Before the full suite, the following targeted group passed:

- Nynas benchmark tests
- NRCan delayed-coker regression tests
- Core PTA tests
- Segmented PTA tests
- PTA literature benchmark tests

Result: **25 passed in 0.40 seconds**, exit code **0**.

The implementation also passed `py_compile` and `git diff --check`.

## Full-suite command

```bash
PYTHONPATH="$PWD:$PWD/scripts" \
OPENBLAS_NUM_THREADS=1 \
OMP_NUM_THREADS=1 \
MKL_NUM_THREADS=1 \
PAGER=cat \
python -m pytest -q
```

The actual run wrote JUnit XML and console output to:

- `/home/github-runner/refinery-ci/reports/full-suite-after-fix.xml`
- `/home/github-runner/refinery-ci/reports/full-suite-after-fix.log`

These files remain on the host; they have not been uploaded as binary artifacts to this repository.

## Skip and interpretation

One test was skipped; the full-suite summary establishes that it was not a failure. **The exact skipped test name and pytest skip reason have not yet been extracted from the retained JUnit XML.** The optional SCIP/PySCIPOpt path is a plausible explanation based on the project test configuration, but it is not treated as confirmed until the XML testcase and its skip message are inspected. No SCIP diagnostic workflow execution is claimed.

This run was a **manual local execution on the self-hosted host**, not a GitHub Actions run. GitHub-hosted Actions quota remains separate, and no new hosted workflow run is claimed.

## Host resources after execution

- Root filesystem: 20 GB total, 15 GB used, 4.2 GB available (78% used)
- RAM: 1.9 GiB total, approximately 364 MiB available after the run
- Swap: 0

## Repository / PR state

- Branch: `feature/pta-engine-v0.1`
- Pull request: [#3](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/pull/3)
- PR state: **Draft, open, unmerged**
- No merge was performed.

## Remaining verification

1. Confirm the exact skipped test name and reason from the retained JUnit XML.
2. Synchronize the host's local clone with the GitHub branch head before the next local run; the local checkout may still show the Nynas fix as an uncommitted modification because the GitHub commit was created directly.
3. Review workflow trigger and runner trust boundaries before assigning any public pull-request job to the self-hosted runner.
