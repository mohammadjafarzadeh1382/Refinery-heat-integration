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

## Remediation completed

The 13 previously identified write-enabled pull-request workflows were separated from pull-request validation. Their original `pull_request` triggers were removed, and each archival job is now explicitly restricted to `refs/heads/main`. They retain `contents: write` only for trusted main-branch push/manual archival runs:

- `acquire-industryheat-eu.yml`
- `acquire-oil019-sample.yml`
- `inspect-epa-component1-schema.yml`
- `inspect-eu28-workbook.yml`
- `validate-epa-icr.yml`
- `validate-kuwait-cdu.yml`
- `validate-min-matches-benchmarks.yml`
- `validate-nynas-refinery.yml`
- `validate-openhens.yml`
- `validate-opsu-2026.yml`
- `validate-pinchco-benchmarks.yml`
- `validate-pinchco-literature-2018.yml`
- `validate-pinchco-small-networks.yml`

A separate `.github/workflows/dataset-pr-readonly.yml` now handles pull requests affecting datasets, tests, scripts, PTA modules, or workflow files. It declares `permissions: contents: read`, sets `persist-credentials: false` on checkout, installs only the repository development requirements, compiles the Python implementation/scripts/tests, and runs `pytest`. It has no repository-write step.

The earlier EPA Component 2 archival workflow also has no `pull_request` trigger and its job is restricted to `refs/heads/main`. The PTA workflow remains pull-request capable with `contents: read`.

All modified files were fetched again from GitHub after the changes. The resulting configuration has no `contents: write` workflow triggered by `pull_request`. The remaining pull-request workflows are read-only.

## Current decision

No workflow was dispatched. All workflows remain on GitHub-hosted `ubuntu-latest`; the self-hosted runner remains unused by GitHub Actions. GitHub Actions quota remains an operational blocker, so the new PR validation workflow has not been run in GitHub Actions. PR #3 remains Draft and unmerged.

## Verification notes

- Initial inventory: 56 workflows; one additional read-only PR workflow has since been added (57 total).
- All 57 workflows use GitHub-hosted `ubuntu-latest`; 0 self-hosted targets.
- The 13 archival workflows listed above no longer have PR triggers and are restricted to main.
- EPA Component 2 archival workflow: PR trigger removed and main-branch guard added.
- PTA CI: `contents: read`.
- New dataset PR validation: `contents: read`, checkout credentials disabled, compile + unit tests.
- No `contents: write` workflow remains on a `pull_request` trigger.
- No `pull_request_target`, `workflow_run`, or `issue_comment` triggers were found in the initial inventory.
- This is a static YAML review. GitHub Actions execution, branch-protection enforcement, and third-party action implementation review remain separate checks.


---

## Corrective addendum — verified post-remediation state (2026-12-19)

This addendum supersedes the earlier "Findings" and "Required remediation" descriptions wherever they conflict with the post-remediation state below. The earlier sections are retained as a historical record of the initial audit, not as the current configuration.

### Current workflow inventory

The branch now contains 57 workflow files, including the subsequently added `.github/workflows/dataset-pr-readonly.yml`.

The post-remediation static review recorded in the repository work log found:

- All 57 workflows target GitHub-hosted `ubuntu-latest`; none targets `self-hosted`.
- No workflow with a `pull_request` trigger retains `contents: write`.
- The 13 archival workflows listed in the remediation section have had their `pull_request` triggers removed and their jobs restricted to `github.ref == 'refs/heads/main'`.
- `.github/workflows/inspect-epa-component2-schema.yml` has no `pull_request` trigger and its job is restricted to the main branch.
- `.github/workflows/pta-ci.yml` uses read-only contents permission.
- `.github/workflows/dataset-pr-readonly.yml` is the dedicated read-only PR validation workflow. It uses `contents: read`, `persist-credentials: false`, compilation and pytest; it does not commit or push.
- The initial audit found no `pull_request_target`, `workflow_run`, or `issue_comment` triggers. The later corrective review did not report a new occurrence.

### Important scope limits

- These findings are static YAML/configuration checks, not a penetration test or runtime proof.
- The PR read-only workflow compiles the core PTA modules, scripts and tests and runs pytest. It does not individually execute every dataset acquisition/archival workflow on PRs.
- No workflow was dispatched as part of this remediation. GitHub Actions quota was exhausted at the time of the work.
- The configured repository runner on the project server has not been assigned to any workflow and has not run GitHub Actions jobs.
- A manual pytest run on the server (73 passed, 1 skipped, exit code 0) is separate from GitHub Actions CI.

### Branch protection and runner administration remain unverified

The connected GitHub integration could not read the branch-protection endpoint (HTTP 403 / insufficient administration access). Repository runner metadata and Actions administration settings were also not confirmed through that connection. Therefore this audit does not claim that branch protection, required reviews, runner group restrictions, or Actions policy settings are enabled.

Before any self-hosted workflow is enabled, an administrator must verify branch protection/rulesets, repository runner scope and access controls, and the runner service account's filesystem/sudo permissions. Do not run untrusted pull-request code on this runner. Do not use `pull_request_target` to check out or execute PR code.

### Current PR status

PR #3 remains open, Draft, and unmerged. It must remain Draft until independent technical review and manuscript-readiness checks are complete.
