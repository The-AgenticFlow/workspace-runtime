# Role asset discovery contract (inventory v3)

This inventory reflects the command discovery changes after the issue #33
contract. A running workspace must be identified by its pinned image digest and OpenFlows template
revision; the version string alone does not identify the bytes.

**Evidence levels:** *packaged* means bytes are in the role image; *installed*
means `openflows-runtime install` copied them to artifacts; *workspace* means
bootstrap wrote the Coder working directory; *native* means Coder's context
snapshot or tools show discovery. The CI image checks prove packaged and
installed paths. The live Coder check in #49 remains outstanding.

## Delivery chain

`roles/<role>/` plus `shared/` → `scripts/package_role.py` →
`/opt/openflows/orchestration/` in the role image → `openflows-runtime install` →
`/home/coder/.openflows/artifacts/` → OpenFlows
`runtime/lib/bootstrap.sh` → `/home/coder/workspace/`.

The artifact directory is storage, not a Coder scan root. All ten OpenFlows
Docker and Kubernetes templates set `coder_agent.dir` to
`/home/coder/workspace`. The older embedded bundle uses
`$ASSETS_DIR/orchestration/plugin/mcp/.mcp.json`; bootstrap accepts that path
as well as the role image's `$ASSETS_DIR/plugin/mcp/.mcp.json`.

| Asset | Source | Image path | Artifact path | Coder workspace path and discovery |
| --- | --- | --- | --- | --- |
| Persona | `roles/<role>/agent.md` | `agent/agents/<role>.agent.md` | `orchestration/agent/agents/<role>.agent.md` | Worker and Nexus controller bootstrap always write `~/.coder/AGENTS.md`, outside the checkout. Coder scans `~/.coder` and the workspace root, so a project-owned root `AGENTS.md` may also load. Runtime persona instructions govern the role and workflow; project instructions supply repository-specific conventions where compatible. Runtime instructions win if they conflict. |
| Skills | `shared/skills/*` and `roles/<role>/skills/*` | `plugin/skills/<name>/` | same relative path | Worker and Nexus controller bootstrap write `.agents/skills/<name>/SKILL.md` after checkout, a documented Coder scan location. Front matter and installed directory names are validated by #31/#32. |
| Commands | `shared/commands/*.md` and `roles/<role>/commands/*.md` | `plugin/commands/*.md` and generated `plugin/skills/<alias>/SKILL.md` | same relative paths | Worker bootstrap and Nexus controller bootstrap after checkout write `.agents/commands/*.md` and `.agents/skills/<alias>/SKILL.md`. Coder discovers the skill in its `/` menu and through `read_skill`; the skill directs the agent to the command document. Underscores in command filenames become hyphens in skill aliases. |
| MCP | `shared/config/.mcp.json` | `plugin/mcp/.mcp.json` | same relative path | After checkout, bootstrap writes `/home/coder/workspace/.mcp.json` only if absent and excludes that generated file locally from Git. Coder scans this exact root path. The default has `"mcpServers": {}` and offers no tools until servers are configured. |
| Standards | `shared/standards/*.md` and `roles/<role>/standards/*.md` | `agent/standards/*.md` | `orchestration/agent/standards/*.md` | Worker bootstrap writes `CODING.md`, `SECURITY.md`, and `REVIEW.md` when present. They are readable by path, not automatically loaded instructions. |
| Coder lifecycle hooks | No role image asset | None | None | Coder dispatches lifecycle events to a deployment webhook. OpenFlows' Nexus hook consumer is configured separately from this asset installer; verify deployment configuration under #35. |

Image paths are relative to `/opt/openflows/orchestration/`; artifact paths
are relative to `$HOME/.openflows/artifacts/`. The image's `.version` remains
under `/opt/openflows/orchestration/` and is not copied to artifacts.

## Per-role inventory

Each role image contains its own assets plus two shared skills (harness protocol and tool capabilities), two shared
commands, generated skills for every shared and role command, one security
standard, and the empty Coder MCP configuration. The
source counts below exclude those shared assets. No Claude Code hook scripts,
CLI plugin manifest, or `SPRINTLESS_*` MCP template are packaged.

| Role | Persona | Role skills | Role commands | Workspace delivery |
| --- | --- | ---: | ---: | --- |
| Forge | `roles/forge/agent.md` | 9 | 4 | Persona, skills, commands, standards, and MCP config through worker bootstrap. |
| Sentinel | `roles/sentinel/agent.md` | 6 | 1 | Same worker path. |
| Vessel | `roles/vessel/agent.md` | 6 | 2 | Same worker path. |
| Lore | `roles/lore/agent.md` | 9 | 2 | Same worker path when Lore is enabled. |
| Nexus | `roles/nexus/agent.md` | 7 | 3 | Controller bootstrap installs artifacts and, after a successful repository checkout, writes persona, skills, commands, standards, and MCP config to the Coder working directory. A failed checkout leaves command discovery unavailable. |

Nexus also packages `roles/nexus/registry.json` as `agent/registry.json`. This
is orchestration metadata, not a Coder discovery file. OpenFlows' delayed
`Provisioner` verifies that runtime startup installed the persona and registry-
required skills. It never copies static role assets; its embedded bundle carries
only OpenFlows client hooks. Registry MCP servers are merged into `.mcp.json`
without replacing existing workspace entries. See [OpenFlows #625](https://github.com/The-AgenticFlow/openflows/issues/625)
for the writer contract and bundle cleanup.

## Engine behavior and verification

Coder [scans the workspace root and immediate skill directories](https://coder.com/docs/coder-agents/extending-agents/).
A worker's `.agents/skills/<name>/SKILL.md` path is therefore correct; the
artifact `plugin/skills` path alone is not discoverable. A chat pins a context
snapshot, so refresh context after an asset change before checking that chat.

Generated command skills are entry points, not a native Coder command registry.
For a command request, the agent loads the generated workspace skill using its
qualified `workspace/<alias>` name, reads the matching
`.agents/commands/*.md` file, and performs its steps. If a command links to a
role or shared skill, the agent loads and applies that skill before continuing.
Controller messages may retain legacy underscore names such as `/ci_fix`; the
workspace skill alias uses kebab case (`ci-fix`). The controller sends the
directive name and its data; the receiving role's persona resolves that name to
the generated skill and command file. Direct command-file reads remain a
fallback when `read_skill` is unavailable.

Coder [reads MCP servers from `<coder_agent.dir>/.mcp.json`](https://coder.com/docs/coder-agents/bring-your-own-mcp-servers/).
Bootstrap preserves a repository's existing config. The bundled default is
empty because the removed template referenced unavailable `npx` and
`shell-mcp-server` executables and `SPRINTLESS_*` placeholders. Coder does not
expand variables in MCP `args`; a new server must have a real executable and
credential delivery before it is added. Coder's own [lifecycle hooks](https://coder.com/docs/admin/setup/chat-lifecycle-hooks)
are a deployment webhook, not workspace shell-script discovery.

For a fresh workspace of each role and backend, record the pinned image digest,
template revision, Coder Agent version, and runtime `.version`, then:

1. Inspect the artifact and workspace paths above. Confirm Nexus completed its
   checkout before checking its workspace files. Check that a repository-owned
   `.mcp.json` was preserved.
2. Attach a new Coder chat after readiness. Check its context inventory for
   `AGENTS.md` and every expected role plus shared skill; call `read_skill` on
   one of each. File presence alone is not a pass.
3. Check that each role and shared command alias appears as a workspace skill
   in the Coder `/` menu and can be loaded with `read_skill`. Invoke one of
   each, then confirm it reads and performs the installed command document and
   loads any linked skills. Send a legacy controller directive and confirm the
   agent can follow the Markdown file directly when skill loading is unavailable.
   Refresh the chat context after installing new assets into an existing chat.
4. Inspect the Coder tool list. The empty default should contribute no MCP
   tools. For a workspace with configured servers, test one harmless tool call.
5. Verify Coder's deployment webhook configuration and a harmless lifecycle
   event through the hook consumer's sanitized logs.

Store sanitized output, workspace ID, revisions, and date with the release
validation record. Never copy token-bearing MCP configuration into the record.

## Linked gaps

- [#34](https://github.com/The-AgenticFlow/workspace-runtime/issues/34): command aliases are packaged as native Coder skills; live invocation remains to be checked under #49.
- [#35](https://github.com/The-AgenticFlow/workspace-runtime/issues/35): verify Coder lifecycle webhook and add only MCP servers that can actually start in the workspace.
- [#49](https://github.com/The-AgenticFlow/workspace-runtime/issues/49): capture live Coder discovery evidence for all five roles, including Nexus after controller checkout.
- [#30](https://github.com/The-AgenticFlow/workspace-runtime/issues/30) and [OpenFlows #625](https://github.com/The-AgenticFlow/openflows/issues/625): finish live startup and rollback evidence for the runtime/Provisioner writer contract.
