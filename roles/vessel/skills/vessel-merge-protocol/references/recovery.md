# Hold and route repair without inventing progress

Use the current candidate and owner workflow from [evidence.md](evidence.md).
Record the observation, attempted read/action, sanitized diagnostic, next owner
and exact refresh/unblock condition in [reporting.md](reporting.md).

- Failed current-head checks: obtain actual failed names, conclusions, attempt IDs,
  annotations/logs and relevant setup. A reported assertion failure differs from a
  tool/import that never started tests. Route code/setup diagnostics to existing
  Forge through the controller's supported `/ci_fix` path. Do not reinstall tools
  in another worker or set blocked merely because repair is needed.
- Missing applicable CI results/setup or unreadable required policy: leave merge pending. Identify
  required setup, source completeness or access and ask Nexus/operator for it.
  Missing checks are not failed assertions and are not successful checks.
- Pending checks: use the configured controller interval, deadline and attempt cap.
  Refresh on the next controller pass/notification. Stop at the bound with current
  evidence and next owner; do not poll in chat forever or claim timeout is green.
- Flaky/retried checks: preserve relevant failed and passed attempts at the same
  head, distinguish an obsolete cancelled duplicate from a genuine intermittent
  acceptance failure using actual evidence. Request diagnosis/fix for an unexplained
  consequential flake; do not rerun until green or weaken assertions/required policy.
- Changed head: discard old readiness and rebind to remote/current lifecycle. The
  owner controller routes permitted building rework, Sentinel independently tests
  and reviews the new candidate, and Vessel reads current-head gates again. Do not
  retarget an old approval or use the same run ID as evidence for a new commit.
- Conflicts/required review changes: route `/address_review` through the current
  controller into the existing Forge assignment, with PR/head and actual conflicts
  or current file/line feedback. Do not fabricate a successful dispatch if the chat
  or transport is missing. Preserve a report and request the supported owner path.
- Branch behind base without text conflicts: a protected-policy update requirement
  is distinct from a failed mergeability computation. Only use an update operation
  explicitly supported/authorized by that owner workflow. It changes the candidate:
  require fresh checks and reviews as policy demands. No mass rebase, force push,
  local unrelated-history merge or edits in another worker's checkout.
- Unknown merge outcome: use [merge.md](merge.md). A confirmed merge is reconciled,
  never retried; an uncertain pending attempt is not automatically cancelled.
- External prerequisite: name the missing service, credential, policy or owner
  decision and an answerable question. Do not print secrets, change role/tenant,
  edit store state or substitute another tool to bypass a policy denial.

Rework delivery and its acknowledgement are separate. Preserve ticket/PR/branch
identity and known retry/dispatch evidence, so reruns do not send duplicate work
or provision a replacement worker. Respect the controller's retry cap and human
escalation state; do not reset attempts/capacity. A local marker file is not proof
that the controller received a directive or that lifecycle state changed.

These instructions do not add new VesselOutcome/action names. Use the actual
exposed controller contract; when it is unavailable, return a useful report/draft
and state that no routing/state mutation was confirmed. Do not classify every CI
or merge problem as a deployed/failed-deployment event.
