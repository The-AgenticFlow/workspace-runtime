---
name: forge-mcp-builder
description: Implement or extend a requested MCP capability using project-pinned interfaces, scoped permissions and consuming-environment verification.
---

# MCP implementation

Before selecting tools, load `workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md` if skill loading is unavailable.
Apply its Forge reference and qualification procedure for the actual consumer;
these examples do not install an interface or authorize direct store writes.

Use only for the corresponding requested specialist task. Read and apply the
MCP section of [specialists.md](../forge-coding/references/specialists.md#mcp)
before choosing tools or output checks. Follow the common Forge delivery workflow;
specialist work does not grant a lifecycle approval or extra external permission.

Inspect the actual consumer need, existing tool paths and selected SDK/protocol documentation. Keep operations and auth scoped, define error/transport behavior and qualify the consumer before configuration. Implementation or an editor-only test does not establish live role availability. Do not assume a server, SDK, npx or legacy transport is installed.

If a required source, tool, permission or preview is unavailable, preserve useful
work and identify the exact missing capability, affected acceptance criterion and
next owner. Do not invent output, claim unrun checks passed or silently change the
requested format. Owner: OpenFlows maintainers (Forge/runtime); operational checks and
recovery steps are defined in the linked procedure.
