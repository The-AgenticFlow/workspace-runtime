# Review the stored plan

Use only in plan_ready for the exact uploaded revision and review round. Read
[review-contract.md](review-contract.md) before deciding and
[findings.md](findings.md) before reporting.

1. Extract the requested outcome and acceptance criteria from dispatch and any
   confirmed owner decisions. Separate requirements from assumptions and questions.
2. Inspect relevant existing source, consumers, tests, scripts and project standards
   read-only. Verify the plan's claims against that code; an attractive outline
   without source findings is not evidence of feasibility.
3. Map each criterion to a concrete proposed change and meaningful verification.
   Check boundaries, invalid inputs, error paths and likely regression risks in
   proportion to scope. Trace dependencies and segment exit conditions. Do not
   impose a file count, duration estimate or a new architecture merely for review.
4. Check whether setup and necessary access/targets are identified. Declared local
   tool installation can be planned building work; do not reject solely because a
   fresh workspace has no dependencies yet. An essential unspecified deployment
   target or changed requirement needs a named owner/question before approval.
5. Report feasible covered criteria and actionable deficiencies. Approve when the
   plan is implementable and verifiable; reject substantive omissions. Do not run
   project builds, install tools, rewrite Forge's plan or change source to review it.

Example: a ticket requires normalizing CSV headers, rejecting normalized duplicates
and CLI exit 2 with no success JSON. A plan proposes lowercasing keys and unit tests
only. Identify the missing Unicode casefold/collision behavior and CLI subprocess
checks with their relevant reader/CLI paths. Reject with those concrete corrections;
"add more detail" is not enough. On revision, verify those gaps and affected risks
rather than carrying forward the old rejection or accepting a cosmetic rewrite.

A plan can explicitly include repairing its declared setup before implementing and
running tests. Its proposed checks are planned evidence, never reported as executed.
