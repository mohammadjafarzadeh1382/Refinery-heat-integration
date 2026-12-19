#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="/home/github-runner/refinery-ci/repo"
VENV="/home/github-runner/refinery-ci/venv"
BRANCH="feature/pta-engine-v0.1"
REPORT_DIR="/home/github-runner/refinery-ci/reports"
STAMP="$(date +%Y%m%d-%H%M%S)"
LOG="$REPORT_DIR/exp21m-validation-$STAMP.log"
FOCUSED_JUNIT="$REPORT_DIR/exp21m-focused-$STAMP.xml"
FULL_JUNIT="$REPORT_DIR/exp21m-full-suite-$STAMP.xml"
mkdir -p "$REPORT_DIR"
exec > >(tee -a "$LOG") 2>&1
echo "===== EXP-21M LOCAL VALIDATION ====="
date -Is
cd "$ROOT"
test -x "$VENV/bin/python"
test "$(git branch --show-current)" = "$BRANCH" || { echo "STOP: expected branch $BRANCH"; exit 2; }
rm -rf __pycache__ scripts/__pycache__ tests/__pycache__
if [[ -n "$(git status --porcelain)" ]]; then
  echo "STOP: local changes exist; refusing to overwrite or mix them."
  git status --short
  exit 3
fi
echo "===== SYNC GITHUB ====="
git fetch origin "+refs/heads/$BRANCH:refs/remotes/origin/$BRANCH"
git merge --ff-only "origin/$BRANCH"
echo "COMMIT=$(git rev-parse HEAD)"
echo "===== ENVIRONMENT ====="
"$VENV/bin/python" --version
"$VENV/bin/python" -m pip show pyscipopt
"$VENV/bin/python" -m pip check
uname -m
getconf GNU_LIBC_VERSION
free -h
df -h "$ROOT"
echo "===== COMPILE ====="
"$VENV/bin/python" -m compileall -q pta.py pta_segments.py nynas_pta_benchmark.py nrcan_benchmark.py tests scripts
echo "===== FOCUSED SCIP TESTS ====="
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 "$VENV/bin/python" -m pytest -q tests/test_exp21l_cdu_above_pinch_scip.py --junitxml="$FOCUSED_JUNIT"
echo "===== FULL TEST SUITE ====="
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 "$VENV/bin/python" -m pytest -q --junitxml="$FULL_JUNIT"
echo "===== MEMORY SAFETY GATE ====="
AVAILABLE_KB="$(awk '/MemAvailable:/ {print $2}' /proc/meminfo)"
AVAILABLE_MB="$((AVAILABLE_KB / 1024))"
printf 'MemAvailable=%s MiB\n' "$AVAILABLE_MB"
if (( AVAILABLE_KB < 524288 )); then
  echo "EXP21M_RUN=SKIPPED_LOW_MEMORY"
  echo "Reason: less than 512 MiB available; host has no swap."
  echo "No full-CDU solver run was started."
  echo "FOCUSED_JUNIT=$FOCUSED_JUNIT"
  echo "FULL_JUNIT=$FULL_JUNIT"
  echo "LOG=$LOG"
  exit 0
fi
echo "===== RUN EXP-21M: SCIP FEASIBILITY EMPHASIS ====="
RUN_EXIT=0
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout --signal=INT --kill-after=15s 360s "$VENV/bin/python" scripts/run_exp21m_cdu_scip_feasibility_emphasis.py --time-limit 300 || RUN_EXIT=$?
echo "===== EXP21M RESULT ====="
echo "RUN_EXIT=$RUN_EXIT"
RESULT="results/hen-screening/EXP-21M-CDU-ABOVE-PINCH-SCIP-FEASIBILITY-2026-12-19.json"
if [[ -f "$RESULT" ]]; then cat "$RESULT"; else echo "No result JSON was produced."; fi
rm -rf __pycache__ scripts/__pycache__ tests/__pycache__
echo "===== FINAL ====="
echo "COMMIT=$(git rev-parse HEAD)"
echo "WORKTREE:"
git status --short
echo "FOCUSED_JUNIT=$FOCUSED_JUNIT"
echo "FULL_JUNIT=$FULL_JUNIT"
echo "LOG=$LOG"
echo "RESULT=$RESULT"
exit "$RUN_EXIT"
