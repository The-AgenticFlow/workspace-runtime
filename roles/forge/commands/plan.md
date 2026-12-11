---
name: plan
description: Investigate the assigned source and submit a bounded acceptance-mapped plan for independent review.
---

# /plan

Load `workspace/forge-planning` and `workspace/shared-harness-protocol`, or read
`.agents/skills/forge-planning/SKILL.md` and
`.agents/skills/shared-harness-protocol/SKILL.md` when skill loading is unavailable.
Apply the planning procedure and its linked delivery contract.

Inputs: current dispatch/status, actual branch/workspace, supplied chat plan path,
source/tests/setup/CI findings and current feedback when revising. Read-only source
inspection is allowed before approval; source edits/setup/builds are not.

Map requirements to concrete changes, files, checks and segment exit conditions.
For missing essential scope/target/access, preserve findings and one precise
question/owner. Never guess infrastructure, a chat ID, branch or test command.

Write only the allowed plan/coordination artifacts, upload the actual supplied plan
path and set plan_ready only after a successful upload. For an uncertain write,
reconcile the intended stored plan/revision through the delivery contract before
retrying or signaling readiness. Preserve stored revision
and round, then wait for the notification without polling loops. On resume read
current state; an older approval cannot override a newer block or rework state.
For rejection, revise the stored target through planning and resubmit. Do not
create a PR, stage unrelated source or implement from a draft plan.
