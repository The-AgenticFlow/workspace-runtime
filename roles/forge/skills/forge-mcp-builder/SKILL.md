---
name: forge-mcp-builder
description: Comprehensive guide for developing and extending Model Context Protocol (MCP) servers.
---

# FORGE MCP Builder Skill

Use this skill for an explicitly requested MCP implementation or integration.
Before choosing tools, load `workspace/shared-tool-capabilities` (or read
`.agents/skills/shared-tool-capabilities/SKILL.md`) and apply its Forge reference
and qualification procedure. No server or SDK is installed merely by this skill.

## High-Level Workflow

### Phase 1: Research and Planning

- Understand the external system or data source you are integrating.
- Define the necessary tools and resources.
- Choose the appropriate language/SDK (Rust, Python, Node.js).

### Phase 2: Implementation

- Implement the core protocol (Tools, Resources, Prompts).
- Follow the official [MCP Specification](https://modelcontextprotocol.io/).
- Ensure robust error handling and type safety.

### Phase 3: Review and Test

- Verify the transports supported by the project-pinned SDK/protocol and consuming environment; do not infer compatibility from a generic transport name.
- Test tool execution and resource retrieval.
- Check for protocol compliance.

### Phase 4: Integration

- Create evaluations and documentation.
- Configure only the intended consumer after representative scoped read/write and denial checks pass in that environment.
- For workspace MCP integration, write or update `.mcp.json` at the repository/workspace root, the default discovery location. Read the existing file first and merge only the intended server entry; preserve unrelated servers and settings. Do not write the config under a skill directory or overwrite project configuration.
- Never add credentials to `.mcp.json` or assume `npx` is present; use the approved credential mechanism and actual executable/transport.

## Documentation Reference

Consult the official SDK documentation for the language you choose. Prioritize security and minimal permission sets when exposing system capabilities via tools.
