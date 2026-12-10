# Role tool matrix and validation (#64)

Owner: OpenFlows maintainers, runtime and owning role. Reviewed 2026-12-10 against
workspace-runtime base `f6306dab9263705dc267d412785bdc7c50ad42c4` and OpenFlows
`90e601f53e24678a681c5994aa14dba1117c1ae2` (harness crate 1.2.1).
This implements the tool/permission/fallback portion of epic #56 and #57's G8.
It does not implement every role improvement or certify live agent performance.

## Selection and evidence levels

The existing externally mounted harness, Git and Python cover the locally
verified operations below. No new MCP server is needed or enabled by this change.
GitHub discovery/check/merge operations belong to controller integrations; they
do not justify sharing a GitHub write credential with every workspace.
`shared/config/.mcp.json` remains `{"mcpServers": {}}`.

- **Image-verified:** the operation ran inside the actual role runtime image with
  synthetic data and its persisted effect was checked. This is stronger than a
  maintainer-host command, but does not establish live Coder hooks or credentials.
- **Source-inspected:** the named upstream implementation exists. Its presence
  does not expose a chat tool or prove the deployment's access/scopes.
- **Conditional/gap:** the target environment must supply and qualify the interface
  before it is described as available. A persona permission label is not setup.

The deployed workflow remains authoritative. Tenant/role environment variables
route requests; they do not constitute a security boundary or demonstrate server
authorization. This matrix does not claim that all harness writes enforce every
role or tenant constraint. No shared administrator/store credential is introduced.

## Role-by-role matrix

Each role loads the [tool skill](../shared/skills/shared-tool-capabilities/SKILL.md)
and only its own reference at the point of tool selection/diagnosis. Scope below
describes the required permitted scope, not a newly granted permission.

| Role / task | Required operations and intended scope | Current interface and evidence | Unavailable-tool path |
| --- | --- | --- | --- |
| Nexus intake, routing and gates | Repository-scoped issue/context reads; one controller assignment/gate decision; authorized human escalation | [Nexus reference](../shared/skills/shared-tool-capabilities/references/nexus.md). Local image status/dispatch reads and scratch report write/read verified. Controller issue discovery, state application and notification are source-inspected/conditional, not verified live tools. | Use supplied context with freshness/completeness limits. Request the specific missing refresh, capacity or notification operation from the controller/operator. Preserve a decision draft; no direct worker-store edit. |
| Forge investigate, plan and implement | Assigned repository reads; approved source/setup edits and local commits; plan upload in planning; scoped brokered push/PR operation in its workflow | [Forge reference](../shared/skills/shared-tool-capabilities/references/forge.md). Image Git/Python reads, documentation commit/read and mounted harness plan upload/read verified. Project toolchains, remote Git push/PR creation and executor routing remain conditional. | Diagnose executable/setup first. Repair project tooling in the permitted phase using project conventions; missing external credentials go to Nexus/operator. Do not install GitHub MCP merely to duplicate the existing PR CLI. |
| Sentinel independent verification and review | Exact assignment/revision/round/head reads; scoped report and reviewer decision; actual Forge A2A results; GitHub comment delivery if exposed | [Sentinel reference](../shared/skills/shared-tool-capabilities/references/sentinel.md). Image status/dispatch and plan-rejection write/read verified; stale target rejected without mutation. A2A, browser tests and remote inline-review delivery remain conditional. | Preserve missing evidence and actionable diagnostics. Return repair to Forge through the review workflow; missing external access goes to Nexus/operator. Do not replace A2A evidence with a local smoke test or claim comments were posted. |
| Vessel CI and merge | Read current PR/head, checks, reviews and mergeability; controller merge only after role gates and repository policy | [Vessel reference](../shared/skills/shared-tool-capabilities/references/vessel.md). Local image read/report IO verified. GitHub client reads/merge are source-inspected controller operations, not configured MCP calls; no remote merge tested. | Leave the PR pending; preserve PR/head and missing operation/policy/access. Ask Nexus/operator for that capability. Missing CI or unavailable confirmation is incomplete evidence, never successful merge. |
| Lore documentation, history and artifacts | Exact-source/history reads; assigned documentation file/commit writes; artifact generation/QA and workflow submission where configured | [Lore reference](../shared/skills/shared-tool-capabilities/references/lore.md). Image Git/Python reads, docs commit/read, scratch report and `docs status` read verified. General history access, docs submission, remote publication and artifact SDK/renderers remain conditional. | Request missing history/source from Nexus. Preserve drafts and unresolved claims; identify required renderer/SDK and setup owner. Never label an unrendered artifact inspected or a local commit published. |

All five image probes used the mounted harness for synthetic status/dispatch reads.
Nexus/Vessel controller paths are separate consumers: those fixture reads are not
instructions to migrate controller decisions into worker CLI writes.

## Setup, authentication and least privilege

- The runtime [Dockerfile](../Dockerfile) supplies Git, curl, jq and Python, and
  expects programs mounted at `/opt/openflows/programs`. It does not install the
  agent CLI, Node/npm, GitHub CLI, browser or document libraries. Check the actual
  consuming image/project, not this editor's available tools.
- Use template-injected ticket/tenant/role and the existing approved credential
  delivery mechanism. Do not print runtime credential files, Redis URLs, tokens
  or environment dumps. Never put credentials in role assets or MCP configuration.
- For controller operations, verify actual exposed schema, repository scope,
  read/write permission and current-head policy before use. Internal Rust methods
  are source evidence only; similarly named MCP tools are not implied.
- No integration configuration is enabled by this PR. Future optional integrations
  must follow [qualification.md](../shared/skills/shared-tool-capabilities/references/qualification.md):
  named consumer, pinned source/SDK, minimal scope, actual consumer read/write plus
  denial/error evidence, credential boundary, cleanup and diagnostic fallback.
  Retain project configuration and keep the shared config minimal.

## Executed evidence

The [sanitized result record](evidence/role-tools-2026-12-10.json) contains the
Docker image config IDs, mounted binary hash and observed output from the final
run. Config IDs identify local image contents; they are not published registry
manifest digests. Harness SHA-256:
`df64d81c67e212a66250c0b984a4bcaac4ecdc9413e1760f4e62386d7e8b0955`.

All five linux/amd64 images built and passed
[check_role_tools.py](../scripts/check_role_tools.py). Each used UID/GID 1000,
a read-only root filesystem, all Linux capabilities dropped, no privilege
escalation, a read-only mount of only the harness executable, and temporary home
and scratch filesystems. No Docker socket or host credentials were mounted into
roles. Redis had persistence disabled, no published port and no external network;
role containers shared only that isolated fixture network namespace. The verifier
removed its generated containers in cleanup. These restrictions describe the test
configuration, not a change to the production Dockerfile or provisioning contract.

Observed operations:

- Every role: install actual assets/workspace guidance; verify empty MCP config;
  read status/dispatch; write/read a scratch capability report using Python.
- Forge: upload/read the synthetic plan, check stored revision and phase; create
  and read a local documentation commit. No remote Git/PR write.
- Sentinel: reject a stale review target without changing state; submit a valid
  fixture plan rejection and read `plan_rejected`. No live review or A2A success.
- Lore: read the docs-gate record and create/read a local documentation commit.
  No docs submission or operator approval.
- Nexus, Forge, Vessel and Lore: attempted review-gate writes were rejected with
  state unchanged. This proves the tested command's role guard, not universal
  authorization or isolation for every CLI operation.
- `gh`, `node`, `npm`, `pdftoppm` and `libreoffice` were absent in these images.
  An unmounted harness was also correctly diagnosed as absent. The guidance
  describes these as gaps and never supplies invented substitute tools.

The first fixture run exposed a setup failure: Docker created the image working
directory as root under the temporary home mount, so Git initialization failed.
The verifier now starts at `/tmp` and lets UID 1000 create its workspace. The full
run then passed without broadening permissions or using sudo.

## Reproduce

Use Docker and a Linux amd64 harness built from the pinned OpenFlows checkout.
The harness is an explicit argument; the verifier never downloads programs or
connects to a supplied/live Redis URL. Preload the pinned fixture image explicitly:

```sh
docker pull redis@sha256:7f7d30b7fdd09467bac58198a1f166dd69789d348d4fe859cccb20e0cf287fbe
for role in nexus forge sentinel vessel lore; do
  docker build --platform linux/amd64 --build-arg ROLE="$role" -t "workspace-runtime-$role:ticket-64" .
done
python3 scripts/check_role_tools.py --harness /absolute/path/to/openflows-harness --tag ticket-64
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

The optional verifier requires local Docker permission; it runs no live GitHub
operation and uses no remote project credentials. Its output is JSON suitable for
a sanitized review record. Existing CI remains independent of a sibling checkout
or externally staged debug binary.

Upstream sources for refresh:
[harness CLI](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/main.rs),
[harness writes](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/store.rs),
[Nexus controller](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-nexus/src/lib.rs),
[Vessel controller](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/agent-vessel/src/node.rs),
[GitHub client](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/github/src/rest.rs).

Revalidate affected matrix rows on runtime/template, mounted program, controller,
project SDK/renderer, credential scope or permission changes. Record failures as
gaps rather than extending an old availability claim. No new server is claimed as
live-qualified; live Coder/controller, remote GitHub and optional MCP qualification
remain explicit deployment checks. This change requires no schema or persistent
data migration and does not audit #17's complete lifecycle or #30's provisioning.
