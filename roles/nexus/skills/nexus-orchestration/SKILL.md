---
name: nexus-orchestration
description: Route and track OpenFlows tickets, prepared rework, reviews, merge handoffs and command gates using current controller context.
---

# Nexus orchestration

Before selecting tools, load `workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md` if skill loading is unavailable.
Apply its Nexus reference and qualification procedure for the actual consumer;
these examples do not install an interface or authorize direct store writes.

Use for the next controller decision, worker monitoring or recovery. Intake and
decomposition belong to `nexus-triage`; this skill does not implement changes,
grant a review verdict or perform a merge.

Before the first decision or when the controller version changes, read
[decision-contract.md](references/decision-contract.md). It defines actual context,
output fields, action names, registry scope and known controller limitations.

Load only the procedure needed for this request:

- Assignment/routing: [routing.md](references/routing.md), after intake when needed.
- Stalled work, stale bindings, blockers, missing PRs or resume:
  [recovery.md](references/recovery.md) before selecting recovery or new work.
- Command approval/rejection: [command-gates.md](references/command-gates.md)
  before deciding; this is not Sentinel's lifecycle review gate.
- Status, handoff, metrics, specialist dispatch or capability proposals:
  [reporting.md](references/reporting.md).

Resolve relative links from this skill. Installed references are under
`.agents/skills/nexus-orchestration/references/`. A command loading this skill must
apply the relevant procedure, not loop back into its calling command.

Record the source snapshot, eligibility/priority rationale, deferred exceptions,
proposed action and next owner. Return one supported decision when requested;
confirm its application on refreshed controller context before retrying. If an
essential input, tool or acknowledgement is missing, preserve the diagnostic and
precise owner/question. Do not create state, infer success or write the store.

Owner: OpenFlows maintainers (Nexus/runtime). Operational interfaces are defined in the
decision contract; refresh them when the controller, registry, permissions or
harness lifecycle changes. File installation alone is not task evidence.
