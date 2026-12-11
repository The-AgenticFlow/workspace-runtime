---
name: vessel-ci-gate
description: Evaluate current PR/head CI and required-check evidence, including mixed, missing, pending, stale and flaky results, before a Vessel readiness decision.
---

# Current-head CI evidence

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Before selecting tools, load `workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md` if skill loading is unavailable.
Apply its Vessel reference and qualification procedure for the actual consumer;
these examples do not install an interface or authorize direct store writes.

Read [evidence.md](../vessel-merge-protocol/references/evidence.md) before selecting
reads or interpreting results. Apply [recovery.md](../vessel-merge-protocol/references/recovery.md)
for failed, missing, stale, pending or ambiguous evidence. These procedures describe
controller workflow operations, not preinstalled MCP tool names.

Use supplied identity plus authorized fresh PR, check/status, review and policy
reads. Identify the actual required contexts, producers and candidate; do not infer
requirements from typical job names or treat empty check sets as success. Preserve
source completeness, unknowns and all relevant attempts.

Return the report from [reporting.md](../vessel-merge-protocol/references/reporting.md):
observed required/optional checks and policy, candidate identity, ready/hold/rework
reason, exact next owner/action and refresh condition. This check alone neither
merges nor records a lifecycle transition. If merge is requested, use
`vessel-merge-protocol` to revalidate the complete gate and handle partial outcomes.
