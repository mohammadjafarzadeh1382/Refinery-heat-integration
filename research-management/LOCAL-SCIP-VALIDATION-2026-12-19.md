# Local SCIP Validation — 2026-12-19

## Outcome

**PASS** — the optional SCIP dependency was installed and the dedicated toy-network physical-balance test passed on the self-hosted Ubuntu server.

## Environment

- Run timestamp (UTC): 2026-12-19 14:55:49
- Repository branch: `feature/pta-engine-v0.1`
- Repository commit after fast-forward sync and before this documentation commit: `c4d192f326467cf87ec9fc4188c43bc6cca1d54c`
- Operating system: Ubuntu 24.04.4
- Architecture: `x86_64`
- glibc: `2.39`
- Python: 3.12 virtual environment at `/home/github-runner/refinery-ci/venv`
- Available memory at preflight: approximately 388 MiB
- Available disk at preflight: approximately 3.6 GiB

## Dependency installation and runtime checks

Installed from the repository's `requirements-scip.txt`:

- PySCIPOpt: `6.3.0`
- Installation mode: binary wheel only, without dependency replacement (`--only-binary=:all: --no-deps`)
- Wheel: CPython 3.12, x86_64, manylinux
- `pip check`: `No broken requirements found.`
- SCIP model initialization: **SUCCESS**

## Dedicated test

Test node:

```text
tests/test_exp21l_cdu_above_pinch_scip.py::test_scip_backend_solves_toy_and_preserves_physical_balances
```

Command used:

```bash
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  /home/github-runner/refinery-ci/venv/bin/python -m pytest -q \
  tests/test_exp21l_cdu_above_pinch_scip.py::test_scip_backend_solves_toy_and_preserves_physical_balances \
  --junitxml=/home/github-runner/refinery-ci/reports/scip-validation-20261219-145549.xml
```

Observed result:

```text
.                                                                        [100%]
1 passed in 1.46s
TEST_EXIT=0
```

## Generated server-side evidence

The execution script generated these files on the self-hosted server:

- Markdown report: `/home/github-runner/refinery-ci/reports/scip-validation-20261219-145549.md`
- Full log: `/home/github-runner/refinery-ci/reports/scip-validation-20261219-145549.log`
- JUnit XML: `/home/github-runner/refinery-ci/reports/scip-validation-20261219-145549.xml`

These paths refer to files on the server; the files themselves have not been uploaded to this repository.

## Interpretation and limitations

This run closes the earlier local test gap caused by the missing `pyscipopt` package. It confirms that PySCIPOpt imports, SCIP initializes, and the dedicated toy-network test including physical-balance checks passes in the local environment.

It does **not** prove that the full CDU optimization problem is solved or optimal. The previously documented full-CDU run reached its 300-second time limit without an available primal solution. No claim of full-CDU feasibility, optimality, or field validation is made here.

## GitHub Actions distinction

This was a manually initiated test on the self-hosted server. It is not a new GitHub Actions run and does not change the previously reported Actions quota status.
