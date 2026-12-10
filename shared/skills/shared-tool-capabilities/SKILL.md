---
name: shared-tool-capabilities
description: Select or diagnose OpenFlows role tools, harness commands, and optional MCP integrations using verified capabilities and explicit missing-tool fallbacks.
---

# Role tool capabilities

Use this skill before choosing an interface for a role task or recovering from an
unavailable tool. A persona's permission list, an SDK method in controller source,
and a maintainer's editor tools are not proof that a workspace exposes an operation.

## Discover the actual tools

The role references are a non-exhaustive baseline, not an allowlist. Inspect the
current provider's tool inventory, configured MCP servers, template/project setup
and executable help. An operation absent from these references may still be
available through another suitable exposed interface. Use it within its actual
permissions and the role's workflow; do not bypass a denied operation by switching
tools. Report a missing capability only after checking the current environment.

## Select the role reference

Read the reference for the active role before acting:

- [Nexus](references/nexus.md): issue/context reads and controller decisions.
- [Forge](references/forge.md): repository work, project toolchain and harness writes.
- [Sentinel](references/sentinel.md): independent verification and exact-target decisions.
- [Vessel](references/vessel.md): CI/review reads and controller-owned merges.
- [Lore](references/lore.md): source-backed documentation and artifact tooling.

Resolve these links relative to this file; installed files are under
`.agents/skills/shared-tool-capabilities/references/`. A missing reference is a
delivery gap to report, not permission to invent its contents.

## Preflight and failure record

Identify the requested operation, current assignment/source, consuming environment
(controller or workspace), and required permission. Confirm the actual executable
or exposed tool schema before using it. A harmless help/read diagnostic establishes
availability, not authorization for a write. Keep the role's workflow and gates.

If a tool is absent, preserve useful work through an available permitted interface
or report: operation, environment, sanitized error, affected evidence, next owner,
and the exact missing access/setup. Fix local project setup only in the permitted
phase; external access goes to Nexus/operator. Do not fabricate success, change
role/tenant identity, use direct Redis writes, or substitute another tool to bypass
policy. Do not print tokens, credential files or raw environment dumps.

Before adding or changing an MCP/server integration, read and apply
[qualification.md](references/qualification.md). The packaged shared `.mcp.json`
is empty; a provisioned workspace may configure additional servers. Inspect the
workspace root `.mcp.json` before assuming that configuration is empty. No MCP
server, GitHub CLI, browser, Node runtime or document SDK is implicitly available. Load only the role and conditional qualification reference needed.
