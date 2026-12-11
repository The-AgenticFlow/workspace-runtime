---
name: sentinel-criteria
description: Judge review findings, coverage and evidence sufficiency against the assigned acceptance criteria, project contracts and meaningful risk.
---

# Criteria and verdicts

Use the actual dispatch requirements and approved stored plan. Existing project
contracts and written standards apply when present; do not require invented files,
frameworks, linters or arbitrary segment sizes. Apply the report/severity procedure
in [findings.md](../sentinel-review/references/findings.md).

Evaluate correctness and scope, meaningful checks of changed behavior and likely
regressions, applicable project standards, and consequential security/reliability
risks. For each applicable criterion record satisfied, failed or unverified with
its source and exact-target evidence; explain a not-applicable entry.

Coverage is about behavior and risk, not changed-file/function counts. A prose or
mechanical change can be established by appropriate inspection/link/build checks.
A bug fix should have a useful reproduction or regression where practical. Tests
that mock away the defect, assert implementation wording or merely import modules
do not establish the requested behavior. Missing required evidence prevents
approval even when no code defect is yet proved.

Block on an evidenced consequential defect, unmet requirement or unresolved
required verification gap. Label preference/refactoring suggestions advisory unless
a concrete contract or consequence makes them necessary. Do not count warnings or
aggregate minor preferences into a blocker without that basis. No finding alone
is required for a valid approval: approve when the applicable criteria are met.

Use the phase-owned verdict command from `sentinel-review`; the labels in the
human report do not substitute for recording `approve` or `reject` in the harness.
