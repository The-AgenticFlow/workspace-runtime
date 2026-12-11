---
name: forge-coding
description: Implement an approved Forge change, repair code or setup, verify acceptance, and prepare an exact-head delivery handoff.
---

# Implementation and delivery

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Read [delivery-contract.md](references/delivery-contract.md) before implementation,
rework transitions or PR operations. It binds actions to current role/branch/state;
the shared harness protocol remains the common lifecycle source.

Load conditional procedures at the step that needs them:

- Before selecting or interpreting checks, apply
  [verification.md](references/verification.md): risk-based tests, setup, real exit
  status, timeout recovery and executor reproducibility.
- For review findings, conflicts or failed CI, apply
  [rework.md](references/rework.md) before editing frozen source or replaying work.
- For a deployment task, apply [deployment.md](references/deployment.md) before
  planning target changes or performing an authorized rollout.
- For UI, art, artifacts, MCP or skill creation, select the relevant role skill
  through [specialists.md](references/specialists.md). Load only its needed section.

Follow the assigned repository's conventions and approved plan in focused changes.
Keep source findings, tests/results/head, finding-to-fix mapping, remaining gaps and
next owner. Stage intended files explicitly and preserve unrelated work. Do not
claim a gate, remote test, PR or deployment succeeded because local checks passed.

Owner: OpenFlows maintainers (Forge/runtime). Installed references resolve from
this skill under `.agents/skills/forge-coding/references/`. Missing tools/links need
precise diagnosis and permitted repair or escalation, not invented capability.
