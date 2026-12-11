# Review the recorded PR candidate

Use only in submit with an actual recorded PR. Apply
[review-contract.md](review-contract.md) and
[findings.md](findings.md); use [verification.md](verification.md) when evaluating
test evidence. A request mentioning a PR does not establish its head or phase.

Read the actual repository, base/head, PR diff and review discussions through the
available authorized interface. Compare remote head, lifecycle head, approved plan
revision and tested head. Missing PR/diff access is an explicit gap, not a reason
to invent a diff or approve the local branch alone. If the head changed, reassess
that candidate and its evidence rather than reusing prior tests/approvals.

Map acceptance to code, error/invalid cases, meaningful assertions and independent
results. Inspect data/control flow and relevant callers beyond the diff where
needed. Check public compatibility, credential/data handling, permission boundaries,
retry/idempotency and partial failure behavior where touched. A named linter is
not assumed installed; use applicable project checks and substantive code reasoning.

For a security/reliability finding state the actual trigger/data path, consequence
and evidence. A broad catch returning success, for example, can conceal persistence
failure even when happy-path tests pass. Require the scoped fix and failure-path
regression. Do not approve an unresolved consequential defect merely because CI is
green or someone promises a follow-up. Avoid hypothetical claims unsupported by the
reviewed code or the assigned threat/operating context.

Reconcile each prior required finding against the current diff and new evidence:
fixed, remains, superseded with reason, or owner decision needed. Conflicting review
requests need their acceptance basis and a specific owner question; do not silently
apply whichever message arrived last or reinterpret the requirement yourself.

Inspect current-head required CI where available; missing/pending/timed-out checks
are incomplete evidence, never success. Necessary unresolved verification prevents
Sentinel approval; do not wait for a future human PR approval before issuing your
own justified verdict, since human approval is a separate merge requirement.
A substantiated defect tied to the current PR/head can justify rejection even if
other review inputs are missing; state those gaps and never claim a complete review.
An unresolved code or required evidence gap receives a current-target reject with
actionable next steps. Do not set Forge's phase directly or patch the PR yourself.

Write final-review.md with exact target and criterion mapping; record the verdict
with `review submit`. Controller GitHub delivery may be queued/retried separately.
Check the actual outcome before claiming a posted review or inline comment. If
transport is unavailable, keep file/line findings in the report, note pending
delivery and owner, and avoid duplicate independent GitHub writes. A stored verdict
is not remote CI success, human approval or a merged PR; Vessel confirms those.
