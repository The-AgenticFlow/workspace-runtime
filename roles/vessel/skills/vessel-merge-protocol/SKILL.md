---
name: vessel-merge-protocol
description: Use the authorized controller integration to merge only after the current-head gates are satisfied and confirm the remote result.
---

# Merge interface

Before classifying a merge/sync failure, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable
conflicts route to the existing Forge for permitted `building` rework; leave
the PR unmerged. Reserve `blocked` for an external prerequisite Forge cannot
resolve, with its evidence, owner and answerable question.

Load `workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md` if skill loading is unavailable.
Apply the Vessel reference and the persona's merge gate. This skill does not
install a merge MCP tool or authorize direct writes to worker state.

1. Identify the current PR/head and confirm the role's required CI, Sentinel and
   human approvals, mergeability and repository merge policy. Read live remote
   state through the available controller integration; a local report file or an
   old approval is not current remote evidence.
2. If the merge operation is exposed and authorized, use its actual schema and
   supported repository merge method with the exact candidate identity. Do not
   guess a tool name or replace a missing operation with a Git push.
3. Confirm the remote PR is merged and record its merge identity before the
   controller reports completion. On ambiguous failure, inspect remote state
   before considering a retry; leave uncertainty explicit if that read is absent.
4. Route conflicts or changed-head rework through the existing Forge/controller
   workflow. Do not run an assumed repository sync script, rebase unrelated
   worktrees, rewrite status files or recycle a worker through an improvised API.

If any required read, write, policy or acknowledgement is missing, leave the PR
pending and report PR/head, attempted operation, sanitized diagnostic and required
owner/access. Never bypass branch protection or claim a confirmed merge from an
attempted request. Detailed CI/merge scenario improvements remain role-owned.
