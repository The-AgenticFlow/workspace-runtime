# Investigate and plan the actual change

Owner: OpenFlows maintainers (Forge/runtime). Caller: forge-planning and `/plan`.
Operational interface and gates: [delivery-contract.md](../../forge-coding/references/delivery-contract.md).
Reviewed 2026-12-10; refresh when assignment, planning paths, project/tooling or
review contracts change.

## Investigation

Read current status/dispatch and the actual working branch/dirty files. On resume,
also read the stored plan and exact feedback/revision/round. Distinguish the target
base from the assigned implementation branch. A missing branch, protected base,
detached head or conflicting local changes requires a scoped resolution before
implementation; do not derive a new ticket/branch from guesses.

Read repository instructions, entry points, dependency manifests, setup scripts,
tests and relevant CI jobs. Search for the actual call/data path and inspect a
comparable implementation. Read only the source needed to ground requirements,
scope and checks; do not print secrets or unrelated tenant data. Record missing
evidence explicitly. A denied read probe is a policy diagnostic, not permission to
delegate or disguise the same operation.

Determine acceptance behavior, affected boundaries, existing tests and project
commands before writing an approach. Check consumers/contracts when relevant;
changing a response/schema or persisted format needs its corresponding callers
and compatibility evidence, not a local-only assumption.

## Plan artifact

Use the supplied current-chat plan path and include:

```text
Outcome / source assignment and acceptance criteria:
Current repository findings: concrete files, data flow, existing behavior/tests
Approved scope / excluded unrelated changes:
Approach and affected boundaries / dependencies:
Segments: deliverable, files, prerequisites, meaningful check, exit condition
Verification mapping: criterion -> actual command/inspection -> expected evidence
Setup and executor needs / deployment target if applicable:
Risks, missing inputs, one owner and precise question per external prerequisite:
```

Choose cohesive, testable segments rather than a fixed file-count formula. Separate
investigation facts, hypotheses and decisions needing approval. A changed requirement
needs an updated plan/approval rather than being quietly added during rework.

## Examples and boundaries

Unfamiliar Python CLI: source shows `reader.py` returning records, `cli.py` mapping
errors to exit codes, `scripts/test.sh` invoking a checkout-local interpreter and
CI supplying setup separately. Plan the parser/CLI/test/docs change, invalid-input
checks and a clean-checkout setup reproduction. Do not prescribe Cargo/npm or
claim `python3 -m unittest` is the repository command without inspecting its scripts.

Dependency setup missing during planning: identify the declared setup and current
capability read-only. Plan a reproducible repair in building; do not install or run
the build before approval. Missing private registry access is an external question,
while a local virtual environment/tool is normally repairable setup.

Deployment request without a target: inspect existing deployment files read-only,
record the missing service/environment/exposure/authorization and ask for that
specific input. Do not create cloud resources or switch deployment products to
discover an intended target. Apply the deployment reference when one is supplied.

Submit the plan using the delivery contract, preserve the stored revision/round,
then wait for the workflow notification. Recheck live state on resume; an old
approval message is not authority to start editing a newer blocked/rejected plan.
