# Separately assigned deployment and integration work

A merge task grants no deployment, rollback, infrastructure or new MCP permission.
Only apply this procedure when the assignment supplies an actual target and scope.
Read its existing runbook, source/artifact identity, allowed operation, credentials
by capability/owner (never values), acceptance/health criteria and recovery policy.
Missing essentials require a specific owner question, not invented infrastructure.

For an authorized rollout, establish current environment/deployment state and any
prior pending operation before a write. Follow the project's actual command/tool
schema and staging/production gates. Record deployment ID, target, artifact digest
or commit and real operation result. A successful build, merge, provider request
acknowledgement or existing URL alone is not evidence that this version is serving.

Verify health and user-relevant acceptance for the actual deployment/version using
permitted endpoints, logs and browser checks when needed. A failed check, missing
renderer/browser, timeout or unobservable endpoint leaves a precise gap. Use safe
fixtures; no real purchases, notifications or unrelated production mutations as a
smoke test. Do not infer live state from a screenshot of another version.

After a partial deployment/timeout, inspect provider/deployment/version and health
state through supported reads before retrying. A reachable old version is not a
confirmed failure or success of the new operation. Keep unknown operations visible
and avoid duplicate releases. Report the next action/owner and remaining risk.

Rollback requires the actual approved runbook/authority, known rollback target and
compatibility, including data/schema/irreversible effects. Do not automatically
roll back any failed health observation or apply an unspecified previous version.
When rollback is authorized and performed, verify its actual result and serving
version separately; a rollback request is not confirmed recovery. Otherwise escalate
the diagnostic and preserve the current state without inventing authorization.

For a requested integration change, discover the actual available SDK/transport
and consumer; scope operations/credentials, test in an authorized disposable/staging
environment and preserve unrelated project configuration. Workspace MCP integration
uses the root `.mcp.json` when applicable; merge only the intended server entry,
keep secrets out and verify the consuming environment. A source method or config
file alone is not a callable tool. Do not implement app code or bypass permission
limits; route out-of-scope code work to Forge through the actual owner workflow.

For requested PDF or visual reports, use available rendering/inspection tools and
source-backed metrics. A file or signature label is not tamper-proof evidence.
Keep unrendered/unverified output explicit and publish only to an authorized
requested destination. Preserve useful report text if the requested renderer or
delivery interface is unavailable, with the exact remaining owner/capability.
