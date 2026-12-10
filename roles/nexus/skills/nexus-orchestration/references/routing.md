# Choose the next routing action

Owner: OpenFlows maintainers (Nexus/runtime). Controller context and action fields:
[decision-contract.md](decision-contract.md). Callers: orchestration and `/assign`.

## Preconditions

Read the current complete controller snapshot and registry scope. Record its
provided identity/time; if no source timestamp exists, say "time unavailable"
rather than treating local retrieval time as source freshness. If the snapshot is
marked stale, or conflicting/missing inputs affect the selected route's eligibility,
binding or authority, request a refresh through an available authorized operation.
If refresh is unavailable, pause with the exact gap and next owner. A specifically
identified stale slot does not invalidate independent eligible work on another
confirmed idle slot: exclude the stale binding, preserve its recovery owner and
verify the selected task has no dependency/file conflict with it before continuing.
Never construct a live timestamp, request ID, issue, workspace or idle slot.

Before assignment, apply triage to unresolved requirements, dependencies and
overlapping files. Respect existing controller ordering. If comparing otherwise
eligible tickets, lower numeric priority sorts first; retain supplied order for
ties. Do not invent worker specializations, performance history or priority values.

## Decision procedure

1. **Prepared rework:** use the first valid `rework_provision` entry before routing
   that PR back to Vessel. Confirm the ticket is not `awaiting_human`/exhausted,
   and the supplied Forge passes the
   [registry, capacity and slot-identity checks](decision-contract.md#context-to-read)
   for this ticket. A prepared entry cannot override a disabled role or inconsistent
   slot ID. If the entry conflicts with
   current bindings, pause for controller reconciliation. Do not provision a new
   chat from an unverified liveness failure.
2. **Review delivery:** if `review_delivery_pending`, return `sentinel_spawned`.
   Keep other pending exceptions in the report; this action delivers a review,
   not an approval or merge.
3. **Prepared merge follow-up:** if `open_prs` is nonempty, return `merge_prs`.
   Raw unmerged PRs or a recovery boolean alone cannot establish this route.
4. **Pending command gate:** read [command-gates.md](command-gates.md). Resolve
   only an unambiguous request through that procedure. Do not silently omit a gate
   deferred by a higher route; record its worker and next owner Nexus.
5. **New work:** choose one verified eligible ticket from `assignable_tickets`
   and one confirmed idle Forge slot within enabled registry capacity. Exclude
   stale/inconsistent slots and unresolved dependency/file-ownership conflicts.
   Do not reuse a `done`, suspended or busy slot because it may later be recycled.
6. **No dispatch now:** if inputs or capacity are missing, work is active, or
   recovery needs owner action, use `__pause__` and preserve the exception/owner.
   Use `no_work` only for the complete, truly empty case in the decision contract.

When `ci_must_go_first` is true or CI readiness is `missing`, new assignments
must be controller-eligible CI setup work. The inspected classifier recognizes
`T-CI-` IDs or titles containing CI and setup/pipeline/workflow. If that work is
absent, already in progress or has no capacity, pause and report why. Never create
a synthetic ID or assign feature work merely because the CI ticket is unavailable.
If the CI flags and prepared list contradict one another, request refresh.

## Assignment artifact and verification

Before emitting `work_assigned`, retain in the concise report: source snapshot,
ticket/acceptance summary, dependency and file-ownership checks, why earlier tickets
were deferred, chosen slot/status, and expected next controller acknowledgement.

```json
{"action":"work_assigned","notes":"T-410 is first eligible after dependency and CI checks; forge-1 is confirmed idle. Controller to apply assignment; Forge owns implementation.","assign_to":"forge-1","ticket_id":"T-410","issue_url":"https://github.com/example/project/issues/410"}
```

This is an illustrative fixture, not an assignment to that repository. For a real
decision, copy identifiers/URL from the actual source. Do not create new issue IDs
from decomposition notes or transform a synthetic CI ticket into a GitHub issue.

On next pass/acknowledgement, confirm the same ticket-worker binding and relevant
chat/dispatch state through the controller. If it already matches, report existing
assignment; do not resend it. If provisioning failed, report actual attempts/error
and use only a fresh prepared retry. A timeout without outcome proof is uncertain,
not a successful assignment or permission to consume another slot.
