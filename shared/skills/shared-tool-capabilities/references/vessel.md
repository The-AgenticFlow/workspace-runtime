# Vessel tool boundary

Owner: OpenFlows maintainers (Vessel/runtime). Sources: OpenFlows commit
`90e601f53e24678a681c5994aa14dba1117c1ae2`,
`crates/agent-vessel/src/node.rs`, `src/merger.rs`, and `crates/github/src/rest.rs`.
Reviewed 2026-12-10. Recheck on controller/GitHub policy, API, credential or runtime
changes. Caller: shared-tool-capabilities before Vessel CI, merge or diagnostics.

## Operations and permissions

Vessel's controller owns repository GitHub clients. Source methods for workflow
reads, CI status and PR merge are internal Rust interfaces, not exposed chat MCP
tool names. Use the actual controller context and authorized integration; the
empty shared MCP configuration provides no equivalent operations.

| Required operation | Evidence required / fallback |
| --- | --- |
| Read current PR/head, required checks, reviews and mergeability | Inspect the actual exposed operation/schema or supplied controller report. Tie results to the exact PR/head. Missing operation, access or required-check policy means incomplete merge evidence; request that specific input from Nexus/operator. |
| Merge an approved PR | Use only the authorized controller merge path with current-head checks, review gates and repository merge policy. No live merge was verified here. Do not replace it with a guessed MCP call, manual Git push, generic status transition or worker-store edit. |
| Confirm a remote outcome after an error | Read current remote PR/merge state through the authorized integration before a retry. If it cannot be read, preserve uncertainty and ask the controller/operator; do not emit confirmed completion. |
| Local diagnostic/report | Runtime Git/Python reads and scratch report IO are verified, with no controller mutation or cloud credential. This does not establish remote CI/merge/deployment access. |

Example: controller context includes a PR/head but its CI read is unavailable.
Report the PR, head, attempted operation and sanitized error; leave merge pending
and name Nexus/operator as the access owner. Missing or timed-out signals are not
successful checks. Follow the existing role merge gate; lifecycle contradictions
elsewhere remain #17 work.

Deployment, Docker/Kubernetes/Terraform and cloud operations require a separately
authorized target and verified interface. A runtime image is not a controller or
cloud toolbox. For a requested integration change, apply
[qualification.md](qualification.md) before claiming an MCP server is available.
