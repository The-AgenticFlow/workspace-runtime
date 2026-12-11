---
name: gate-approve
description: Evaluate one unambiguously bound worker command request without changing lifecycle or bypassing authorization.
---

# /gate-approve

Load `workspace/nexus-orchestration`, or read
`.agents/skills/nexus-orchestration/SKILL.md` if skill loading is unavailable.
Read and apply its decision contract and command-gates reference before deciding.

Inputs: current command-gate context, matching suspended worker/ticket, exact
command, target/cwd, task need and authorization evidence. With multiple entries,
stale/missing binding or unknown targetability, pause and request controller/operator
reconciliation; the inspected handler cannot safely select an arbitrary entry.

For a sole correctly bound request, approve only verified necessary permitted
scope. Reject unsafe scope or missing required authorization/target information
with a specific correction/question. Do not execute the proposed command, write
gate/store state or treat this as Sentinel plan/testing approval.

Output: evidence and reason, then one `approve_command`, `reject_command` or
`__pause__` decision using the documented fields. Controller state update, worker
receipt and execution require separate confirmation. After timeout/notification,
refresh the exact request before any retry; changed scope requires a new decision.
