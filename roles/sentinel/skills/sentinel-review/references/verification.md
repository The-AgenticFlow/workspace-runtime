# Independent implementation verification

Use in testing for the clean committed candidate. Apply
[review-contract.md](review-contract.md) and use
[findings.md](findings.md) to retain all results and gaps.

## Choose checks that establish acceptance

Read the approved plan, candidate diff, actual implementation and tests. Map each
criterion and consequential regression risk to inspection, a project test or a
specific behavior check. Inspect test assertions and mocks: a green suite that never
exercises the changed CLI/error path cannot prove that criterion. Reuse existing
commands and targeted regressions; add broader checks when changed scope or observed
failures justify them. Do not demand every possible test or invent package scripts.

Send execution through Forge's existing A2A executor. For a repository whose actual
script is `scripts/test.sh`, for example:

```sh
openflows-harness verify request --timeout-secs 180 --expect-exit 0 -- sh scripts/test.sh
```

Replace that command with the actual project check. Every program/argument is a
separate token after `--`; request options precede it. Operators, variables and
pipelines after `--` are literal arguments, not shell evaluation. Do not send one
`--argv "program flags"` token, append shell operators or use wrappers to evade
policy. Correct a malformed request before diagnosing code. A needed negative
exit assertion belongs inside a project test that returns 0 when correct; gate
evidence requires `--expect-exit 0`, even if CLI help describes other values.

## Inspect actual task evidence

Preserve task_id, argv, executor identity, head_sha, exit_code (including null),
timed_out, duration and relevant stdout/stderr/artifact observations. Verify the
requested command actually ran the intended assertions, with dependencies available
in the temporary checkout. A compiled binary or import-only check is only a smoke
result. Artifact hashes establish identity, not correctness or rendered inspection.
A repeated success marker in logs cannot replace a terminal result.

The harness prints the result plus captured output, and rejects timeout, missing
exit, unexpected exit or candidate-head mismatch. Its own process status matters
as well: a failed post-result lifecycle write may leave printed exit-0 task output
without recorded verification. Reread verified_head and verification_task before
testing approval. Match the recorded verification_task to a known successful
terminal task at verified_head, including its command and recording outcome.
When several checks ran, the stored task may be the latest successful one; retain
the other criterion-linked results too. An unknown or mismatched stored task is
unreconciled evidence, not permission to assume a write succeeded or to relabel
another result. Obtain the actual linkage before approval.
The recording evidence is the actual request command outcome plus a fresh
`openflows-harness status get`: verified_head and verification_task must identify
the returned successful head/task. There is no extra recording-outcome field to
invent. Retain the terminal result with the report. `verify list --pair-id` can
show the latest pair result, not a guaranteed full task history; use an exposed
authorized task read if available, or obtain appropriate fresh verification when
lost evidence cannot be recovered. Do not assume latest means the required task.
A single successful recorded task is a mechanical prerequisite,
not proof that every criterion passed: preserve earlier failed or missing checks.

| Observation | Interpretation and recovery |
| --- | --- |
| Assertions run and fail | Failed behavior/check; cite the failing case and actual output, reject the testing target with a fix/recheck for Forge. |
| Import/tool absent before assertions, or exit_code null | Setup/executor failure, not passed tests or proved application defect. Return actionable setup repair to Forge through testing rejection/building. |
| Invalid request argv/options | Correct request syntax within policy and retry the intended check; retain the failed invocation, do not attribute it to source. |
| Relay unavailable, task unclaimed, no terminal result | Execution unverified. Preserve transport/task diagnostic and next owner; do not approve, fabricate an exit, or start duplicate executors. Forge/operator diagnoses the existing executor/relay. |
| timed_out true or result unknown | Incomplete check, even with partial green output. Inspect actual completion/claim state before a bounded retry; distinguish transient transport from a repeatable slow check. |
| head_sha differs from candidate | Stale evidence. Recheck authoritative identity and obtain evidence for the actual target; do not relabel the old output. |
| Failure followed by a passing retry at the same head | Possible flake, not automatic success. Keep both runs, establish cause/scope and whether acceptance is reliable. An unexplained acceptance-critical intermittent failure still prevents approval. |

Use a bounded diagnostic retry only when evidence suggests a transient cause and
it will not duplicate a running task. Do not retry until green, weaken assertions,
change success criteria or bypass a denied command. Missing external access is a
specific Nexus/operator question; a repairable local toolchain belongs to Forge.

Example: stdout ends with "8 passed" but the task timed out with no terminal exit.
Report incomplete verification, not 8 passing acceptance checks. Example: a suite
passes at H1 while the lifecycle candidate is H2. No approval for H2 follows.
If testing remains H1 but evidence is from H0, reject H1 for missing current-head
verification or obtain correct evidence before a decision; never attach H0 to H1.
