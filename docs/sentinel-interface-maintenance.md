# Sentinel interface maintenance

Owner: OpenFlows maintainers (Sentinel/runtime). Reviewed 2026-12-10.

These are maintainer notes, excluded from packaged and installed runtime assets.
The installed
[review contract](../roles/sentinel/skills/sentinel-review/references/review-contract.md)
contains operational commands and boundaries without requiring source browsing.

## Sources and refresh triggers

The contract was checked against OpenFlows commit
`90e601f53e24678a681c5994aa14dba1117c1ae2`, harness crate 1.2.1:

- [CLI](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/main.rs): gate decide, verify request and review submit arguments.
- [Harness store operations](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/store.rs): request result handling, successful verification recording and exact-target PR review.
- [Lifecycle](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/lifecycle.rs): phase, revision, round, head and verification prerequisites.
- [A2A result types](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/a2a-protocol/src/verify.rs): task, head, exit, timeout, artifact and executor fields.
- [Sentinel hook](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-nexus/src/hooks/sentinel.rs): source-read-only policy and permitted review artifacts.

Recheck guidance when mounted programs, lifecycle/result schemas, review artifact
policy, executor startup, controller delivery or available browser tools change.
Compare the deployed program and current help, not the runtime asset version alone.

## Boundaries to preserve

Testing requests require `--expect-exit 0` even though parser help describes the
option more generally. The request returns task output before recording successful
verification; a failed lifecycle update can therefore coexist with printed task
exit 0. Approval requires current recorded verification and substantive evidence
for every applicable criterion, rather than merely one passing task.

Sentinel writes review artifacts, not project source or setup. Testing/PR rejection
returns repairable work to Forge's building workflow. No human-testing record is
currently required; human PR approval and current-head CI remain merge gates.
Lifecycle verdict storage and remote GitHub review delivery are separate outcomes.

Source inspection, local parser/help checks and installed instruction exercises
cannot establish live relay execution, controller review delivery, browser behavior,
human approval or merge. Verify those separately in provisioned environments.
Keep run-specific evaluation inputs, outputs and candidate repositories outside
runtime assets and the repository; summarize relevant results with the review.
