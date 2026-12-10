# Nexus tool boundary

Owner: OpenFlows maintainers (Nexus/runtime). Sources: OpenFlows commit
`90e601f53e24678a681c5994aa14dba1117c1ae2`, `crates/agent-nexus/src/lib.rs` and
`crates/github/src/rest.rs`; workspace-runtime Dockerfile. Reviewed 2026-12-10.
Recheck when controller context, tool schema, credential scope or runtime changes.
Caller: shared-tool-capabilities for Nexus issue routing, gates and diagnostics.

## Operations and permissions

| Task | Interface and boundary | Availability / missing-tool path |
| --- | --- | --- |
| Discover/refresh repository issues | The controller's supplied repository-scoped context or an actually exposed issue-read integration; use the supplied owner/repository. | Source shows a controller GitHub client, not a guaranteed chat MCP tool. If no refresh operation is exposed, label supplied data as a snapshot and request current issues from the controller/operator. |
| Assign, recover, decide command gates | Return the role workflow's single JSON decision for the current supplied context. The controller applies the state mutation. | Do not edit worker slots or Redis directly. If required context/decision acknowledgement is missing, preserve the decision draft and identify the missing controller input. |
| Report or create a local diagnostic | Available file tools or Python/Git reads in the actual workspace; a permitted scratch report. | Runtime-image local read/report IO is verified. It does not prove live controller store or GitHub write access. |
| Notify a human | Only an exposed, authorized controller notification operation with the task's intended recipient. | A Slack label in the persona grants no messaging transport. Preserve the unblock question for the operator if delivery is unavailable. |

Example: a supplied snapshot has one assignable ticket but worker capacity cannot
be refreshed. Report the snapshot version/time, missing capacity operation and next
owner; do not invent an idle worker or call a tool name copied from an old example.
If an issue-list tool is exposed, inspect its actual schema and scope the read to
the supplied repository before using it. Retain pagination/completeness limits.

No live issue/assignment/notification write was verified by this ticket. Nexus
controller operations remain conditional. A fixture harness read inside a Nexus
image is not a reason to replace controller decisions with worker CLI mutations.
