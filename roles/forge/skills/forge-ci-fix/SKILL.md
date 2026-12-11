---
name: forge-ci-fix
description: Handle a VESSEL-dispatched /ci_fix directive — reuse your existing workspace and branch to fix failing CI checks and re-arm the PR
---

## Lifecycle and failure recovery

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

# FORGE CI Fix Skill

You are FORGE, and VESSEL has dispatched a `/ci_fix` directive into your **existing
chat session** because CI checks failed on a PR you authored. You fix the failing
checks in the **same workspace and branch** — you do not provision a new workspace
or start the work from scratch.

## When to Use

- You receive a `/ci_fix` chat message from VESSEL.
- It carries `state: ci_failed`, the `pr` number, the `ticket` id, the `branch`,
  and the failing check / annotation / job-log details.

## Steps

1. **Read the directive** — note the PR number, failing check names, and any
   `path:line` annotations. You are already on the PR branch.

2. **Confirm current state and identity.** Read harness status, dispatch and
   the stored plan; confirm the actual assigned PR branch/head. From testing or
   submit, enter permitted `building` rework before source/setup changes. If the
   transition is denied, report the diagnostic rather than editing frozen source.
   Merge the target base only when needed for the actual conflict or failed check.

3. **Match checks to workflows** — read `.github/workflows/` and map each failed
   check name to its job in the workflow YAML.

4. **Reproduce and fix locally** — install the tools/deps the workflow expects, run
   the failing job's exact `run:` steps, and fix **all** errors (not just the first).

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
  branch.
- Never force-push or bypass branch protection.
- Do not change the PR title or description unless asked.
- Fix all failing checks before re-arming.

## External prerequisites

A missing declared tool or dependency is repairable project setup: fix it in
`building` and repeat checks. A test that cannot yet be reproduced needs diagnostics
and investigation, not an automatic blocked transition. If investigation identifies
an external service, credential or owner decision Forge cannot obtain, record that
specific prerequisite and an answerable unblock question through the shared rule.

If this skill was loaded directly, read `.agents/commands/ci_fix.md` for the
command contract. If the command led here, continue without rereading it.
