---
name: vessel-mcp-builder
description: Qualify a requested infrastructure tool integration without assuming a deployment MCP environment exists.
---

# Infrastructure tool integration

Use this skill only for a requested integration or missing infrastructure
visibility that the task authorizes addressing. Load
`workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md`, and apply its Vessel reference
and qualification procedure before proposing a server or configuration change.

Identify the required operation and existing controller interface first. A Docker,
Kubernetes or Terraform CLI name is not an installed tool or granted cloud scope.
Select a project-pinned implementation only if it adds a necessary capability;
route implementation to Forge when that is the role workflow's owner.

Record the consuming environment, executable/transport/version, credential delivery,
permitted target and scoped operations. Verify representative read/write and denied
scope behavior in the intended staging consumer before enabling configuration.
Preserve least privilege and an explicit unavailable-tool recovery path; never put
tokens in assets, imply an untested server is present, or use another interface to
bypass policy. This runtime ships no deployment MCP server by default.
