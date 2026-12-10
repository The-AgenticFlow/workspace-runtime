---
name: review
description: Produce and record an evidence-based Sentinel verdict for an exact plan, testing candidate or recorded PR round.
---

# /review

Load `workspace/sentinel-review`, `workspace/sentinel-criteria` and
`workspace/shared-harness-protocol` with `read_skill`. If unavailable, read
`.agents/skills/sentinel-review/SKILL.md`,
`.agents/skills/sentinel-criteria/SKILL.md` and
`.agents/skills/shared-harness-protocol/SKILL.md`. Apply the phase-specific procedure
and report contract selected by the review skill before deciding.

Inputs: actual dispatch/requirements, current status, stored plan, exact review
revision/round/head, relevant source/tests/standards, A2A results when testing,
and recorded PR/diff/remote checks when reviewing submit. Missing input is a
recorded gap, not permission to invent an artifact or approve a default state.

Read status/dispatch/plan and inspect the applicable source/diff read-only. Select
checks that establish acceptance and plausible regressions. Keep the report at a
permitted absolute review-artifact path. Map criteria to evidence, classify failures
and write actionable findings with owners. Do not approve failed or unverified
required criteria. Recheck target identity before the phase-owned harness decision.

Output: report and justified approve/reject verdict for the exact target, command
outcome and confirmed resulting state, pending evidence/delivery and next owner.
If state changed, reassess rather than replaying the old decision. On a timeout
or denied write, inspect whether that verdict was recorded before retrying; never
substitute GitHub-only review, direct store edits or a local status file.

A re-review checks fixes and relevant regressions for the new target and preserves
prior findings as history. It does not reuse old approvals or silently drop an
unresolved criterion. Stop at the recorded review boundary; Forge owns rework,
Vessel owns merge readiness and confirmed merge.
