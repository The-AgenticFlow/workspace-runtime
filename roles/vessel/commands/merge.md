---
name: merge
description: Merge a ready pull request after all current-head gates pass
---

# /merge

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Follow the merge gate in `AGENTS.md`. Confirm the PR is `ready_for_merge`, the
current head has successful required CI checks, GitHub records the required
SENTINEL and human approvals, and there are no conflicts. Use the controller's
GitHub merge integration, respecting branch protection and the repository's
merge method. Confirm GitHub reports the PR merged before emitting
`ticket_merged`, closing the issue, or recycling the worker. If any gate is
missing, leave the PR pending and report the exact missing evidence.
