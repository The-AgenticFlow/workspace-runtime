# Review, conflicts and CI rework

Owner: OpenFlows maintainers (Forge/runtime). Callers: coding, forge-ci-fix,
address_review and ci_fix. Read [delivery-contract.md](delivery-contract.md) for
current-state and PR operations, and [verification.md](verification.md) for result
classification. Reviewed 2026-12-10; refresh on review/directive, CI or gate changes.

## Bind the feedback first

Read current harness status/plan and actual PR/branch/head. Confirm the directive's
ticket and PR belong to this assignment. An old line number, approval or CI failure
may refer to a superseded head. Inspect relevant current code and the finding;
do not copy a newer head onto evidence generated for an older one.

Before editing frozen testing/submit source, use the permitted return to building
and confirm it. If state changed or that action is denied, preserve the error and
reassess from current evidence. The reviewer's message alone does not change phase.

Create a concise finding map: source/reviewer, requested behavior, affected code,
acceptance basis, fix/check, result and remaining owner. Address all relevant items;
do not stop after the first failure. A declined suggestion needs a reason grounded
in requirement/code evidence and an appropriate reviewer decision, not silent omission.

Conflicting feedback example: one comment requires preserving the existing exit
code while another asks for a new incompatible code. Compare the current ticket,
contract and approved plan, state the conflict and ask the authorized owner which
behavior is required. Continue unrelated approved fixes only if independent. A
changed acceptance requirement needs revised planning/approval before that edit.

## Conflicts and base changes

Inspect actual mergeability/divergence and repository branch policy. Fetch/read
the supplied target base only when relevant and permitted; do not unconditionally
merge `origin/main` for every CI or review directive. Preserve unrelated local work.
Resolve actual conflicting changes deliberately, integrating intended behavior from
both sides rather than blindly selecting one. Recheck affected behavior and gates
for the resulting head. Never force-push, edit other worktrees or bypass protection.

## CI diagnosis

Match check/job names and annotations to the repository's workflow, exact setup,
working directory and candidate. Reproduce relevant steps rather than guessing
`npm test` or a Cargo workspace command. Inspect the real first useful error, then
verify subsequent relevant steps; a setup failure may have prevented all tests.

Example: CI's clean checkout cannot run `.venv/bin/python` although local tests
pass. Reproduce a clean checkout's declared setup and job command. Correct the
missing setup/activation within scope, then run the same check there. Do not claim
remote CI is green from the local reproduction; record it as local evidence and
wait for actual current-head remote results.

If failing job logs or a necessary external credential are unavailable, record the
precise missing operation and owner. Do not retry unchanged authentication/policy
errors or mark unexecuted jobs successful. A flaky command requires failing and
passing evidence and a supported explanation, not repeated runs until green.

## Recheck, commit and handoff

Run the actual relevant checks, inspect/stage intended fixes, commit and leave the
checkout clean. Repeat testing/A2A and independent approval for that new head before
submission. Reuse the existing PR/branch in submit; no second PR or early push.
Keep a finding-to-fix report and explicit external gaps. On resume inspect which
changes are already committed/applied and the current phase/remote outcome before
replaying work, a readiness signal or a push. Missing acknowledgement is uncertainty,
not a reason to consume another workspace or start from scratch.
