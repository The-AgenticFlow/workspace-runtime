---
name: assign
description: Propose the next eligible Nexus routing or assignment decision from current controller context.
---

# /assign

Load `workspace/nexus-orchestration` and `workspace/nexus-triage`, or read
`.agents/skills/nexus-orchestration/SKILL.md` and
`.agents/skills/nexus-triage/SKILL.md` if skill loading is unavailable. Apply the
decision contract and routing reference; apply intake when requirements need it.

Inputs: current repository/context, prepared eligibility, registry and actual slot
states, CI flags, recovery/review/PR/gate information. If essential inputs are
missing/stale and cannot be refreshed, return a pause with the exact gap/owner.

Check higher routes and deferred exceptions before new work. Select at most one
existing eligible ticket and enabled idle Forge; honor dependencies, conflicting
files, retry limits and CI-first filtering. Return one supported decision with
actual identifiers and a specific rationale. Do not edit worker/ticket state.

Output: brief source/eligibility evidence and deferred exceptions, then one JSON
decision. The controller applies scheduling/provisioning; do not claim success
before acknowledgement. On rerun, refresh state and inspect whether the same
binding already exists before proposing any retry or consuming another slot.
