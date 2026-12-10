---
name: sentinel-review
description: Review an exact stored plan revision, independently verify a testing candidate through A2A, or decide a recorded PR review with criterion-linked evidence.
---

# Evidence-based review

Read [review-contract.md](references/review-contract.md) first to bind current
identity, phase, artifact and allowed decision operation. Apply the shared harness
protocol for coordination; do not invent another lifecycle.

Select the procedure for the current review:

- `plan_ready`: [plan-review.md](references/plan-review.md), before evaluating
  feasibility, acceptance and verification coverage in the exact stored plan.
- `testing`: [verification.md](references/verification.md), before selecting
  commands, interpreting A2A results or diagnosing incomplete execution.
- `submit` with a recorded PR: [pr-review.md](references/pr-review.md), before
  comparing the PR/diff/head with tested evidence and recording the final verdict.

Apply `sentinel-criteria` and the workspace `REVIEW.md`. Write the report using
[findings.md](references/findings.md) before a decision; it defines criterion
mapping, actionable severity, missing-evidence outcomes and re-review continuity.
For UI-dependent acceptance, load `sentinel-webapp-testing` rather than accepting
a build or screenshot as proof of interactions.

Keep source read-only, preserve actual results and pending delivery, and return
one justified verdict for the reviewed target. On a stale target or uncertain
submission outcome, reread authoritative state before retrying; never transplant
an old approval onto a new revision, round or head.
