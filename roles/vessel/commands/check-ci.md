---
name: check-ci
description: Check current-head CI and mergeability for a pending pull request
---

# /check-ci

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Identify the PR and its current head SHA from `pending_prs`. Query the GitHub
check runs or status checks for that exact head using the controller's GitHub
integration. Report failed, pending, and successful required checks separately;
include missing or timed-out checks as incomplete evidence. Check mergeability
as well. Follow the PR-state monitor in `AGENTS.md`; only a current-head green
result can advance a PR toward merge.
