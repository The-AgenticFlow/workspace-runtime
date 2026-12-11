---
name: nexus-internal-comms
description: Prepare source-backed Nexus status, escalation and handoff reports without assuming an external messaging channel.
---

# Nexus communication

Use for an operational update, blocker question or context handoff. Read and apply
[reporting.md](../nexus-orchestration/references/reporting.md) before composing.
Retain snapshot identity/freshness, actual progress, deferred exceptions, last
confirmed acknowledgement and one next owner/action. Distinguish proposed,
applied and delivered outcomes; do not compress them into a generic done state.

For stakeholder updates, organize progress, next plan and unresolved problems
around observed evidence. Ask the smallest answerable unblock question. Omit
secrets and avoid dumping raw logs. Use only a supplied authorized recipient and
actually exposed transport; otherwise preserve the message as a chat/local draft.
On rerun, refresh the same task update rather than sending duplicate notifications.
