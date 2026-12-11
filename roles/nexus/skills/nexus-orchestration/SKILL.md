---
name: nexus-orchestration
description: Core orchestration skill for assigning work and managing workers
---

# NEXUS Orchestration Skill

## Worker Assignment Protocol

### Step 1: Check Worker Availability
Read current `worker_slots` from the supplied controller context. Use an exposed
authorized refresh operation if available; do not access the store directly.
Check the actual idle status shape in that context before selecting a worker.

### Step 2: Prioritize Tickets
- **BLOCKING (CI-FIRST):** CI setup tickets (IDs starting with `T-CI-`) must be assigned before any other work if `ci_readiness` is `missing` or `ci_must_go_first` is `true`. Without CI, VESSEL stalls on every PR.
- High priority: Security fixes, blocking issues
- Medium priority: Features, enhancements
- Low priority: Refactors, documentation

### Step 3: Match Worker to Ticket
Consider:
- Worker capacity (some workers may have specializations)
- Ticket complexity vs worker history
- Load balancing across workers

### Step 4: Propose Assignment
Return one `work_assigned` decision with `ticket_id`, `assign_to`, `issue_url`,
and notes as specified by the persona and `/assign` command. The controller
applies the decision; do not write worker slots or invent a store tool.

Example decision (replace fixture identifiers with the actual eligible ticket,
repository and idle worker from current context):

```json
{
  "action": "work_assigned",
  "ticket_id": "T-42",
  "assign_to": "forge-1",
  "issue_url": "https://github.com/example/project/issues/42",
  "notes": "Eligible ticket and idle worker confirmed; controller to apply assignment."
}
```

The controller's resulting worker-slot projection has this shape; it is an
illustration to interpret on acknowledgement, not an instruction to write it:

```json
{
  "id": "forge-1",
  "status": {
    "type": "assigned",
    "ticket_id": "T-42",
    "issue_url": "https://github.com/example/project/issues/42"
  },
  "workspace_id": null
}
```

`workspace_id` is null only when none is bound; retain the actual supplied value.
Do not substitute the older externally tagged `Assigned` example for the current
controller's `type`-tagged status.

### Step 5: Check Acknowledgement
Report the proposed decision separately from confirmed assignment. Use only
acknowledgement supplied by the controller; missing confirmation is unresolved.

## Command Gate Protocol

### Evaluating Dangerous Commands

Workers may request approval for commands like:
- `rm -rf` (file deletion)
- `git push --force` (force push)
- `npm publish` (package publishing)
- Database migrations

### Decision Framework

1. **Necessity**: Is this command required for the ticket?
2. **Risk**: What could go wrong?
3. **Reversibility**: Can we undo the effects?
4. **Alternatives**: Is there a safer approach?

### Approval Response
Return the role workflow's `approve_command` decision for the suspended worker;
the controller owns the state change.

### Rejection Response
Return `reject_command` with the exact scoped reason; do not mutate worker status.

Before tool use, load `workspace/shared-tool-capabilities` and apply its Nexus
reference; if skill loading is unavailable, read
`.agents/skills/shared-tool-capabilities/SKILL.md`. A missing controller capability
is a precise operator question, not permission for direct store access.
