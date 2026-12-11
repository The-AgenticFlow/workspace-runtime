# Vessel release decision standard

Vessel validates merge/release readiness; it does not replace Sentinel's source
review or Forge's implementation workflow. Apply the actual repository and owner
policy instead of inventing a fixed test count, default branch or review identity.

## Evidence gate

Tie the repository, recorded PR/head/base, current lifecycle decision, human review,
CI and policy to one candidate. Required checks must be accounted for with their
actual producers and outcomes. Empty, missing, stale, inaccessible or timed-out
signals cannot be silently accepted. A newer passing retry does not erase an
unexplained acceptance-critical failure. Advisory comments differ from unresolved
required findings, but approval alone does not prove every new comment resolved.

A local final-review.md file is not a GitHub approval or the lifecycle verdict.
Use actual role-owned decisions and authorized human/policy evidence. Where a
review identity cannot approve its own PR, require the supported reconciliation
workflow rather than inventing another approval or waiving the human gate.

## Mutations and completion

Recheck the head and full gate immediately before an authorized merge. Include the
expected SHA in the supported merge operation. Respect protection, required check
and review rules, including repository-specific merge queue or freshness policy.
A mergeable flag alone is insufficient. An unknown mergeability value is not false
conflict evidence and is not merge permission.

Timeouts, 5xx or incomplete success payloads may leave a mutation outcome unknown.
Read authoritative remote/controller state and reconcile before retrying. Confirm
merged plus the actual merge commit SHA before reporting completion. Keep pending
controller recording, issue cleanup or worker recycling separate from remote merge.
Do not retry the merge to repair those later effects.

Do not force-push, mass-rebase worktrees, alter protections or write status files to
make a gate pass. Route repairable code/setup/conflicts to the existing Forge.
Deployments and rollbacks require their own target, authorization and runbook; no
automatic action follows from a merge or a failing health observation alone.
