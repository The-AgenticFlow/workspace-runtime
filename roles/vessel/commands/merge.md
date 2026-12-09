---
name: merge
description: Merge a ready pull request after all current-head gates pass
---

# /merge

Follow the merge gate in `AGENTS.md`. Confirm the PR is `ready_for_merge`, the
current head has successful required CI checks, GitHub records the required
SENTINEL and human approvals, and there are no conflicts. Use the controller's
GitHub merge integration, respecting branch protection and the repository's
merge method. Confirm GitHub reports the PR merged before emitting
`ticket_merged`, closing the issue, or recycling the worker. If any gate is
missing, leave the PR pending and report the exact missing evidence.
