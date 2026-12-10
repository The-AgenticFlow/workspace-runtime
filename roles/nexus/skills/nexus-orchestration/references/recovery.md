# Monitor and recover without inventing state

Owner: OpenFlows maintainers (Nexus/runtime). Controller context and state boundaries:
[decision-contract.md](decision-contract.md). Callers: orchestration, status-check
and resume. Apply [routing.md](routing.md) after classifying the observations.

| Observation | Next action / owner |
| --- | --- |
| Assigned ticket but worker idle/missing | Orphan diagnostic, not a free ticket. Controller reconciles scheduling; select it only after a fresh prepared eligible entry appears. Nexus retains the exception until acknowledged. |
| Worker bound to missing or terminal ticket | Treat as stale until controller confirms release. Do not recycle/edit it yourself or treat it as idle. Preserve legitimate Lore bindings to merged documentation work. |
| Stored chat/workspace binding but failed liveness read | A failed lookup is not proof of deletion. Controller/operator checks liveness; avoid a duplicate chat/assignment. |
| Prepared rework exists | Reuse the exact prepared ticket/worker/PR route; preserve PR head branch. Missing worker/capacity means pause, not a merge retry or a new ticket. |
| `awaiting_human`, exhausted, or failed attempts at limit | Remains owned by human/controller recovery. Record reason, attempts and answerable question; no automatic requeue, role/capacity change or reassignment. |
| Project toolchain/setup failure | Forge repairs in its permitted building/rework workflow; Sentinel re-verifies. Nexus routes diagnostics, not a fabricated test pass or direct harness transition. |
| External access, unavailable service or unresolved requirement | Preserve exact sanitized prerequisite and one owner/question. Stop unchanged retries; resume from fresh state after the prerequisite is supplied. |
| `completed` with outcome `pr_opened` or completed-without-PR diagnostic | Implementation report is not merge evidence. Ask for the recorded PR/current head through the authorized controller/GitHub source; do not invent a PR, close the ticket or reassign blindly. |
| Raw pending/unmerged PR but prepared `open_prs` empty | Review/gate/rework may still be pending. Retain the PR exception and request missing state; a recovery boolean cannot waive readiness. |

## Progress and timing

Report counts separately for ticket states, slot states, prepared rework, review
delivery, ready PRs and gates. Never add those categories into a single "done"
count. Report the exact observation/evidence and next owner for each stall.

Use only supplied start/heartbeat times and configured thresholds. Missing timing
data prevents a duration or watchdog claim; do not invent universal 75%/110%
limits. A slow operation is not a crash without liveness evidence. Request a
controller refresh or precise operator diagnostic, not a polling loop in chat.

## Recovery handoff and rerun

Use [reporting.md](reporting.md) to preserve ticket/PR/branch identity, observed
state, attempts, diagnostic, last confirmed action and the exact next owner.
A chat summary is a draft if no delivery interface/acknowledgement is available.
Never write Forge's ticket handoff record to stand in for Nexus controller state.

On notification/the next controller pass, reread current context and outcome.
An old gate, approval or summary cannot override newer human ownership, head or
phase. Retry only a fresh eligible operation after a transient failure and outcome
check. If the same configuration/policy/access error persists, name its owner and
pause; do not spend another worker or retry budget to hide the exception.

Example: a ticket reports "PR opened", the PR number is missing, and its former
slot appears idle. Preserve the completion/PR ambiguity and ask the controller
for the actual PR record. Do not use the idle slot to implement that ticket again.
Once the controller supplies prepared rework or merge follow-up, use that route.
