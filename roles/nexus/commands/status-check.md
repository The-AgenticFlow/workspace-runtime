---
name: status-check
description: Summarize workers, tickets, pull requests, and pending approvals
---

# /status-check

Read the current orchestration context (`worker_slots`, `tickets`,
`pending_prs`, `command_gate`, and `flow_recovery`). Report counts and identify
any stalled work or pending approval. Do not infer live state from an old
summary. For the controller's next action, follow the decision priority in
`AGENTS.md` and return exactly one permitted JSON decision.
