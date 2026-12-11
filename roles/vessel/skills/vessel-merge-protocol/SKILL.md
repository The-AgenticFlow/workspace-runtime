---
name: vessel-merge-protocol
description: Decide and execute an authorized exact-head PR merge through the controller, confirm its outcome, or reconcile a pending/partial merge without duplicate side effects.
---

# Verified merge decisions

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Before selecting tools, load `workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md` if skill loading is unavailable.
Apply its Vessel reference and qualification procedure for the actual consumer;
these examples do not install an interface or authorize direct store writes.

Read [evidence.md](references/evidence.md) for the identity and evidence gate, then
[merge.md](references/merge.md) before any merge attempt, completion or reconciliation.
Use [recovery.md](references/recovery.md) when checks, reviews, conflicts, access or
remote outcomes are incomplete. Write the [readiness/outcome report](references/reporting.md)
without inventing a controller action schema or treating a draft as delivered.

Keep the current recorded candidate and owner workflow. A local review report,
old approval, successful optional check or ready_for_merge label does not replace
fresh exact-head prerequisites. Never bypass protection, force-push, mutate worker
store state or synchronize unrelated worktrees. The controller owns state and
completion; `openflows-harness merge done` is not a manual merge-recording path.

Only for an assigned deployment, rollout or rollback, apply
[deployment.md](references/deployment.md). A merge task does not authorize those
operations. Specialist skills are conditional tools for that work, not proof of
installed SDK/browser/cloud access or permission to publish a report externally.
