# Vessel interface maintenance

Owner: OpenFlows maintainers (Vessel/runtime). Reviewed 2026-12-10.

These maintainer notes are excluded from packaged and installed runtime assets.
The installed [evidence](../roles/vessel/skills/vessel-merge-protocol/references/evidence.md)
and [merge](../roles/vessel/skills/vessel-merge-protocol/references/merge.md)
procedures contain operational rules without requiring upstream source browsing.

## Inspected interfaces

Checked against OpenFlows commit `90e601f53e24678a681c5994aa14dba1117c1ae2`:

- [Vessel controller](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-vessel/src/node.rs): lifecycle gate checks, pending merge reservation, reconciliation, rework and completion effects.
- [PR monitor](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-vessel/src/pr_monitor.rs): current-head authorized reviews and feedback applicability.
- [CI poller](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-vessel/src/ci_poller.rs): configured polling bounds and conflict checks.
- [Merger](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-vessel/src/merger.rs): configured merge method and expected head passed to the GitHub client.
- [GitHub client](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/github/src/rest.rs): API read paths, CI aggregation, expected-SHA merge request and confirmed merge SHA read.
- [Lifecycle](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/lifecycle.rs): submit/head/decision/delivery gates and merge reservation/completion.
- [Harness operations](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/store.rs): merge-done CLI intentionally refuses manual recording; controller owns confirmation.

Revalidate when the controller, repository policy, GitHub client, review identities,
runtime tool exposure or template/credential delivery changes. Do not infer an
exposed agent tool from a Rust method, or compatibility from the asset version.

## Consumer limitations and deployment checks

This change improves agent guidance; it does not replace the controller algorithm
or certify that production executes the installed skills. Controller readiness is
a scheduling projection and still needs its actual deployment/policy integration.

The inspected client aggregates check suites and status contexts; some lower-level
paths classify skipped/neutral or empty suites as success without establishing the
full repository required-check policy. The combined path treats absent sources as
pending. Neither an enum nor workflow presence proves every required context and
producer passed. Guidance requires explicit current-candidate policy/evidence and
retains gaps rather than claiming an algorithm fix.

The merge client submits the expected SHA and avoids generic retry on uncertain
outcomes. Controller reservations remain pending on errors. An unmerged read alone
cannot prove that an earlier timed-out request is no longer in flight. Remote merge,
controller recording and post-merge effects are distinct and must be reconciled.

Local package checks and simulated PR/CI/merge-response exercises do not establish
live GitHub writes, lifecycle reconciliation, cloud rollout or rollback. Validate
those in provisioned integration environments. Keep evaluation inputs/results
outside runtime assets and the repository; summarize relevant evidence with review.
