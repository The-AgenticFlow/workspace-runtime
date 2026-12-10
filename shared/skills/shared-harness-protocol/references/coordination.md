# Status and handoff contracts

Owner: OpenFlows maintainers, shared runtime assets. Callers: the shared protocol
and `/status` / `/handoff` commands. Applies to all five roles; role-specific
actions remain in their own workflows. CLI sources/version and validation limits
are in [harness-cli.md](harness-cli.md). Reviewed 2026-12-10 for #63.

## Status

### Inputs and freshness

Use the actual assignment and injected identity. A configured worker reads the
harness; a controller-side Nexus or Vessel uses supplied controller context and
its available authorized refresh operation. Lore may have a separate documentation
workflow: report that workflow's state separately from the implementation ticket.
Do not substitute a local file, cached chat summary, or PR description for current
shared state. Do not invent credentials, Redis keys, MCP names or dispatches.

Identify ticket, role, source, observation time and version/head before interpreting
progress. Read the dispatch when available to establish assignment. An empty or
default lifecycle record does not establish that work was assigned. If a source
cannot be refreshed, report "snapshot; current state unverified" with its known
time/version and the missing refresh capability. Do not label retrieval time as
the source's update time.

### Report template

Use the fields needed for the task; mark missing identity/evidence fields as
unavailable rather than inferring them. This is a report convention, not a new
harness JSON schema.

```text
Ticket / role / requested scope:
Observed at / authoritative source / source version or snapshot age:
Assignment / branch (if this role has a checkout):
Phase / plan revision / review round / candidate head:
Completed: outcome and supporting source or result identity
Evidence: command or operation, tested head, exit/result, report or artifact path
Pending or failed: missing checks, stale evidence, dirty files or external input
Next action / owner:
Freshness and limits: live read | supplied snapshot | unavailable
```

For CI, review or artifact claims, retain their own source/head/time; reading a
current status record does not refresh old evidence. A local verification pass is
not an independent review, a recorded PR is not a merge, and a file is not proof
of delivery. Summarize only what the available evidence establishes.

### Report-only versus transition

`/status` is read-only by default. Only an explicit transition request plus the
active role's permission/preconditions allows a write. Before that write, load
[lifecycle.md](lifecycle.md) and the role workflow, refresh state and validate the
requested action. Gates and merge decisions remain role-owned; a generic status
change is not a replacement. Do not select a new phase from a missing-tool error.

After a permitted write, reread state. Report a rejected/conflicting action as
such, then reassess from the new state. If a timeout leaves the outcome uncertain,
inspect state before deciding whether retrying is safe. This is not a polling loop
while awaiting review; resume on the workflow's notification or explicit request.

## Handoff

### Common payload

A handoff preserves the next decision, not a transcript. Use absolute paths when
the consumer requires them, and identify which workspace contains each artifact.
If there is no checkout, say so rather than running Git in an unrelated repository.

```text
Ticket / sender role / intended recipient:
Purpose and requested destination:
Observed state: source, time, version, phase, revision, round, candidate head
Assignment / workspace / actual branch / local head (or no checkout):
Completed work and decisions, each with its supporting evidence:
Checks: exact operation or argv, tested head, result, sanitized evidence location
In progress: changed or untracked files, pending work, unverified assumptions
Failure or blocker: observed error, classification, attempted recovery, missing input
Next action / one owner / prerequisite to act:
Delivery: draft | write confirmed | uncertain | recipient acknowledged
Supersedes: prior summary identity or none
```

Use a stable task/recipient destination already provided by the workflow. On rerun,
refresh that summary and identify what it supersedes; do not create a new ticket,
review round, PR or external notification just to preserve context. Recheck live
state before writing. If revision/round/head changed, refresh the payload and mark
old evidence stale instead of relabeling it with the new identity.

### Transport and acknowledgement

| Situation | Permitted destination and success claim |
| --- | --- |
| Context reset with no destination supplied | Current chat summary; delivery is `draft` until an actual recipient/transport acknowledges it. No automatic session start. |
| Forge preparing its ticket contract for Sentinel, with the workflow requesting a harness handoff | Existing ticket handoff record via the documented CLI. A successful write confirms storage only, not lifecycle change or recipient receipt. |
| Nexus, Sentinel, Vessel or Lore passing progress, review, merge or documentation context | Explicit authorized workflow destination or current chat. Do not overwrite Forge's ticket handoff record merely because the CLI accepts a role string. Review/merge/docs decisions use their own role commands. |
| Missing/denied transport or write timeout | Keep a sanitized local draft in a permitted location or chat. Record failure/uncertainty and recovery owner. Do not claim delivery or fall back to direct store writes. |

The handoff CLI uses one replaceable record per ticket, not a queued message per
recipient. There is no documented `handoff read` subcommand in the inspected
version. Therefore do not promise a CLI receipt check or exactly-once delivery.
After an ambiguous write, preserve the exact file/notes and investigate through
the authorized workflow; do not blindly overwrite possible newer content. Retry
only a genuinely transient failure, after checking that no newer handoff/state
supersedes it. Stop after one reassessed retry and escalate if uncertainty remains.

On resume the recipient reads current status/assignment and the relevant plan or
PR source. If the handoff is stale or contradicts live state, retain it as history
and ask the owner for missing context. A summary never permits bypassing a gate.

## Failure classification and next owner

| Observation | Common response | Owner for the next action |
| --- | --- | --- |
| CLI unavailable or injected identity/dispatch absent | Preserve a snapshot report; name the missing command/context. Never fabricate a worker identity or claim live state. | Nexus/operator for provisioning or dispatch; role owner for permitted local setup. |
| Executor cannot start a project check because a declared tool/dependency is absent | Record setup failure separately from test failure. Follow the role rework workflow, with no automatic phase change from this report. | Forge repairs setup; Sentinel verifies again. |
| Check actually runs and fails | Record argv, head and observed failure; do not report acceptance success. | Forge fixes; Sentinel owns independent verdict. |
| Snapshot/head changed, transition conflicts, or prior report is stale | Reread state and re-evaluate; never copy a newer head onto old evidence. | Active workflow owner; reviewer reruns/reassesses evidence when required. |
| Authentication, unavailable external service or denied policy | Retain sanitized error; no unchanged retries or alternative-tool bypass. Ask for the specific access/input needed. | Nexus/operator or explicitly authorized human. |

## Representative all-role scenario

Illustrative task: T-example has candidate head `H1` under review. A project check
could not start because its declared dependency is missing; an earlier green run
is for `H0`. Use actual identities/results when executing this scenario.

| Role | Status and handoff decision | Evidence needed before the next action |
| --- | --- | --- |
| Nexus | Report the supplied controller snapshot with its age, preserve the blocked verification context, and route setup repair to Forge. No direct worker-store edit. | Current controller assignment/capacity and the diagnostic; refreshed context if snapshot is stale. |
| Forge | Report the setup failure and dirty setup changes at the actual local head. Preserve a resume summary; use the ticket handoff record only when the workflow requests a Forge-to-Sentinel contract. | Actual project setup/check results at H1; clean candidate and subsequent role review prerequisites. |
| Sentinel | Report verification as incomplete, retain H0 success as stale evidence, and hand Forge actionable setup diagnostics through the review workflow. | Fresh A2A evidence for H1; independent verdict remains Sentinel-owned. |
| Vessel | Report the PR as pending with incomplete current-head evidence. Preserve merge context for the controller; do not merge from H0 success. | Required checks/reviews for H1 and current GitHub mergeability through its role workflow. |
| Lore | Preserve verified implementation facts and draft documentation questions; label unverified behavior and source revision. Do not treat an unmerged PR or missing check as a successful release. | Confirmed source/merge identity and documentation workflow requirements before publishing claims. |

Adverse continuation: before resume, head becomes `H2` and transport is unavailable.
Every role keeps its old summary as history, reports delivery/current state as
unverified where it cannot refresh, and names the missing access plus next owner.
None changes `H1` evidence to `H2`, advances phase, merges, or claims delivery.
