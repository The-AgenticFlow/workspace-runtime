# Authorize, attempt and confirm a merge

Apply [evidence.md](evidence.md) and [reporting.md](reporting.md). Keep source,
infra and deployment changes outside a merge task unless specifically assigned.

## Before an attempt

Confirm the actual recorded repository/PR/head/base and owner workflow, complete
current CI/review/policy evidence, and the scoped controller merge capability.
For a managed implementation ticket, revalidate submit for that exact head, the
approved Sentinel PR verdict, authorized human approval and cleared delivery.
Use actual supported reconciliation of GitHub approvals into lifecycle state;
Vessel must not manufacture Sentinel/human decisions or edit store keys.

Read prior merge-attempt/pending state before another write. A merge_pending
reservation or uncertain previous attempt requires reconciliation, even if the
latest PR read says unmerged. That read alone cannot prove an in-flight request
will not complete. Stop duplicate attempts until the controller/operator establishes
an authoritative resolution. Recheck head and gates immediately before mutation.

Use the controller's authorized merge path and configured method with the expected
candidate SHA. The existing GitHub request has this shape, only if the actual
interface supports it:

```text
PUT /repos/{owner}/{repo}/pulls/{pr}/merge
```

```json
{"sha":"<actual-reviewed-head>","merge_method":"<configured-allowed-method>","commit_title":"<actual-reviewed-title>"}
```

This illustrates the request payload, not a ready-to-run command or a reason to
install gh/MCP, choose a new merge method, bypass a queue or perform manual writes
outside the controller's lifecycle reservation. A head mismatch or rejected policy
means refresh/reassess, not force push, protection changes or a blind repeat.

## Interpret the outcome

| Actual observation | Next action |
| --- | --- |
| Remote confirms merged with actual nonempty merge commit SHA for the same repository/PR | Record the remote fact, then confirm controller reconciliation/completion and pending cleanup separately. Do not merge again. |
| Explicit rejection, with no earlier uncertain attempt | Read the actual reason/current gates. Route conflict/review/policy/access correction; no generic retry loop. A 405 alone does not prove a code conflict. |
| Timeout, transport error, 5xx, malformed response or merged response missing its SHA | Outcome unknown/incomplete. Keep the controller's reservation, read actual PR merged flag/merge commit SHA and attempt state; do not retry or report failure/success by assumption. |
| Earlier uncertain attempt, followed by an unmerged read or later 409/405 | Earlier outcome remains unresolved. A later rejected attempt is not proof the earlier one could not merge; reconcile with controller/operator. |
| PR closed but merged false | Not a confirmed merge. Preserve actual state and owner question; do not close the ticket/recycle a worker as merged. |
| GitHub merged but lifecycle/notification/issue cleanup failed | Remote merge is complete, later effects pending. Reconcile those through the controller; do not issue another merge. |

Use authoritative remote evidence, not local HEAD, a message saying merged, branch
deletion or the presence of a report. The candidate head and merge commit SHA may
differ after squash/merge; preserve both. Do not infer the merge SHA from the old
head. Any required deployment still needs independent rollout evidence.

The controller owns confirmed merge recording, ticket events, issue closure and
worker cleanup. `openflows-harness merge done` is intentionally not a manual path;
local STATUS.json or a generic status set cannot replace the controller. Confirm
which follow-up effects occurred; report the remaining owner without duplicating
notifications, deleting unrelated worktrees or declaring deployment success.
