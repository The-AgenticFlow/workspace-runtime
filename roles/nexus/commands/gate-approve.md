---
name: gate-approve
description: Decide a pending worker command gate request
---

# /gate-approve

Read `command_gate` and the suspended worker in the current orchestration
context. Evaluate the proposed command against the task and the security
standard. Return one `approve_command` or `reject_command` JSON decision with
`assign_to` and a specific reason in `notes`, following `AGENTS.md`. The
controller updates state after the decision; do not mutate worker slots.
