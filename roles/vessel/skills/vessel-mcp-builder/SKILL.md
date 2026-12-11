---
name: vessel-mcp-builder
description: Qualify a requested infrastructure or monitoring integration for its actual Vessel consumer, scoped permissions and recovery behavior.
---

# Requested infrastructure integration

Before selecting tools, load `workspace/shared-tool-capabilities`, or read
`.agents/skills/shared-tool-capabilities/SKILL.md` if skill loading is unavailable.
Apply its Vessel reference and qualification procedure for the actual consumer;
these examples do not install an interface or authorize direct store writes.

Use only for an assigned integration task, not ordinary CI/merge work merely because
a tool is missing. Apply the integration procedure in
[deployment.md](../vessel-merge-protocol/references/deployment.md). Discover existing
provider/project tools first; this skill is not an installed server or allowlist.

Inspect the selected SDK/protocol, actual executable/transport and consuming
environment. Keep operations, target scope and credentials constrained to the task.
Qualify meaningful read/write and denial/error recovery in an authorized isolated
or staging environment before enabling the consumer. Do not assume a generic SSE,
stdio or npx recipe is compatible or installed.

For workspace integration, update the root `.mcp.json` only when that is the actual
consumer's default; preserve unrelated entries and keep secrets out. Keep out-of-scope
application code with Forge and respect denied operations. Report the exact missing
capability and owner if qualification cannot complete; a config file is not a
successful callable integration or permission to install a different server.
