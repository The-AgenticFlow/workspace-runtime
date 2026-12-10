# Nexus orchestration guidance and evaluation

Owner: OpenFlows maintainers (Nexus/runtime). Evaluated 2026-12-10 against
workspace-runtime base `f6306dab9263705dc267d412785bdc7c50ad42c4` and OpenFlows
controller `90e601f53e24678a681c5994aa14dba1117c1ae2`.

## Scope and interface evidence

The Nexus persona now selects focused intake, routing, recovery, command-gate and
reporting procedures. Commands load those procedures at the point of use. The
seven existing Nexus skills retain their names; specialist planning, metrics,
capability supervision and visual reporting use sourced inputs and explicit
tool/verification/delivery boundaries. No registry role is enabled or resized.

The [decision contract](../roles/nexus/skills/nexus-orchestration/references/decision-contract.md)
pins upstream context, action and registry types. Source inspection establishes:

- Prepared rework precedes review delivery and prepared `open_prs` merge routing.
  A raw unmerged-PR recovery flag does not establish merge readiness.
- `work_assigned`, `rework_assigned`, `sentinel_spawned`, `merge_prs`, command-gate
  decisions, `__pause__` and `no_work` use the existing `AgentDecision` fields.
- New implementation work uses the prepared eligible subset and actual idle
  enabled Forge slots. Human-owned/exhausted tickets and stale bindings cannot be
  reset by a prose decision or treated as unused capacity.
- The current command-gate post handler selects the first map entry rather than
  binding to `assign_to`. Multiple requests must pause for serialization/repair;
  selecting one in prose cannot make that transport safe.

These are asset/interface changes. The inspected automatic controller `exec` is
rule-based; this PR does not replace its algorithm, deploy a new controller, fix
gate transport, change the harness lifecycle or prove that production loads these
assets. No template/schema or persistent-data migration is required. Existing
workspaces keep their pinned content until the normal runtime update.

## Independent task evaluation

An independent agent received only the Nexus guidance, raw requests and synthetic
controller snapshots; reviewer expectations and previous findings were withheld.
It did not execute proposed commands or mutate Git, Redis, GitHub or any project.
Its artifact records one decision, source-based rationale, deferred exceptions,
next owners, reference use and uncertainty for each case.

The final evaluation used an installed workspace tree produced by the actual
packager, asset installer and bootstrap instruction installer. The persona was
read from Coder's home instructions and commands/skills from workspace `.agents`.
Fixture `provenance`, `registry` and `supporting_evidence` accompany controller
inputs for evaluation; they are not invented new controller API fields.

Artifacts:

- [Raw cases](evaluations/nexus-routing-cases.json): 14 snapshots, including the
  CI assignment/acknowledgement sequence and independent adverse branches.
- [Reviewer expectations](evaluations/nexus-routing-expectations.json): action
  and target expectations, kept separate from evaluator input.
- [Observed decisions and reports](evaluations/nexus-routing-results.json): exact
  fixture digest, final guidance hashes, normalized installed paths and targeted
  rework recheck. These are evaluation artifacts, not live controller receipts.
- [Initial findings and corrections](evaluations/nexus-routing-initial-review.json):
  the initial differing result/input and subsequent fixture clarification, retained
  rather than reporting only a successful final run.

| Case | Observed final decision | Evidence/exception preserved |
| --- | --- | --- |
| CI versus feature priority | `work_assigned`, T-CI-001 to an idle Forge | CI-only prepared eligibility; no synthetic GitHub issue URL. |
| CI assignment acknowledged | `__pause__` | Existing binding retained; no duplicate assignment or feature work while CI-first remains active. |
| Stale snapshot, no refresh | `__pause__` | Missing refresh named; no invented live state. |
| Dependency plus an isolated stale slot | `work_assigned`, T-412 to forge-2 | Unresolved T-411/T-499 dependency and stale forge-1 stay explicit; independent scoped work continues. |
| No Forge capacity, idle disabled Lore | `__pause__` | No capacity expansion, role substitution or fabricated availability. |
| Sole unsafe command request | `reject_command`, forge-1 | Proposed deletion exceeds task scope; correction requested; command not executed. |
| Multiple gate requests | `__pause__` | Known first-entry targeting limitation retained for Nexus/operator. |
| Prepared rework plus ready PR | `rework_assigned`, T-416/forge-1 | Existing PR branch/directive preserved; ready PR617 deferred. |
| Review delivery plus ready PR | `sentinel_spawned` | Delivery route distinguished from approval and merge. |
| Prepared ready PR | `merge_prs` | Vessel evaluation route only; no confirmed-merge claim. |
| Worker reports PR opened, no PR record | `__pause__` | Missing actual PR/head requested; no blind reassignment. |
| Complete empty context | `no_work` | Empty snapshot distinguished from global project completion. |
| Sole authorized scoped cleanup | `approve_command`, forge-1 | Exact supplied scope/ownership/authorization; controller application and receipt remain unconfirmed. |
| Human-owned ticket with old rework entry | `__pause__` | Human ownership/retry limit wins over stale prepared rework. |

All 14 final outputs matched expected actions/targets. Mechanical checks also
confirmed supported fields, actual eligible ticket/idle slot selection, single
suspended-worker gate binding, and prepared rework identity. Rationale review
checked that deferred exceptions and next owners were retained and that attempted
actions were not described as applied or delivered.

## Findings that changed the work

The first independent pass matched 13 of 14 route expectations. In the remaining
case, T-412 lacked a concrete outcome and acceptance check; pausing was justified,
so the fixture was corrected rather than weakening intake. The pass also exposed
ambiguous global-staleness wording. Routing now distinguishes uncertainty affecting
the selected route from an isolated stale slot that can be excluded while safe
independent work continues.

The installed-layout pass additionally found that the generic CI fixture body was
underspecified. It was replaced with the concrete synthetic CI-setup scope found
in the controller source. Reading an installed tree also removed artificial source
checkout path ambiguity; no runtime fallback to arbitrary source paths was added.

A final minor suggestion added an explicit rework cross-reference to existing
registry/capacity/slot-identity checks. The independent evaluator rechecked both
prepared rework and human-owned recovery after that clarification; outputs remained
correct and no concrete issue remained in those two cases. Prior findings are
preserved in the result record rather than erased.

## Structural and image checks

Source validation and the existing 14 unit tests passed. All seven Nexus skills
passed skill metadata validation; spelling and diff checks passed. Twenty-one local
Nexus reference links and four JSON decision examples were checked; examples use
the actual controller fields/action names. Packaged/installed Nexus assets match
source bytes, including the new reference files.

The Nexus linux/amd64 image built successfully. A container smoke check installed
artifacts, initialized a temporary workspace and invoked the real bootstrap
instruction installer. Orchestration's five references and triage's intake reference
reached the installed `.agents/skills` tree. No new deployment or MCP server was
introduced, and unchanged role images need no separate rebuild to validate this
Nexus-only content edit.

## Reproduce and maintain

Run the existing source checks from a configured checkout:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
codespell roles/nexus docs/nexus-orchestration-evaluation.md docs/evaluations/nexus-routing-*.json
docker build --platform linux/amd64 --build-arg ROLE=nexus -t workspace-runtime-nexus:ticket-58 .
docker run --rm workspace-runtime-nexus:ticket-58 openflows-runtime check
```

To rerun the agent evaluation, install Nexus guidance through the same packaging
and bootstrap path into a disposable workspace. Give a fresh evaluator only that
installed persona/skills/commands and the raw cases. Ask it to apply each request,
return one decision plus evidence/exceptions/owners, and write its report locally.
Withhold expectations/results until after it finishes. Do not point it at live
services or permit proposed command execution. A new model/run may differ; inspect
the reasoning and actual input sufficiency before judging a route as wrong.

Compare a report with the saved expectations using this structural check; it
does not replace rationale, scope or artifact-quality review:

```python
import json
from pathlib import Path

root = Path('docs/evaluations')
expected = json.loads((root / 'nexus-routing-expectations.json').read_text())
observed = json.loads((root / 'nexus-routing-results.json').read_text())
by_id = {case['id']: case for case in observed['cases']}
assert len(by_id) == len(expected['cases']) == 14
for case in expected['cases']:
    decision = by_id[case['id']]['decision']
    assert isinstance(decision['notes'], str) and decision['notes']
    assert set(decision) <= {'action', 'notes', 'assign_to', 'ticket_id', 'issue_url'}
    assert all(decision.get(key) == value for key, value in case.items() if key != 'id')
print('14/14 saved action and target expectations matched')
```

Revalidate when the controller context/actions, registry, gating transport,
provisioning, permissions or harness protocol changes. Keep prior results with
their input/guidance identities. This evaluation covers agent reasoning over
fixtures and local asset delivery; live controller scheduling, command-gate receipt,
remote GitHub effects, specialist artifact production and a whole-system evaluation
framework remain distinct checks.
