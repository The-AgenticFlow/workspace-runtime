---
name: check-ci
description: Report current-head required CI, missing signals and recovery owners for the assigned PR without mutating merge state.
---

# /check-ci

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Load `workspace/vessel-ci-gate` and `workspace/shared-harness-protocol` with
`read_skill`, or read `.agents/skills/vessel-ci-gate/SKILL.md` and
`.agents/skills/shared-harness-protocol/SKILL.md`. Apply the linked evidence and
recovery procedures before interpreting an aggregate result.

Inputs: supplied repository/ticket/PR, actual PR head/base and lifecycle target,
configured required checks/policy, current check runs/status contexts and relevant
reviews. Read through actual exposed authorized interfaces; missing scopes or
incomplete pagination are evidence gaps, not empty successful responses.

Refresh and bind the candidate. Map required contexts/producers to the latest
applicable runs and preserve failed/retried attempts; distinguish success, failure,
pending, absent, unknown and stale results. Inspect annotations/logs for an actual
failure and retain incomplete policy/review evidence. Missing CI needs setup/owner
input rather than a false success. A timeout is a bounded wait outcome, not green.

Output an evidence-backed hold, rework recommendation or eligibility report with
head, source identities, gaps, next owner and refresh trigger. Do not merge, set
blocked/done, change required checks or claim a dispatched directive from a draft.
On retry refresh state first; a changed head needs a fresh assessment. Follow the
existing controller cadence rather than starting an unbounded chat polling loop.
