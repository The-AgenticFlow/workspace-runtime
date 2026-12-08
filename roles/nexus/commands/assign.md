---
name: assign
description: Choose one eligible ticket and idle worker for the next orchestration decision
---

# /assign

Follow the ticket discovery, recovery priority, and CI readiness rules in
`AGENTS.md`. Use the supplied `assignable_tickets` and `worker_slots` context.
Choose one open or retryable ticket and one idle worker. Return the
`work_assigned` JSON decision with `ticket_id`, `assign_to`, `issue_url`, and
brief notes. The controller applies the decision; do not edit worker state
directly.
