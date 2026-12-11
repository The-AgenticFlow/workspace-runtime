---
name: nexus-triage
description: Assess incoming or ambiguous OpenFlows work, dependencies, acceptance criteria and decomposition before proposing a Nexus assignment.
---

# Ticket intake and decomposition

Use before routing a new/ambiguous ticket or proposing a breakdown. Read and apply
[intake.md](references/intake.md) for the intake record, dependency and priority
rules, examples and failure handling. It distinguishes a decomposition proposal
from registered child tickets and implementation phases.

Read the actual issue/dispatch and relevant source/CI context through available
authorized reads. Record observed requirements, acceptance checks, affected files,
dependencies, existing PRs, missing inputs and an accountable next owner. Do not
infer acceptance or priority from an issue number or label alone.

Then apply `nexus-orchestration`'s routing procedure against the current prepared
context. Triage does not add a ticket to `assignable_tickets`, release a worker,
increase registry capacity or authorize creation of external issues. Preserve a
proposal or one precise question when required information is absent.

Owner: OpenFlows maintainers (Nexus/runtime). Recheck intake references when
ticket schema, controller filtering or source/permission boundaries change.
