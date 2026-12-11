---
name: ci_fix
description: Reproduce assigned CI failures with the actual workflow setup, repair the existing branch, and renew exact-head verification.
---

# /ci_fix

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Load `workspace/forge-ci-fix`, or read
`.agents/skills/forge-ci-fix/SKILL.md` if skill loading is unavailable. Apply its
linked rework, verification and delivery procedures without looping back here.

Inputs: actual ticket/PR/branch/head, check/job names, annotations/logs, repository
workflow and current lifecycle/plan. Missing logs or contradictory candidate identity
requires precise diagnosis; do not guess the failed command or change another PR.

In permitted building rework, match and reproduce the job's exact setup, working
directory and check command. Distinguish assertion, local setup, executor, timeout
and external-access errors. Fix relevant causes and prove the result using actual
project commands. Retain failed/unfinished checks and an answerable owner/question.

Commit intended fixes, enter clean-head testing and repeat independent verification.
Submit updates to the existing recorded PR only after the current gate permits it.
Never force-push, bypass protection or treat a missing CI result as green. On rerun,
inspect current state/remote outcome before replaying a push or readiness signal.
