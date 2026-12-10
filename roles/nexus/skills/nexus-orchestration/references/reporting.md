# Nexus reports, handoff and specialist outputs

Owner: OpenFlows maintainers (Nexus/runtime). Callers: orchestration, status-check,
internal-comms and specialist Nexus skills. Controller context and action contract:
[decision-contract.md](decision-contract.md). Refresh on context, registry, tool or
delivery changes. This reference gives a common evidence format, not a tool API.

## Status and handoff artifact

```text
Repository / supplied snapshot identity and source time (or unavailable):
Observed ticket counts by state / slot counts by state:
Prepared rework / pending review delivery / ready PRs / command gates:
Chosen route and evidence: ticket, worker, PR/head/branch when supplied
Deferred exceptions: observation, diagnostic, current owner, precise next action
Last proposed action / last confirmed acknowledgement (or unknown):
Next owner / prerequisite / answerable unblock question:
Delivery: current chat draft | operation attempted | acknowledged by named source
```

Retain each evidence item's own revision/head/time. Do not refresh an old test by
copying the current head into it. Do not infer "all done" from busy workers or
an implementation-complete report. Confirm remote merge through the actual role
workflow before reporting ticket completion. Source snapshot count is not proof
that repository discovery is complete or that no further issues exist.

For an external notification, use only the actually exposed authorized channel,
intended recipient and scoped task content. If it is unavailable, keep the exact
unblock question and destination in chat; never claim Slack delivery. On rerun,
update the same task/owner summary with fresh facts; do not duplicate an assignment,
PR, issue, notification or workspace to demonstrate progress.

## Specialist selection

| Task | Procedure and acceptance evidence |
| --- | --- |
| Collaborative project plan | Use `nexus-doc-coauthoring` and the intake reference to distinguish sourced requirements from questions. Produce a scoped proposal with dependencies/acceptance checks and named owner; it does not register child tickets. |
| Metrics/workbook | Use `nexus-xlsx`; require source rows, date range, units, formulas/denominators and tool capability. Mark absent data unavailable. Check totals/formulas against sources and inspect the artifact; do not infer velocity or budget from anecdotes. |
| Status visual/GIF | Use `nexus-slack-gif-creator` only when useful/requested. Source the depicted state, confirm generation/preview tools and destination constraints, inspect the animation. Generation does not grant messaging access. A text report is a fallback only when it satisfies the request. |
| Capability/skill proposal | Use `nexus-skill-creator`. Record a repeated task failure with source evidence, intended trigger/boundary, owner, minimal proposed asset and normal/adverse acceptance cases. Reuse an existing capability where possible; registration or file presence is not demonstrated task success. |

If a specialized tool/library/renderer or authoritative source is absent, preserve
the useful draft and exact missing operation/source, identify who can supply it,
and keep verification/delivery incomplete. Do not install a guessed integration,
invent numbers or require generic artifacts unrelated to the ticket.
