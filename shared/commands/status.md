---
name: status
description: Report current ticket state and evidence; advance state only for an explicit request allowed by the active role workflow
---

# /status

Load `workspace/shared-harness-protocol` with `read_skill`, or read
`.agents/skills/shared-harness-protocol/SKILL.md` if that tool is unavailable.
Before reporting, read and apply the Status section in
`.agents/skills/shared-harness-protocol/references/coordination.md`.

Inputs: the active assignment or controller ticket/PR context, requested report
scope, and an explicit target phase only if the caller asks for a transition.
If the ticket/context is absent, report what is missing; do not invent identifiers.

1. Identify the current role, ticket and authoritative source. For a configured
   worker, read `openflows-harness status get` and `dispatch read`; read the plan
   or PR record only when needed for the requested report. For a controller,
   use its supplied context and available authorized refresh operation.
2. Report observed phase/version, revision/round/head, evidence, unresolved work,
   freshness and one next action/owner using the shared status template. Say
   explicitly when a field is unavailable or a snapshot cannot be refreshed.
3. Default to reporting without writes. For an explicit transition request,
   first read the Lifecycle reference and the active role's procedure; verify
   current preconditions and permissions. A status command cannot replace a
   review, approval, merge or documentation gate. Use only the permitted interface.
4. After an attempted transition, reread authoritative state and report the
   actual outcome. On conflict/denial, retain the error and refreshed state;
   reassess rather than replaying the old action. Do not set a phase just to make
   the report appear complete.

Before running or diagnosing a harness command, apply
`.agents/skills/shared-harness-protocol/references/harness-cli.md`.
Read `.agents/skills/shared-harness-protocol/references/lifecycle.md` only when
this task involves a lifecycle decision. Repeated report-only invocations reread
state and have no lifecycle side effect. Never report a stale snapshot as live.
