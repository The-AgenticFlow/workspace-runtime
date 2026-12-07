# Role asset discovery contract (inventory v1)

This inventory describes the `workspace-runtime` 1.0.0 source layout at commit
`9edbc8a`, runtime bootstrap API 1, and the OpenFlows templates at commit
`c3ab10f6`, inspected on 2026-12-07. A release is pinned by its manifest
image digest; the version string alone does not identify the bytes in a running
workspace. Recheck this
contract when the image, template, Coder Agent version, or fallback CLI changes.

**Evidence levels:** *packaged* means source bytes are present in a role image;
*installed* means `openflows-runtime install` copied them to artifacts;
*workspace* means bootstrap or Provisioner wrote the consumer path;
*native* means the engine documents or demonstrably reports discovery. The CI
image checks establish packaged and installed only. No live Coder chat or CLI
fallback session was available for this audit, so the final live checks below
remain open. File existence must never be reported as native discovery.

## Delivery chain

`roles/<role>/` plus `shared/` → `scripts/package_role.py` →
`/opt/openflows/orchestration/` in the role image → `openflows-runtime install` →
`/home/coder/.openflows/artifacts/` → OpenFlows
`runtime/lib/bootstrap.sh` → `/home/coder/workspace/` for worker roles.
The installed artifact directory is storage, not a Coder scan root. Hosted
workers require the pinned image; older or local paths may instead fetch the
Manager bundle or use `openflows-harness artifacts install`. They need the same
consumer checks separately. Docker and Kubernetes templates set `coder_agent.dir`
to `/home/coder/workspace`.

| Asset | Source | Image path | Artifact path | Worker workspace path and consumer | Discovery status |
| --- | --- | --- | --- | --- | --- |
| Persona | `roles/<role>/agent.md` | `agent/agents/<role>.agent.md` | `orchestration/agent/agents/<role>.agent.md` | `AGENTS.md` and `<role>.agent.md`; Coder Agent reads the former from `coder_agent.dir` | Native path documented; live snapshot unverified. The second file is a reference copy. |
| Skills | `shared/skills/*` and `roles/<role>/skills/*` | `plugin/skills/<name>/` | same relative path | `.agents/skills/<name>/SKILL.md`; Coder Agent scans this container | Native path documented; live inventory unverified. Front matter and directory names are validated by #31/#32. |
| Commands | `shared/commands/*.md` and `roles/<role>/commands/*.md` | `plugin/commands/*.md` | same relative path | `.agents/commands/*.md`; agent can read by explicit path | No native Coder command discovery established. Explicit persona/skill references cover only some commands. See #34. |
| Hooks | `roles/<role>/hooks/*.sh` | `plugin/hooks/<role>/*.sh` | same relative path | If `OF_ROLE_HOOKS=true`, `~/.openflows/hooks/*.sh` and `~/.claude/settings.json`; Claude Code CLI reads settings | Coder Agent does not execute these Claude hooks. Only Forge templates set the flag. CLI execution remains unverified. See #35. |
| MCP | `shared/config/mcp.json.template` | `plugin/mcp/mcp.json.template` | same relative path | No bootstrap copy to workspace `.mcp.json`; Coder Agent requires `.mcp.json` at `coder_agent.dir` | Template presence only. Provisioner can write `.mcp.json` from registry data on a separate path; its invocation and resulting tools need a live check. See #35. |
| Standards | `shared/standards/*.md` and `roles/<role>/standards/*.md` | `agent/standards/*.md` | `orchestration/agent/standards/*.md` | `CODING.md`, `SECURITY.md`, `REVIEW.md` at workspace root when present | Readable by explicit path; not an automatically loaded instruction file. |

Paths in the image column are relative to `/opt/openflows/orchestration/`;
paths in the artifact column are relative to `$HOME/.openflows/artifacts/`.
`of_install_role_instructions` writes the workspace files **after** checkout.
The artifact `.version` identifies its source release, but the installer does
not copy it to artifacts; record the image digest and `/opt/openflows/orchestration/.version`
when investigating a live workspace.

## Per-role inventory and consumers

Counts below are source asset counts at the pinned commit. Each role image
contains its own assets plus the shared assets (2 skills, 2 commands, 1 MCP
template and 1 security standard). The path and discovery method for each type
are defined in the table above.

| Role | Persona | Role skills | Role commands | Role hooks | Consumer and delivery exception |
| --- | --- | ---: | ---: | ---: | --- |
| Forge | `roles/forge/agent.md` | 9 | 4 | 8 | Coder workspace persona/skills; Forge Docker and Kubernetes templates enable Claude hook settings. |
| Sentinel | `roles/sentinel/agent.md` | 6 | 1 | 6 | Coder workspace persona/skills; hook scripts stay in artifacts unless another writer registers them. |
| Vessel | `roles/vessel/agent.md` | 6 | 2 | 2 | Coder workspace persona/skills; same hook limitation. |
| Lore | `roles/lore/agent.md` | 9 | 2 | 1 | Coder workspace persona/skills when Lore is enabled; same hook limitation. |
| Nexus | `roles/nexus/agent.md` | 7 | 3 | 2 | Controller bootstrap installs artifacts but does **not** call `of_install_role_instructions` or `of_install_role_hooks`; no Coder-native persona/skill/command delivery is established for Nexus. |

Nexus also packages `roles/nexus/registry.json` as `agent/registry.json`. This
is orchestration metadata, not a Coder discovery file. The older OpenFlows
`Provisioner` has another writer for worker persona, skills, commands, hooks,
and `.mcp.json` from its registry. Its code proves a possible path, not that it
runs in the pinned hosted startup. Source ownership and overlap belong to the
parent epic #30 and [OpenFlows #510](https://github.com/The-AgenticFlow/openflows/issues/510).

## Engine contract and live verification

Coder Agent [scans the workspace root and specific skill containers](https://coder.com/docs/coder-agents/extending-agents/),
including `.agents/skills`, and loads MCP servers only from a root `.mcp.json`.
Its chat pins a context snapshot; refresh context after bootstrap or a change
before checking the chat. The Coder documentation does not identify
`.agents/commands` or `~/.claude/settings.json` as Coder discovery inputs.
The skill copy is correctly placed for Coder because the templates set
`coder_agent.dir=/home/coder/workspace` and bootstrap installs each skill at
`/home/coder/workspace/.agents/skills/<name>/SKILL.md`. Coder scans only
immediate skill directories there; the artifact `plugin/skills` path alone
would not be discovered. A Coder chat uses its pinned context snapshot, so
inspect or refresh that snapshot when testing a new install.

Coder's [chat lifecycle hooks](https://coder.com/docs/admin/setup/chat-lifecycle-hooks)
are a deployment webhook integration, not shell scripts discovered in a
workspace directory. The packaged scripts and Forge's `~/.claude/settings.json`
target a Claude Code CLI fallback. Coder's native agent will not register
those scripts merely because they are mounted.

The shared MCP template needs more than relocation. [Coder requires a root
`.mcp.json`](https://coder.com/docs/coder-agents/bring-your-own-mcp-servers/)
under `coder_agent.dir`, but bootstrap only leaves `mcp.json.template` in
artifacts. The template invokes `npx` and `shell-mcp-server`; the runtime image
does not ship Node/npm or those servers. Its `${SPRINTLESS_WORKTREE}` argument
would remain literal because Coder expands variables only in MCP `env` values,
not `args`. The token mapping also requires a checked runtime credential path.
Provisioning a valid workspace config and working server executables is
therefore required before any MCP tools can appear in Coder.
Claude Code [reads user settings](https://code.claude.com/docs/en/settings)
from `~/.claude/settings.json`, including hook mappings. For a CLI fallback,
record the actual executable and version first, then test
its own documented instruction, skill, command, hook, and MCP paths. The image
does not ship `claude`, `codex`, Node, or npm; fallback availability depends on
the template/environment. A Claude settings file alone cannot establish that a
fallback CLI launched or executed any hook.

In one fresh workspace **per role and backend** (Docker and Kubernetes), record
the pinned image digest, Coder Agent version, template revision, and runtime
`.version`; then:

1. Check the five artifact paths above, `AGENTS.md`, `.agents/skills`,
   `.agents/commands`, `~/.claude/settings.json`, and workspace `.mcp.json`.
   Record absent paths as absent, especially for Nexus.
2. Attach a new Coder chat after readiness. Inspect its context inventory for
   the role persona and every expected role plus shared skill. Use `read_skill`
   on one role skill and one shared skill. Do not infer this from `ls`.
3. Ask the chat to read one role command and one shared command by path. Check
   whether either appears as a native action; record the two outcomes separately.
4. Inspect the chat tool list for MCP server tools and compare it with the
   workspace `.mcp.json`. Test a harmless tool call only when a server is
   configured. A template in artifacts is not sufficient evidence.
5. Trigger one harmless hook event in an actual fallback CLI session, if that
   CLI is supported, and record the hook output and settings path. For Coder
   Agent, inspect its separate server-side lifecycle hook integration instead.

Store sanitized output, workspace ID, revisions, and date with the release
validation record. Never copy token-bearing MCP configuration into the record.
The current audit establishes delivery from source through artifacts and the
documented Coder scan paths. It does not claim a successful live discovery test.

## Linked gaps

- [#34](https://github.com/The-AgenticFlow/workspace-runtime/issues/34): command documents are readable by path, but no native invocation contract is proven.
- [#35](https://github.com/The-AgenticFlow/workspace-runtime/issues/35): hook registration, CLI execution, and MCP tool delivery differ by engine; investigate the uninstantiated template and Forge-only hook flag.
- [#49](https://github.com/The-AgenticFlow/workspace-runtime/issues/49): deliver Nexus assets to its intended engine and capture live discovery evidence for all five roles.
- [#30](https://github.com/The-AgenticFlow/workspace-runtime/issues/30) and [OpenFlows #510](https://github.com/The-AgenticFlow/openflows/issues/510): reconcile bootstrap and Provisioner writers, including Nexus delivery.
- [#32](https://github.com/The-AgenticFlow/workspace-runtime/issues/32): source and image metadata validation is complete; preserve its distinction from live Coder discovery.
