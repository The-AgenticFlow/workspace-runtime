# Qualify an optional tool integration

Owner: OpenFlows maintainers (runtime and owning role); the integration PR must
identify the responsible maintainer/team and upstream source. Reviewed 2026-12-10.
Callers: shared-tool-capabilities and Forge/Vessel MCP development skills when
an integration is requested. This is a qualification procedure, not an installed
server, transport recommendation or claim of a verified integration.

1. Identify the role task and operation missing from the current permitted
   CLI/controller interface. Prefer the existing harness/Git/controller path when
   it already meets the task. A new shared server needs a demonstrated use for
   every role; otherwise keep configuration specific to its actual consumers.
2. Inspect the target project's selected SDK and protocol version, actual server
   executable/transport and consuming Coder/tool environment. Record pinned source
   versions and documentation in that integration's reference. Do not assume Node,
   `npx`, a browser, a legacy transport, or an SDK exists in these runtime images.
3. Define permitted operations, repository/tenant/path scope, and read/write
   separation. Credential delivery belongs to the approved runtime/broker/secret
   mechanism; never embed tokens in role assets or `.mcp.json`. A role environment
   string is routing identity, not a security boundary or substitute for server
   authorization. Do not expose a Docker socket or store administrator credential
   just to make a tool work.
4. In a disposable or approved staging target, exercise a representative read and
   scoped write from the actual consuming role environment. Confirm output and
   persisted effect, role/scope denial, authentication failure, missing executable,
   and a safe uncertain-write recovery. Inspect the exposed tool schema rather
   than guessing names/arguments. Redact secrets from evidence.
5. Record environment/image/template, server/CLI/SDK versions, operation/argv,
   expected and observed results, scope/permissions, cleanup and rerun steps.
   Separate source inspection, image tests and live controller/Coder evidence.
   A configuration file, help output or host-only editor test does not certify
   role availability. Failed checks remain gaps; do not silently enable the server.
6. Only after qualification, write or update the workspace root `.mcp.json`, the
   default MCP discovery location, through the authorized provisioning path. Read
   and merge the intended server entry; preserve unrelated servers/project config,
   and add the point-of-use reference with diagnostics and missing-tool fallback.
   Keep `shared/config/.mcp.json` minimal unless the shared use is proven.

Report a missing capability as: role/environment, required operation, actual
diagnostic, affected task/evidence, permitted fallback, and specific setup/access
owner. Retry only a transient failure after checking current outcome/state; an
unchanged authentication or policy error requires correction, not another server.

Revalidate on SDK/protocol, executable/transport, image/template, credential scope
or server-policy changes. The capability owner maintains both evidence and caller
instructions; remove or downgrade an availability claim when its evidence expires.
