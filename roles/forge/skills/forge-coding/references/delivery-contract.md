# Forge state, verification and PR delivery

Use the actual supplied role, branch, lifecycle state and mounted program interface.
This reference contains the operational rules for planning, implementation, CI
rework and PR delivery. Confirm available CLI help when operations differ; do not
infer compatibility from the runtime asset version alone. The common
`shared-harness-protocol` remains the shared gate source; this reference binds
Forge's operations without defining another lifecycle.

For this Forge workflow, the shared instruction to run verification means keep
the existing template-managed executor healthy, not start another instance on
every testing transition. The repeated testing/PR review gates mean Sentinel's
testing verdict followed by the PR approvals required for merge; they do not add
a currently unimplemented human-testing approval. Apply the explicit role steps
below when interpreting those abbreviated shared phrases.

## Read identity before mutation

Use the actual injected ticket/tenant/role and supplied checkout, branch and plan
path. Confirm `command -v openflows-harness` and actual subcommand help when needed;
the binary is mounted externally, not supplied by this runtime image. A missing
CLI/context needs precise setup/access diagnosis, never fabricated identity or
direct Redis edits. Do not dump credential files or environment values.

```sh
openflows-harness status get
openflows-harness dispatch read
openflows-harness plan read
git branch --show-current
git status --short
```

Read the plan only when one is relevant/present. Empty/default state or absent
dispatch does not establish an assignment. Use actual fields returned by the
selected release: phase/version, revision/review_round, candidate head, decisions,
verification task and recorded PR. Preserve their identities in evidence.

## Planning and build readiness

`plan_file` below denotes the exact absolute current-chat path supplied by Coder
or its startup hook, normally under the runtime user's `.coder/plans`. Do not
invent it or use legacy root aliases. Only after source-grounded planning:

```sh
openflows-harness plan write --file "$plan_file" &&
  openflows-harness status set plan_ready
```

Only signal readiness after the intended plan write succeeds. If the file cannot
be read or the write fails, stop the sequence and repair the original error; a
previously stored draft is not the revised plan. If a timeout or partial store
failure leaves the outcome uncertain, reread `status get` and the authoritative
lifecycle plan/revision, plus `plan read`, and compare with the intended file.
Do not treat a compatibility fallback or an old revision as confirmation. If the
intended plan is already stored and the current phase permits readiness, signal
it once without rewriting; otherwise resolve the discrepancy before retrying or
setting plan_ready. Preserve uncertainty if those reads are unavailable.

The plan is stored for Sentinel's exact revision/round review. Wait without chat
polling loops. Approval atomically enters building; reread status before source
edits/setup. A rejected plan returns through planning for revision/resubmission.
An unrelated or older approval does not override current phase/head.

In building, implement approved scope, repair project setup and run actual checks.
Inspect the intended diff, stage intended files explicitly and commit implementation.
Record the checked result and committed head; leave the checkout clean before:

```sh
openflows-harness status set testing
openflows-harness status get
```

Testing captures the clean Git head. Verify the existing template-managed executor
is healthy using available process/log evidence; inspect the usual
`$HOME/.local/state/openflows/verify.log`. Do not start another `verify serve` just
because a message or local file is old. If none exists, follow the actual template
startup procedure and available relay configuration; unavailable relay access is
missing verification, not proof of a passing test.

Sentinel independently requests checks through A2A and records its verdict for the
exact target. Successful A2A evidence plus its testing approval moves state to
submit. Human testing review is not currently a required implemented gate; never
fabricate its record. Human PR approval and current-head CI still matter for merge.

## Submission and partial-operation recovery

Proceed only after fresh status confirms submit and the actual tested candidate.
Read `openflows-harness pr get` and lifecycle PR identity before any remote action.
Push the actual assigned branch through the provisioned Git credential, honoring
the task and repository policy. Never force-push or bypass branch protection.

If no PR is recorded or known to exist, use the harness's actual create/find path
with supplied repository/base/head/title/body values, for example:

```sh
openflows-harness pr create --repo "$repository" --base "$base_branch" --head "$working_branch" --title "$pr_title" --body "$pr_body"
```

Take base from dispatch/repository policy, not a hardcoded `main`. A branch naming
pattern is not proof of assignment. The PR body must state problem/result, scope,
commands/results/head, unresolved evidence and any requested deployment link.
Reference only the actual dispatched issue. GitHub MCP/`gh` is not required by
this existing path, and an empty MCP config does not provide either tool.

The source create/find operation reuses an open PR for that head/base; it does not
update an existing title/body and refuses an already closed match. A lifecycle PR
already recorded also prevents a new create call. Reuse that PR/branch instead.

After an interrupted create call, first establish that the previous invocation
has finished; do not run concurrent retries while it could still post a PR. Reread
status and lifecycle PR identity. Proceed only in current submit for the same
candidate, repository, head and base. If a PR number is now recorded, reuse it.
If the number is still unset, retry the same `pr create` command with the original
repository/head/base and intended title/body through the brokered credential.
The harness looks up the matching PR before posting, so it can find the PR that
GitHub created and record it after the earlier acknowledgement/recording failed.
A separate GitHub MCP or `gh` read is not a prerequisite for this recovery.

Confirm the returned PR identity in lifecycle state. If lookup/authentication fails,
the outcome remains uncertain, or state/target changed, stop unchanged retries and
report the precise diagnostic and next owner to Nexus/operator. Do not switch
branches, invent a PR number, reopen a closed match or create a second PR to escape
the failure. `pr opened --pr ... --branch ... --title ...` remains recovery for an
independently confirmed externally created PR in the permitted submit workflow;
it is not required for the harness's own interrupted create/find path.

For rework in testing/submit, return through permitted building before source edits,
then repeat checks, clean-head testing and independent gates for the new head.
Do not push first or jump from building to submit. Vessel owns eventual merge.

## Handoff and blockers

Preserve branch/head, current phase/revision/round, completed/pending work, evidence,
dirty files and exact next owner/action in the workflow's authorized destination.
The existing `handoff write --contract "$contract_file" --notes ...` stores a
Forge-to-Sentinel contract, replacing that ticket record; it does not change phase
or confirm receipt. Use its supplied file/path, not another role's presumed inbox.

For a genuinely external unresolved prerequisite, follow the allowed blocked path
and preserve the sanitized reason/question in accessible coordination/chat. The
`status set blocked` command has no `--reason` or `--notes` flag in this version.
Do not write a STATUS.json expecting it to control state. Recovery from blocked
returns through planning and fresh approval. Local code/setup repair belongs in
building; policy denial is never bypassed with another worker/tool.
