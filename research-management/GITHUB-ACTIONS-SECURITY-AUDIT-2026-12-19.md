# GitHub Actions Security Audit — 2026-12-19

## Scope and method

Reviewed all 56 workflow files under `.github/workflows/` on branch `feature/pta-engine-v0.1`. The review covered event triggers, declared token permissions, runner selection, checkout/execution paths, and conditional repository-write steps. This was a static configuration review; no workflow was executed.

## Findings

### 1. No workflow currently targets the self-hosted runner

- All 56 workflows reviewed use GitHub-hosted `ubuntu-latest` runners.
- No workflow contains a `self-hosted` runner label.
- In particular, `.github/workflows/pta-ci.yml` still uses `ubuntu-latest` for both the main test job and the SCIP diagnostic job.
- The configured server runner is therefore not yet used by repository workflows. GitHub Actions quota remains an operational blocker; the successful 73-pass/1-skip run was a manual local run on the server, not a GitHub Actions run.

### 2. Pull-request workflows with write-capable tokens — high priority

Twenty-two workflows have a `pull_request` trigger. Fifteen of those declare top-level `permissions: contents: write` while executing code from the pull-request checkout. This includes:

- `acquire-industryheat-eu.yml`
- `acquire-oil019-sample.yml`
- `inspect-epa-component1-schema.yml`
- `inspect-epa-component2-schema.yml`
- `inspect-eu28-workbook.yml`
- `pta-ci.yml`
- `validate-epa-icr.yml`
- `validate-kuwait-cdu.yml`
- `validate-min-matches-benchmarks.yml`
- `validate-nynas-refinery.yml`
- `validate-openhens.yml`
- `validate-opsu-2026.yml`
- `validate-pinchco-benchmarks.yml`
- `validate-pinchco-literature-2018.yml`
- `validate-pinchco-small-networks.yml`

Even where a later commit/push step is gated to `github.event_name == 'push'`, the job itself executes pull-request code while the workflow has a write-capable `GITHUB_TOKEN`. This is not an acceptable configuration for untrusted PR code, particularly for same-repository PRs where fork-token restrictions do not provide the same protection. `pta-ci.yml` is especially straightforward to harden because its jobs perform tests and artifact upload but do not need repository write access.

### 3. Confirmed unsafe write path in EPA Component 2 workflow — critical

`inspect-epa-component2-schema.yml` has both `pull_request` and `workflow_dispatch` triggers, declares `contents: write`, and runs a step that fetches/resets against `origin main`, commits generated files, and pushes to `main`. Unlike the other inspected auto-commit workflows, this step has no visible `if: github.event_name == 'push'` guard. A pull-request event can therefore reach a repository-write path. This workflow must not be moved to a self-hosted runner and its PR path must be disabled or separated into a read-only validation job before further use.

### 4. No dangerous privileged event trigger found in the reviewed set

No `pull_request_target`, `workflow_run`, or `issue_comment` trigger was found in the 56 workflow files reviewed. This reduces one class of cross-event privilege escalation risk, but does not resolve the write-token exposure described above.

## Required remediation before any self-hosted use

1. Keep all current workflows on GitHub-hosted runners until the security changes below are completed.
2. Remove write permissions from test/validation jobs. Grant `contents: write` only to a separate job that does not execute pull-request-controlled code and runs only on trusted push events.
3. For `inspect-epa-component2-schema.yml`, remove the PR-triggered path to the commit/push step; preferably split read-only PR validation from the trusted push-only archival job.
4. Set `pta-ci.yml` to `permissions: contents: read` (or narrower) because its current test and artifact tasks do not require repository writes.
5. Review the remaining 14 write-enabled PR workflows and split validation from archival/commit jobs before retaining PR triggers.
6. Only after remediation, add a narrowly scoped self-hosted workflow for trusted branch pushes. Do not execute fork or otherwise untrusted PR code on the personal server. Do not use `pull_request_target` to check out or execute PR code.
7. Keep the runner repository-scoped, run it as the dedicated non-root account, and use protected-branch/review controls for any workflow allowed to access it.

## Remediation completed after the initial audit

Two targeted changes were made on this branch and re-read from GitHub to verify the resulting file contents:

1. `.github/workflows/pta-ci.yml`: changed top-level token permission from `contents: write` to `contents: read`. Its tests and artifact uploads do not require repository write access.
2. `.github/workflows/inspect-epa-component2-schema.yml`: removed the `pull_request` trigger. This workflow performs archival commits and pushes to `main`; it now runs only for trusted `push` events on `main` or an authorized manual dispatch. This prevents PR code from reaching the write-capable archival job.

The original inventory counts above describe the state at the time of the audit. After these changes, the count of PR-triggered workflows declaring `contents: write` is reduced from 15 to 13, and the identified EPA Component 2 PR-to-main write path is closed.

## Current decision

No workflow was dispatched. The self-hosted runner remains unused by GitHub Actions. The remaining 13 write-enabled PR workflows still require hardening before any self-hosted runner migration. PR #3 remains Draft and unmerged.

## Verification notes

- Workflow inventory: 56 files.
- Runner target: 56 GitHub-hosted `ubuntu-latest`; 0 self-hosted targets found.
- PR-triggered workflows: 22.
- PR-triggered workflows declaring `contents: write`: 15.
- Privileged triggers `pull_request_target`, `workflow_run`, `issue_comment`: none found.
- This is a static review of workflow YAML, not a runtime penetration test or a review of every third-party action implementation.
