# Bind readiness to the current candidate

Read the supplied controller assignment and actual repository, PR number, head,
base and owner workflow. A pending queue or ready_for_merge label is a scheduling
snapshot, not merge authorization. Use only available scoped read operations;
internal client methods do not prove chat MCP tools are exposed. The tool inventory
is non-exhaustive: inspect the actual provider/template/project interfaces.

## Evidence to collect

- PR: current state, draft status, head SHA/branch, base branch, mergeability and
  actual merged flag/merge commit SHA when reconciling. Confirm it belongs to the
  recorded lifecycle ticket; unmanaged or separately gated docs work stays with
  its actual controller/operator workflow.
- Lifecycle-managed implementation: phase submit, recorded PR/head, revision/round,
  Sentinel's approved exact-target PR decision, authorized human approval and no
  pending review delivery. Inspect current identity, not a report filename alone.
- CI: required contexts and allowed producers from the repository's actual policy,
  latest applicable run/status per context and candidate, run/check IDs, attempt,
  status/conclusion, timestamps and required/optional classification. Retain
  relevant failed attempts and missing results as explicit evidence.
- Review/policy: current applicable reviewer verdicts, authority, reviewed head,
  dismissals/rework evidence, unresolved required threads, code-owner and other
  protection rules, allowed merge method and any update/queue requirements.
  Do not infer a fixed reviewer count, branch main or merge method from examples.

A harmless read/help establishes availability, not write authority. On denied
policy reads ask the controller/operator for the authoritative scoped policy or
supported readiness result; do not dump credentials or interpret denied as empty.
Check pagination and completeness. A known required context with no result is
missing, even if every returned check is green. A status with the same name from
an unexpected producer cannot silently replace a required check.

## CI interpretation

| Current candidate observation | Decision boundary |
| --- | --- |
| Every applicable required context is present and successful; complete policy and other gates met | CI may support readiness; revalidate the full merge gate before action. |
| Required context fails, cancels, times out, errors or cannot start | Not success. Preserve check ID/attempt and failure diagnostics; route actual repair or access/setup ownership. |
| Required result queued, in progress, pending, unknown, absent or inaccessible | Hold; identify source, wait/refresh condition and owner. A successful optional job cannot fill the gap. |
| Only previous-head success exists | Stale evidence. Fetch current-candidate results; do not relabel old output. |
| Required job skipped/neutral | Not automatically successful verification. Read the actual required-check policy and reason; a workflow condition may have suppressed the necessary test. Until policy and acceptance establish sufficiency, hold. |
| Older failure and newer success at the same head | Match run/attempt/context/producer. Retain the failure and diagnose an unexplained consequential flake; do not choose whichever aggregate is green. |
| No applicable current-head CI results across the supported check/status sources | Missing CI evidence/setup, not a success result. Request the actual CI setup/policy owner; do not disable the gate. |

Check runs and commit statuses are alternative evidence sources: neither both APIs
nor GitHub Actions workflows are universally required. A repository may use an
external CI provider that publishes the configured required status contexts.
Missing `.github/workflows` alone does not invalidate complete authorized external
CI evidence; missing applicable results across all configured sources does.

An optional advisory check need not become an invented required gate. Record it
separately and determine whether it exposes an unresolved substantive requirement
or real policy blocker. Resolve contradictory aggregates from actual contexts and
producers; a client enum alone cannot prove every required condition is satisfied.

## Available interface shapes

Use the actual exposed tool schema. If an authorized interface accepts GitHub REST
reads, the existing integration uses these shapes (fill only supplied identities):

```text
GET /repos/{owner}/{repo}/pulls/{pr}
GET /repos/{owner}/{repo}/commits/{head}/status
GET /repos/{owner}/{repo}/commits/{head}/check-suites
GET /repos/{owner}/{repo}/commits/{head}/check-runs
GET /repos/{owner}/{repo}/pulls/{pr}/reviews
GET /repos/{owner}/{repo}/pulls/{pr}/comments
```

These are API paths, not shell commands, installed MCP names or a complete policy
API. Do not synthesize credentials or call methods copied from controller source.
Policy and thread-resolution metadata may require additional supported reads.
When absent, retain that gap; comments listing alone does not prove resolution.

Refresh before mutation. If remote head, lifecycle identity, required checks or
reviews changed, invalidate the old readiness assessment and inspect what changed.
A null mergeable flag often means GitHub is still computing; refresh boundedly,
not by inventing conflict files. A CI timeout alone proves neither conflicts nor
implementation failure. Use [recovery.md](recovery.md) and report unknowns.
