# Forge interface maintenance

Owner: OpenFlows maintainers (Forge/runtime). Reviewed 2026-12-10.

These notes record the implementation sources used to maintain Forge guidance.
They are repository documentation and are not packaged or installed as runtime
instructions. The installed
[delivery contract](../roles/forge/skills/forge-coding/references/delivery-contract.md)
contains the operational steps and limitations without requiring the agent to
browse upstream source.

## Source provenance

The contract was checked against OpenFlows commit
`90e601f53e24678a681c5994aa14dba1117c1ae2`, harness crate 1.2.1:

- [CLI arguments and commands](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/main.rs).
- [Store operations](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/store.rs).
- [Lifecycle transitions](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/lifecycle.rs).
- [PR lookup and creation](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/github_pr.rs).

Revalidate the installed contract and its callers when mounted programs, template
startup, plan paths, credentials, verification executors or lifecycle behavior
change. Check actual CLI help and the deployed implementation rather than inferring
compatibility from the runtime asset version alone.

## Integration boundaries to recheck

Testing captures a clean Git head; source rework returns through building and
requires renewed verification. Keep the template-managed verification executor
healthy rather than starting another instance on each transition. Sentinel owns
the independent testing verdict; human testing approval is not currently an
implemented gate. Required PR approvals remain separate.

PR create/find can reuse an open PR for the same head/base, but does not update
its title/body. A recorded lifecycle PR prevents a second create operation.
Recovery after a partial write requires confirmation of the actual remote result.
Handoff storage does not change phase or establish recipient acknowledgement.

Local asset checks and synthetic coordination exercises cannot establish live A2A,
Sentinel approval, remote CI, publication, merge or deployment. Validate those in a
provisioned integration environment. Keep run-specific evaluation inputs, outputs
and reports with review or CI artifacts rather than in runtime assets.
