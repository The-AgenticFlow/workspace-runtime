# Exact-target review operations

Read the actual injected assignment and mounted interface. A role label, default
planning record, old notification or local file is not proof of an active review.
Use actual subcommand help when needed; never invent credential/tenant identity.

```sh
openflows-harness status get
openflows-harness dispatch read
openflows-harness plan read
```

Bind ticket, phase, version, revision, review_round, candidate head, recorded PR,
verified_head and verification_task when present. Read the stored plan rather than
assuming a file called PLAN.md or CONTRACT.md is authoritative. For testing/PR,
confirm the source/diff actually inspected matches the candidate. Source stays
read-only; only permitted review artifacts such as review.md, final-review.md or
*-eval.md may be written. Use a supplied review destination and absolute path.

## Phase-owned decisions

In the examples, `revision`, `round`, `head` and `report_file` are captured values
for the artifact actually reviewed, not placeholders to guess. `verdict` is
`approve` or `reject`. Complete the relevant procedure/report first:

```sh
openflows-harness gate decide --phase plan_ready --revision "$revision" --round "$round" --verdict "$verdict" --report "$report_file"
openflows-harness gate decide --phase testing --revision "$revision" --round "$round" --head "$head" --verdict "$verdict" --report "$report_file"
openflows-harness review submit --revision "$revision" --round "$round" --head "$head" --verdict "$verdict" --report "$report_file"
```

Use only the command for the current review phase. Plan approval atomically enters
building; plan rejection enters plan_rejected. Testing approval requires successful
A2A evidence for the current head and enters submit; testing/PR rejection returns
Forge to building. Submit approval requires a recorded lifecycle PR; `review submit`
optionally accepts `--pr` only for that actual recorded number. Read current status
again after PR recording because the round can change.

Sentinel never sets submit/building/blocked, creates PRs or records a merge. A2A
success and a stored review are not human approval or merge confirmation. Human
testing approval is not currently implemented; do not fabricate it. Human PR
approval and current-head CI remain merge prerequisites.

The shared instruction to run verification refers to Forge's existing
template-managed executor; Sentinel does not start `verify serve`. Repeated review
gates mean renewed Sentinel testing followed by required PR review/approvals, not
an extra human-testing record. Review the new head after rework.

## Recheck and uncertain outcomes

Immediately before recording a decision, compare current phase, revision, round,
head and PR with the report target. A changed version alone calls for inspecting
what changed; never overwrite captured values merely to make a stale verdict pass.
If identity changed, stop submission, mark the report superseded and reassess the
new artifact/evidence. Do not record a stale-head rejection against a new head.

If the harness rejects the target or the write times out, reread status/decision
and available delivery state. Confirm whether the exact verdict is recorded before
a retry. Do not replay an approval into a newer round or write Redis/local state
as a fallback. A transport gap needs its diagnostic and owner, not fabricated
receipt. Correct source/setup/executor failures use testing/PR rejection to building;
external prerequisites need an answerable question for Nexus/operator.
