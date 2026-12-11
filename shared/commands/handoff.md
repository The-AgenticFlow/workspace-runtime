---
name: handoff
description: Preserve evidence, remaining work and a named next owner for a context reset or authorized role handoff
---

# /handoff

Load `workspace/shared-harness-protocol` with `read_skill`, or read
`.agents/skills/shared-harness-protocol/SKILL.md` if that tool is unavailable.
Read and apply the Handoff section in
`.agents/skills/shared-harness-protocol/references/coordination.md` before writing.

Inputs: current assignment/context, recipient, requested destination if supplied,
current evidence and remaining work. If the recipient/destination is unspecified,
preserve the summary in the current chat and state the intended next owner;
do not claim delivery, open a new session or send an external message.

1. Refresh authoritative state using the shared status procedure. Inspect local
   branch/head and dirty files only when this role has the relevant checkout;
   otherwise identify the supplied controller/source snapshot.
2. Fill the shared handoff template with completed work, evidence identities,
   unfinished changes, decisions, failures, one next action and its owner.
   Keep source facts distinct from assumptions and omit secrets/raw environment.
3. Select the transport from the Handoff reference. The harness ticket handoff
   record is for Forge-to-Sentinel coordination; it is not a general all-role
   inbox. Other roles use the explicitly supplied authorized destination or chat.
4. Before a harness write, read and apply
   `.agents/skills/shared-harness-protocol/references/harness-cli.md`.
   Recheck assignment/state and the exact contract file. Preserve the approved
   destination and avoid replacing another role's record.
5. Report whether the summary is a local draft, its write was confirmed, delivery
   is uncertain, or the recipient acknowledged it. On resume, the recipient rereads
   live state before acting; this summary never grants approval or changes phase.

On repeated invocation, refresh the existing summary for the same task/recipient
instead of creating duplicate assignments, PRs or notifications. If delivery fails,
retain a sanitized local summary at a permitted location or in chat and name the
missing transport/access and recovery owner. Do not retry unchanged policy or
configuration errors. Completion means preserved context plus accurate delivery
status, not proof that another agent started work.
