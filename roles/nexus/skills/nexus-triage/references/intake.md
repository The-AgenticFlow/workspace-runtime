# Intake, dependencies and decomposition

Owner: OpenFlows maintainers (Nexus/runtime). Callers: triage and Nexus planning.
Controller field/version source:
[decision-contract.md](../../nexus-orchestration/references/decision-contract.md).
Recheck when ticket schemas, CI filtering or registry roles change.

## Build an intake record

Read the actual ticket/source supplied by the workflow. Record outcome, observed
problem, affected components/files, source revision, acceptance criteria and
meaningful checks, dependencies, existing PR/branch, priority from context, missing
inputs and next owner. Keep observed facts, assumptions and proposed work distinct.

A clear implementation ticket needs a testable outcome and bounded scope, not a
guess at its number of files. A deployment needs an actual target and permission;
an external dependency needs evidence of required access/service availability.
An unclear essential requirement yields one specific question; independent work
may continue only on already eligible unrelated tickets with safe ownership.

## Decompose only when the outcome needs it

Identify separable deliverables with acceptance checks and an explicit dependency
order. For each proposed segment/child: scope/files, owner role, input dependency,
output artifact and verification. Keep one end-to-end outcome traceable. Group
cohesive changes rather than imposing arbitrary segment counts by file count.

This is a proposal. Creating GitHub issues, IDs, registry entries or dispatches
requires the actual authorized controller workflow; do not invent `T-` children
and place them into the prepared assignable list. Forge owns implementation-plan
segments and Sentinel reviews that exact stored plan; Nexus does not approve it.

## Eligibility, priority and ownership

- Use the current `assignable_tickets` subset, including CI-first restrictions;
  intake cannot make a blocked/assigned/exhausted/human-owned ticket eligible.
- Record dependencies as satisfied only with source evidence (for example confirmed
  merge identity), not an open PR or a summary saying "done". Missing authoritative
  evidence is unresolved and excluded from new assignment until clarified.
- Prefer controller-prepared order. Lower numeric priority is higher in the
  inspected controller; keep supplied order for ties. Do not manufacture priority
  from labels, issue age or hypothetical worker experience.
- Check overlap with active work. If an active owner is changing the same files
  or contract, defer the conflicting candidate or request an agreed boundary.
  Do not silently claim locks or impose new ownership in the store.
- Select only enabled Forge implementation capacity from actual idle slots;
  role registration describes limits/capabilities, not live worker availability.
  Lore being disabled does not authorize Nexus to enable or substitute that role.

Example: T-410 fixes authentication, while T-411 depends on its schema and both
touch the same handler. Propose T-410 first with its acceptance checks; record
T-411's dependency and defer it until the source confirms the prerequisite.
If T-410 has a PR but no merge evidence, do not treat T-411 as unblocked.

Adverse example: T-412 requests deployment but provides no target or credentials.
Preserve the intake findings and ask for the exact target/authorized access owner.
Do not provision infrastructure to discover what the requester may have intended.
Other safe, controller-eligible work can still be considered through routing.
