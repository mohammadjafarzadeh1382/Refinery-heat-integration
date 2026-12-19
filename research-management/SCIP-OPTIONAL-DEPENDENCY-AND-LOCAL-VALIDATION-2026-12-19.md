# SCIP optional dependency and local validation procedure — 2026-12-19

## Purpose and scope

This note separates two different facts:

1. The repository's default local environment does not install SCIP, so the optional SCIP integration test is skipped.
2. EXP-21L has already been executed in GitHub Actions with the SCIP backend. Its full CDU run reached the 300-second time limit without a primal incumbent. This is a valid `NOT_SOLVED` outcome, not proof of infeasibility.

The optional solver is deliberately kept out of `requirements-dev.txt`. The pinned optional dependency is recorded in `requirements-scip.txt`:

- `pyscipopt==6.3.0`
- The archived EXP-21L result reports SCIP **10.0.2** and PySCIPOpt **6.3.0**.

## Compatibility assessment

The local runner environment previously reported:

- Ubuntu 24.04.4 LTS
- CPython 3.12.3
- Linux x86_64
- A dedicated virtual environment at `/home/github-runner/refinery-ci/venv`
- Approximately 4.2 GB disk available after the preceding full-suite run
- Approximately 364 MiB RAM available after that run; no swap configured

PySCIPOpt's official installation documentation states that PyPI wheels are available for Linux x86_64 and that versions newer than 5.1.1 require glibc 2.28 or newer. The PyPI release page lists a CPython 3.12 manylinux x86_64 wheel for version 6.3.0. Ubuntu 24.04 is a compatible distribution family, but the runner's exact architecture, glibc and wheel compatibility must still be confirmed locally before installation.

Official references:

- PySCIPOpt installation guide: https://pyscipopt.readthedocs.io/en/stable/install.html
- PySCIPOpt 6.3.0 release files: https://pypi.org/project/PySCIPOpt/6.3.0/
- SCIP download guidance: https://www.scipopt.org/

## Existing independent CI evidence

GitHub Actions run [50373898795](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50373898795) completed successfully on 2026-12-18.

The dedicated `scip_diagnostic` job completed all of these steps successfully:

1. Install SCIP backend and project test requirements.
2. Compile SCIP backend and experiment.
3. Verify SCIP backend on analytical toy network.
4. Run EXP-21L CDU above-pinch with SCIP.
5. Validate EXP-21L classification and physical residuals.
6. Upload EXP-21L SCIP result.

The archived artifact is [exp21l-scip-cdu-above-pinch-50373898795](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50373898795). The committed result file is:

`results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json`

It records:

- Solver: PySCIPOpt / SCIP
- Interface version: 6.3.0
- SCIP version: 10.0.2
- 3 equal-CP branches, 9 stages, 90 candidate branch edges
- 15 mandatory-branch cover cuts and 14 symmetry-breaking constraints
- Time limit: 300 seconds
- Solver status: `timelimit`
- Experiment classification: `NOT_SOLVED`
- Primal solution: unavailable
- Optimality proven: false

Because no primal solution exists, no exchanger schedule or physical residuals are available for the full CDU case. The successful workflow means the installation, analytical toy test, execution and classification checks completed; it does not mean the full CDU optimization was solved.

## Safe local installation and validation

Do not install into the system Python. Use the existing project virtual environment, and do not upgrade NumPy, SciPy or other project dependencies as part of this optional installation.

First perform read-only preflight checks:

```bash
cd /home/github-runner/refinery-ci/repo

/home/github-runner/refinery-ci/venv/bin/python --version
uname -m
ldd --version | head -n 1
df -h /
free -h
/home/github-runner/refinery-ci/venv/bin/python -c "import numpy, scipy; print('NumPy', numpy.__version__); print('SciPy', scipy.__version__)"
/home/github-runner/refinery-ci/venv/bin/python -m pip show pyscipopt || true
```

Proceed only if the architecture is `x86_64`, glibc is at least 2.28, and disk/memory headroom is adequate. The previous post-test memory snapshot was low, so check current free memory rather than assuming it is unchanged.

Install only the pinned wheel and do not let pip change the existing numerical stack:

```bash
/home/github-runner/refinery-ci/venv/bin/python -m pip install \
  --only-binary=:all: --no-deps -r requirements-scip.txt
```

Then verify imports, exact versions and dependency consistency:

```bash
/home/github-runner/refinery-ci/venv/bin/python - <<'PY'
import numpy, scipy, pyscipopt
from pyscipopt import Model

m = Model("scip_runtime_smoke_test")
print("PySCIPOpt:", pyscipopt.__version__)
print("SCIP:", m.getMajorVersion(), m.getMinorVersion(), m.getTechVersion())
print("NumPy:", numpy.__version__)
print("SciPy:", scipy.__version__)
PY

/home/github-runner/refinery-ci/venv/bin/python -m pip check
```

The expected interface version is 6.3.0. The expected SCIP major/minor/technical version should be recorded from the runtime, not assumed from the package pin. If import, version checks or `pip check` fail, stop and preserve the original environment; do not attempt a source build or system-wide SCIP installation as an improvised fix.

Run the dedicated SCIP tests first:

```bash
cd /home/github-runner/refinery-ci/repo
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  /home/github-runner/refinery-ci/venv/bin/python -m pytest -q \
  tests/test_exp21l_cdu_above_pinch_scip.py \
  --junitxml=/home/github-runner/refinery-ci/reports/scip-focused.xml
```

Acceptance criteria for the analytical toy-network test are already encoded in the repository test: SCIP runtime metadata is present, the two-match optimum is proven, objective value is 2.0, cover-cut and symmetry counts are correct, and terminal-gap / branch-energy / parent-enthalpy residuals satisfy the test tolerances.

Only after that focused test passes, rerun the full suite:

```bash
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  /home/github-runner/refinery-ci/venv/bin/python -m pytest -q \
  --junitxml=/home/github-runner/refinery-ci/reports/full-suite-with-scip.xml
```

The expected count, if all existing tests remain unchanged and the SCIP test now executes and passes, is 74 passed and 0 skipped. Report the actual result; do not pre-label it as passed.

## Resource and scientific safeguards

- The local runner previously had only about 364 MiB RAM available after the standard suite and has no swap. Do not start the 300-second full CDU MILP locally until a fresh memory check shows adequate headroom.
- The full CDU SCIP solve has already been run by the successful Actions job and is archived as `NOT_SOLVED` after 300 seconds. A local repeat is not needed merely to reproduce that status.
- A time limit is not infeasibility. No primal incumbent means no network schedule, duty allocation or residual validation can be claimed for that full case.
- The analytical toy problem validates the backend interface and physical accounting on a deliberately small network; it does not validate industrial-scale optimality.
- The model remains a restricted fixed equal-CP split / staged superstructure, not a complete refinery HEN design or independent plant validation.
- Do not dispatch new GitHub Actions workflows while the hosted Actions quota is exhausted.

## Current local-host status

As of the latest local full-suite run on synchronized revision `1a5e374bac80f8bb053574842366ad9dbd027f0a`, PySCIPOpt was absent from the host virtual environment. The full suite therefore reported 73 passed and 1 skipped. The procedure above is a controlled next step; no claim is made that PySCIPOpt has been installed on that host or that the local skipped test has already been cleared.
