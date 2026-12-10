# Nexus interface maintenance

Owner: OpenFlows maintainers (Nexus/runtime). Reviewed 2026-12-10.

These notes record the implementation sources used to maintain Nexus guidance.
They are repository documentation and are not packaged or installed as runtime
instructions. The installed
[decision contract](../roles/nexus/skills/nexus-orchestration/references/decision-contract.md)
contains the operational fields, decisions and limitations without requiring
the agent to browse upstream source.

## Source provenance

The contract was checked against OpenFlows commit
`90e601f53e24678a681c5994aa14dba1117c1ae2`:

- [Nexus prep, exec, post and AgentDecision](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-nexus/src/lib.rs).
- [Ticket and worker-slot types](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/state.rs).
- [Registry and capacity](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/registry.rs).
- [Pause signal](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/pocketflow-core/src/node.rs).

Revalidate the installed contract and its callers when controller context/actions,
registry, provisioning, authorization or gate transport changes. Check compatibility
against the deployed controller rather than the runtime asset version alone.

## Integration boundaries to recheck

The inspected automatic `exec` uses rules. Editing agent assets does not change
that selection algorithm or establish that a production controller invokes them.
Prepared rework, review delivery, merge-ready PRs and new assignment have distinct
inputs; raw recovery diagnostics must not substitute for those prepared inputs.

The inspected command-gate `post` selects the first map entry rather than binding
to `assign_to`. Until the consumer supports exact targeting, the runtime guidance
requires a pause when multiple entries exist. Worker-side storage helpers do not
establish end-to-end controller gate delivery.

Local asset validation and synthetic reasoning exercises cannot establish live
controller execution, command-gate receipt or remote GitHub effects. Validate those
separately in a provisioned integration environment. Keep run-specific evaluation
inputs and outputs with the review or CI artifacts rather than in runtime assets.
