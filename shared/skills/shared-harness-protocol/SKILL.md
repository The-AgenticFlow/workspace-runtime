---
name: shared-harness-protocol
description: Use when OpenFlows roles report ticket state, hand off work, or coordinate plan, verification, PR review and recovery through the supplied harness or controller context.
---

# Shared Harness Protocol

Use this skill for the common evidence and coordination contract. Role skills own
implementation, review verdicts, routing and merge decisions; this skill grants
no additional permissions and does not replace those workflows.

## Select the source and procedure

- **Status or resume:** read [coordination.md, Status](references/coordination.md#status)
  before reporting. Use live ticket state from the configured harness, or the
  supplied controller context for controller-side roles. Label source and freshness.
  Never manufacture a worker ticket/session to make a read succeed.
- **Handoff or context reset:** read
  [coordination.md, Handoff](references/coordination.md#handoff) before composing
  or delivering the summary. Apply its template, recipient and rerun rules.
- **Harness command or diagnostic:** read
  [harness-cli.md](references/harness-cli.md) before executing or retrying one of
  its commands. It distinguishes actual outputs, unavailable tools and failed
  writes from lifecycle or recipient acknowledgement.
- **Plan, gate, transition or blocked recovery:** read
  [lifecycle.md](references/lifecycle.md) and the owning role's workflow before
  acting. Report-only status and handoff requests do not authorize transitions.

Resolve these paths relative to this skill file. Installed references live under
`.agents/skills/shared-harness-protocol/references/`. Read only the sections needed
for the current task and apply them; do not loop between a command and this skill.
A missing reference or tool is a precise capability gap, not permission to guess.

## Evidence invariants

Read current state on assignment, resume and decision notifications. Record the
actual revision, review round and candidate head used for a decision. A later
snapshot cannot make an old test or approval current. Local status, contract and
segment files are supporting artifacts, not authoritative coordination signals.

Distinguish a command that failed to start, a failed test, a timeout, a transport
failure and an external prerequisite. Report the observed result and next owner;
never turn missing evidence into success. Follow the applicable security standard
before sharing logs, writing coordination records or running a gated operation.

Maintainers own the shared procedure and its references. Refresh affected sources
and examples when harness output, transport, permissions or lifecycle contracts
change; record unverified integrations explicitly.
