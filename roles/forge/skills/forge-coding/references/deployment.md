# Deployment tasks need an actual target

Owner: OpenFlows maintainers (Forge/runtime). Callers: planning/coding only for a
deployment requirement. Shared state/authorization boundaries:
[delivery-contract.md](delivery-contract.md). Reviewed 2026-12-10; refresh for the
selected project's deployment tool/version, target, credentials and rollout policy.
This reference installs no cloud, Docker, Kubernetes or hosting integration.

During read-only investigation identify source revision/service, existing deployment
files/runbook, target environment, available runtime/interface, exposure mechanism,
health/acceptance checks and authorized scope. Record required credentials by
capability/owner, not value. Do not print rendered secrets or provision resources
to discover what a requester intended.

Missing-target example: an issue says "deploy the app" but names no environment or
public endpoint. Preserve the actual configuration findings and ask which service,
target and exposure are required. A configuration commit does not answer that
question, and an unrelated hosting product is not an authorized substitute.

When scope and approval exist, follow the project's actual build/deploy procedure
with the selected interface and permitted credentials. Use project-pinned docs and
versioned commands, not a generic vendor command from memory. Preserve deployment
identity, candidate revision, actual operation/result and health evidence.

Verify the running requested release and meaningful health/behavior through the
authorized target. If a public URL is required, inspect that URL and record the
actual observed result; never invent a URL or infer exposure from a local port.
Failure after a partial rollout requires an outcome read and the project's authorized
recovery policy before retry/rollback. Do not claim rollback or health success from
an attempted command. Report target, observed state, diagnostic, recovery owner and
unmet criteria if access/verification is unavailable.

A deployment change remains inside the assigned implementation/review workflow;
it does not waive Sentinel, human PR review, current-head CI or Vessel ownership
of merge. An external prerequisite needs a precise unblock question; a local
toolchain failure is normally repairable setup in building.
