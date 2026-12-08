---
name: check-ci
description: Check current-head CI and mergeability for a pending pull request
---

# /check-ci

Identify the PR and its current head SHA from `pending_prs`. Query the GitHub
check runs or status checks for that exact head using the controller's GitHub
integration. Report failed, pending, and successful required checks separately;
include missing or timed-out checks as incomplete evidence. Check mergeability
as well. Follow the PR-state monitor in `AGENTS.md`; only a current-head green
result can advance a PR toward merge.
