# Controller decision contract

Owner: OpenFlows maintainers (Nexus/runtime). Reviewed 2026-12-10.
Source: OpenFlows `90e601f53e24678a681c5994aa14dba1117c1ae2`:
[Nexus prep/exec/post and AgentDecision](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-nexus/src/lib.rs),
[ticket/slot types](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/state.rs),
[registry](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/registry.rs),
and [pause signal](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/pocketflow-core/src/node.rs).
Callers: Nexus orchestration, triage and commands. Revalidate on changes to those
interfaces, deployment context, registry or authorization; do not infer a newer
consumer contract from runtime asset version alone.

## Context to read

| Field | Meaning and checks |
| --- | --- |
| `owner`, `repo_name` | Supplied repository identity. Use the actual exposed scoped read operation if present; do not require a guessed tool name. |
| `tickets`, `assignable_tickets` | Full scheduling projection versus the prepared eligible subset. New assignment must select the same existing ticket ID from the latter and confirm its status. |
| `worker_slots` | Map from slot ID to `{id, status, workspace_id}`. `status.type` is `idle`, `assigned`, `working`, `suspended` or `done`; only `idle` is free for new assignment. Slot map key and `id` must agree. |
| `ci_readiness`, `ci_must_go_first` | `ready`, `missing`, or `setup_in_progress` plus the controller's current CI-first filter. Do not defeat that filter by selecting from all tickets. |
| `rework_provision` | Prepared entries `{ticket_id, worker_id, pr_number}` after controller liveness checks. Rework can reuse that ticket's bound Forge even if not idle. Never reconstruct an entry from a stale chat binding. |
| `review_delivery_pending` | Prepared indication that a review needs controller delivery before merge routing. Not an approval. |
| `open_prs` | Prepared PRs eligible for Vessel evaluation, derived from merge-ready filtering. It is not every unmerged PR. A raw `pending_prs`/recovery list is not interchangeable. |
| `flow_recovery` | Diagnostics: orphaned tickets, stale workers, unmerged PRs, completed-without-PR and crash information. These are observations, not permission to reset/reassign a ticket. |
| `command_gate` | Map of pending worker gate requests. Its values are not a schema-checked chat API; require exact command, worker, purpose and supplied scope evidence before deciding. See the command-gate reference. |

Ticket states include `open`, `assigned`, `in_progress`, `completed`, `merged`,
`failed`, `exhausted` and `awaiting_human`. A new assignment is allowed only for
`open` or `failed` with `status.attempts < 3`, still present in the prepared subset.
Do not use the separate top-level attempts counter to override that guard.
`awaiting_human` remains human-owned even if an old rework directive exists.

The registry describes enabled roles, `max_instances` and available skill names.
Use the effective controller registry if supplied; otherwise the packaged registry
is a default reference, not proof of a live slot. This repository defaults to two
Forge instances and disables Lore. Never synthesize a third worker, enable Lore
or edit registry capacity. Existing controller slots and actual registry settings
must both permit a selection; inconsistent data requires refresh/operator input.

## Output

`AgentDecision` has `action` and `notes` strings, plus optional `assign_to`,
`ticket_id`, `issue_url`. End the requested decision with one JSON object using
those fields. Do not add an array, made-up action, JSON comments, arbitrary phase
field, store key or secret. Reports and decomposition artifacts are separate.

| Action | Preconditions and result boundary |
| --- | --- |
| `work_assigned` | Current eligible ticket and an enabled idle Forge slot. Supply actual `assign_to`, `ticket_id`, and source `issue_url` or null for a synthetic controller ticket. Controller post applies scheduling/provisioning. |
| `rework_assigned` | Exact current prepared rework entry, not human-owned; worker is idle or bound to this same ticket. Preserve recorded PR/branch; controller delivers the stored directive. |
| `sentinel_spawned` | `review_delivery_pending` is true; routes review delivery, not a new approval or fabricated review. |
| `merge_prs` | Current nonempty prepared `open_prs`, after rework and review-delivery handling. Routes Vessel evaluation, not permission to claim a merge. |
| `approve_command`, `reject_command` | Only a single unambiguous pending gate and matching suspended worker, with the command-gate checks satisfied. Controller owns any slot update. |
| `__pause__` | Waiting capacity, required refresh/input, ambiguous gate targeting, busy work or deferred recovery. End this pass with reason and next owner; it does not terminate the project. |
| `no_work` | No assignable work, active work, pending gate/recovery/review or PR follow-up remains in a complete current context. Controller maps this to a pause; it is not proof of completion/merge. |

Example of unavailable capacity, not a project-complete claim:

```json
{"action":"__pause__","notes":"T-410 remains eligible; both Forge slots are working. Nexus will reassess on the next controller snapshot; no assignment applied."}
```

## Known consumer limits

The inspected automatic `exec` is rule-based; asset edits do not replace its
selection algorithm. It handles prepared rework, review delivery, ready PRs and
assignment, while `post` also recognizes command-gate decisions. Agent scenario
evaluation proves use of these instructions, not that production invokes them.

The command-gate `post` selects the first map entry rather than binding to
`assign_to`. Multiple entries therefore cannot be safely targeted by a chat
decision. Pause and ask the operator to serialize/repair targeting; never claim
that a selected request was approved or rejected. The separate worker-side
CommandGate storage helpers are not interchangeable with this controller map.

No direct store writes, automatic gate delivery, universal role isolation or
live tool availability is established by these source types. Inspect the actual
consumer before using a mutation; preserve uncertainty on missing acknowledgement.
