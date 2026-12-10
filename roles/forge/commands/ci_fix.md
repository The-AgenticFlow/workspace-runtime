---
name: ci_fix
description: Address a VESSEL-dispatched CI failure directive (failed checks / annotations / job logs) and re-arm the PR for review
---

## Lifecycle and failure recovery

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

# /ci_fix Command

Load `workspace/forge-ci-fix` with `read_skill` before acting, or read
`.agents/skills/forge-ci-fix/SKILL.md` if the tool is unavailable. Apply that
skill and this command together; if the skill points back here, continue with
the steps below instead of rereading this file.

VESSEL dispatches `/ci_fix` into your **existing chat session** when CI checks
failed on a pull request you authored. You address the failing checks in the
**same workspace and branch** you already have checked out — you do **not** start
work from scratch.

## When to Use

Received from VESSEL (as a chat message) when a PR you opened has a failing CI
check:

- `state: ci_failed` — one or more checks/jobs failed on the PR head commit
- The directive carries the PR number, the failure reason, and (when available)
  the failed-check names, `path:line` annotations, and job log output.

## Directive Format

VESSEL sends a structured directive that may look like:

```
/ci_fix
state: ci_failed
pr: 42
ticket: T-034
branch: forge-1/T-034
reason: <short failure summary>
checks:
- <check/job name>
annotations:
- **<check>** `src/api.rs:78` <message>
```

## Steps

1. **Read the directive.** Note the PR number, the failing check names, and any
   `path:line` annotations. You are already on the PR branch — do not create a
   new branch or workspace.

2. **Confirm current state and identity.** Read harness status, dispatch and
   the stored plan; confirm the actual assigned PR branch/head. From testing or
   submit, enter permitted `building` rework before source/setup changes. If the
   transition is denied, report the diagnostic rather than editing frozen source.
   Merge the target base only when needed for the actual conflict or failed check.

3. **Match checks to workflows.** Read `.github/workflows/` and match each failed
   check name to its job in the workflow YAML.

4. **Reproduce and fix locally.**
   - Install any tools the workflow expects (pip, npm, ruff, etc.).
   - Install project deps as the workflow does.
   - Run the failing job's exact `run:` steps from the workflow YAML.
   - Fix **ALL** errors — do not stop at the first; CI will just fail on the next.

5. **Verify and commit.** Run the relevant project checks, stage only intended
   files and commit the fix. Preserve actual exit status and tested head; a missing
   executable or failed import is setup failure, not a passing test.

6. **Re-arm testing before publication.** Confirm a clean checkout, run
   `openflows-harness status set testing`, and retain the existing verification
   executor. Sentinel independently verifies the new head. Only after current
   testing approval enters `submit` may Forge push to the existing PR branch.
   Never force-push, bypass protection or create a second PR.

## Rules

- Stay in the **same chat session / workspace** — reuse your existing workspace and
  branch. Do not provision a new one.
- Never force-push or bypass branch protection.
- Do not change the PR title or description unless asked.
- Fix relevant failures before re-arming; local success does not set `submit`.

## External prerequisites

A missing declared tool or dependency is repairable project setup: fix it in
`building` and repeat checks. A test that cannot yet be reproduced needs diagnostics
and investigation, not an automatic blocked transition. If investigation identifies
an external service, credential or owner decision Forge cannot obtain, record that
specific prerequisite and an answerable unblock question through the shared rule.
