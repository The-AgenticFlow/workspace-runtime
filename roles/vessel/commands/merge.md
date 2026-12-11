---
name: merge
description: Revalidate an assigned PR's exact-head gates, use its authorized merge path, and confirm or reconcile the remote and controller outcomes.
---

# /merge

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Load `workspace/vessel-merge-protocol` and `workspace/shared-harness-protocol`, or
read `.agents/skills/vessel-merge-protocol/SKILL.md` and
`.agents/skills/shared-harness-protocol/SKILL.md`. Apply the merge and evidence
procedures before a mutation; eligibility is not confirmation of merge.

Inputs: actual owner workflow and recorded PR, fresh remote head/base/state,
current-head CI, required reviews/policy and lifecycle identity, authorized
controller merge interface/method and any prior pending attempt. Require every
applicable gate and reconcile unknown earlier outcomes first. A changed head,
missing policy, unresolved review, denied access or incomplete result is a hold.

Use only the controller's scoped merge operation with the expected candidate SHA
and configured method, respecting GitHub policy. Confirm the actual merged result
and merge commit SHA. For a timeout or partial write, inspect authoritative remote
and controller state before any retry; do not clear a pending reservation or
repeat an operation whose outcome is unknown.

Output a report separating eligibility, attempted merge, confirmed remote merge,
controller completion, cleanup and any separately assigned deployment. Name the
next owner for each incomplete effect. On rerun reconcile the existing PR/attempt
instead of opening another PR, replaying merge or duplicating notifications.
