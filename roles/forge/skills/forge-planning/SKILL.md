---
name: forge-planning
description: Investigate an assigned repository and prepare or revise a source-grounded Forge plan before independent approval.
---

# Grounded implementation planning

Before planning, read and apply
[repository-plan.md](references/repository-plan.md). It provides investigation,
decomposition, acceptance mapping, missing-input recovery and worked examples.
For a deployment target, also read the conditional
[deployment procedure](../forge-coding/references/deployment.md) before proposing
operations. Do not provision resources during planning.

Read the actual harness status/dispatch/stored plan and confirm the assigned
checkout/branch. Inspect relevant implementation, tests, project setup, standards
and CI read-only before choosing changes or test commands. Do not substitute
generic exploration promises for findings.

Write the plan at the exact supplied current-chat path, then use the
[delivery contract](../forge-coding/references/delivery-contract.md) for upload,
review and resume. State unresolved prerequisites and one precise owner/question;
do not invent requirements, credentials, infrastructure or source evidence.

Owner: OpenFlows maintainers (Forge/runtime). Installed references resolve from
this skill under `.agents/skills/forge-planning/references/`. Do not loop back to
the calling command; apply the procedure and preserve actual outputs.
