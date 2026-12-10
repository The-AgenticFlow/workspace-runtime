# Forge tool boundary

Owner: OpenFlows maintainers (Forge/runtime). Sources: OpenFlows commit
`90e601f53e24678a681c5994aa14dba1117c1ae2`, harness crate 1.2.1,
`crates/openflows-harness/src/main.rs` and `src/store.rs`; runtime Dockerfile.
Reviewed 2026-12-10. Recheck on mounted harness, executor, project or scope changes.
Caller: shared-tool-capabilities before Forge implementation, rework or setup.

## Operations and permissions

- Repository inspection: Git and Python are supplied by the image. Check actual
  branch/head and dirty files in the assigned checkout. Source edits, local commits
  and project setup follow the approved role workflow, not this preflight alone.
- Coordination: use the externally mounted `openflows-harness` with injected
  tenant/ticket/role. It is not bundled into this runtime. Diagnose with
  `command -v openflows-harness` and `openflows-harness plan write --help`.
  Read current `status get`, `dispatch read` and the relevant plan before acting.
- Plan upload uses `openflows-harness plan write --file "$plan_file"`, where
  `plan_file` is the exact absolute chat plan path supplied by the workflow.
  Runtime-image fixture upload/read was verified. It does not bypass live Coder
  hooks, permit an arbitrary plan path or authorize editing before approval.
- PR operations: the existing role workflow uses `openflows-harness pr create`
  and the provisioned brokered credential. Git push and remote PR creation were
  not tested here. Do not require GitHub MCP or install `gh` merely to duplicate
  that path. Missing brokered access goes to Nexus/operator with the exact error.
- Project test/SDK/browser tools are project dependencies. Neither Node/npm nor
  Playwright/document libraries are supplied by the runtime image. Inspect project
  setup and establish the executor's environment during permitted implementation.

Example: `command -v node` fails for a Node project. Record a local setup gap,
install using the project's documented process when the active phase permits it,
then verify the real build/test command in the executor environment. A successful
Python diagnostic is not evidence that Node tests passed. An unavailable external
package credential is an access question for Nexus, not an unchanged install loop.

For MCP development, read [qualification.md](qualification.md) before selecting
the project-pinned SDK/transport or editing workspace configuration. Creating a
server implementation does not establish that a consuming role can call it.
