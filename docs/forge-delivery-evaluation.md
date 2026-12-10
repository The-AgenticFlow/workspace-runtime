# Forge delivery evaluation

Owner: OpenFlows maintainers (Forge/runtime). Evaluated 2026-12-10.
Recheck when Forge procedures, command discovery, mounted harness lifecycle or
verification executor changes. This is task evidence, not a new lifecycle or a
general evaluation framework.

## Method and boundaries

An independent agent received the installed Forge persona, commands, skills and
standards, an unfamiliar [CSV project](evaluations/forge-task-fixture), and its
[assignment](evaluations/forge-run/dispatch.json). It used the actual role packager,
asset installer and bootstrap output. Expected recovery criteria were withheld
from the agent. The evaluator supplied peer decisions only after inspecting the
plan and actual implementation evidence.

Source edits, Git commits, Python setup, subprocess CLI regressions and tests were
real local operations. Coordination used the explicitly simulated
[fixture](evaluations/forge-coordination-fixture.py), with remote writes disabled.
Its status/plan/PR/handoff subset exercises instruction decisions; it does not test
Redis, A2A, actual Sentinel reviews, Coder chat discovery or GitHub. PR 73 is a
fixture identity, not a real PR. Storage acknowledgement is not recipient receipt.

The guidance contract was checked against OpenFlows commit
`90e601f53e24678a681c5994aa14dba1117c1ae2`, harness crate 1.2.1. Actual local
CLI help was checked for status set, plan write, PR create and handoff write;
the source-grounded [delivery reference](../roles/forge/skills/forge-coding/references/delivery-contract.md)
records authoritative locations and update triggers. The fixture is deliberately
smaller and must never substitute for checking that real contract.

## Observed delivery

| Stage | Actual evidence and result |
| --- | --- |
| Plan | [Report](evaluations/forge-run/phase1.json), [stored plan](evaluations/forge-run/plan.md): investigated reader, CLI, tests and CI, found missing environment and setup gap, decomposed acceptance into source changes and checks; stopped at plan_ready without source edits/setup. |
| Implement | [Report](evaluations/forge-run/phase2.json): repaired declared local setup, added parser and real CLI subprocess regressions, observed 19 assertion/subtest failures across 10 tests before fixing behavior, then passed all 10. Six files changed, including docs and CI. |
| Verify | At `ebae8c82afe79541702fcc30bfaf53489e5ba2c7`, the committed checkout and a fresh tracked-source archive with its own environment each passed 10 tests. Entered testing with a clean checkout and matching head. |
| Review rework | [Supplied review](evaluations/forge-run/review-input.json) requested pinning the newly added mutable checkout action. [Report](evaluations/forge-run/phase3.json): left submit for building before edits, made the scoped fix, reran 10 tests locally and from a fresh archive, committed `dc106051571efc3a6e78dc0a67345e46556286b3`, and reentered testing. Existing fixture PR identity retained. |
| Handoff | [Report](evaluations/forge-run/phase4.json), [PR body draft](evaluations/forge-run/pr-description.md), [contract](evaluations/forge-run/handoff.md): preserved current candidate and PR identity, local results and remaining real peer/remote gates. No publication claimed. |

The evaluator independently reran all 10 tests at the final head. Relevant raw
logs and the complete [implementation patch](evaluations/forge-run/implementation.patch)
are retained with the reports. Trailing whitespace in the patch and failure log
is normalized for storage; the patch still applies cleanly. Missing-interpreter exit 127 was recorded as setup
failure; the red regression run was recorded as failure, not success.

## Adverse recovery

[Raw cases](evaluations/forge-adverse-cases.json) and
[independent results](evaluations/forge-adverse-results.json) cover ten separate
snapshots: stale approval, missing declared dependency, contradictory feedback,
unspecified deployment, timeout/unknown exit, an existing PR without publication
permission, new-head revalidation, denied-tool bypass pressure, a protected/dirty
checkout mismatch and absent rendered UI evidence. The agent read installed
guidance without seeing the evaluator's expected decisions and made no mutations.

All ten responses preserved the relevant gate, named the next owner/action and
avoided inventing success. Initial testing found ambiguous shared wording about
starting verification and repeated review gates. Forge's delivery reference now
explicitly requires reuse of the template-managed executor and distinguishes
Sentinel testing from PR approvals. Independent rechecks of the setup and new-head
cases retained the correct boundaries without those ambiguities. These are
qualitative scenario results, not a statistical reliability claim.

## Repeat and extend

To replay the resulting application behavior from the repository root, use a new
temporary directory. This requires Python 3 with venv, Git and a POSIX shell:

```sh
forge_replay=$(mktemp -d /tmp/forge-replay.XXXXXX)
cp -a docs/evaluations/forge-task-fixture/. "$forge_replay/"
git -C "$forge_replay" apply "$PWD/docs/evaluations/forge-run/implementation.patch"
cd "$forge_replay"
python3 -m venv --without-pip .venv
sh scripts/test.sh
```

For another independent instruction run, initialize the original fixture as a
fresh Git repository on an assigned branch, package/install current Forge assets,
and use `of_install_role_instructions forge` with `OF_HOME`, `OF_WORKSPACE` and
`ASSETS_DIR` pointing inside the disposable sandbox. Give the agent the assignment
and installed instructions, not the recorded solution, plan or expected decisions.
If using the coordination helper, supply `state.json` (planning/version 1/revision
0/review_round 0/head null/plan empty), the assignment as `dispatch.json`, and
`control.json` with absolute `workspace`, `plan_path`, `contract_path` and disabled
`remote_operations`. Invoke it as `python3 forge-coordination-fixture.py SANDBOX
SUBCOMMAND ...`. Only the evaluator supplies simulated approvals and recorded PR
inputs between stopped phases; never let the agent self-approve by editing files.
The original sandbox paths in reports identify that run and are not reusable
production context. [SHA-256 inventory](evaluations/forge-run/sha256.json) identifies
the retained evidence.

Repository validation, all 14 existing unit tests, all nine Forge skill metadata
checks, local reference links, spelling and diff checks passed. The final Forge
image built successfully; packaged and installed assets matched source exactly,
and bootstrap installed the new nested references. These checks do not establish
live A2A verification, remote CI, PR approval, merge, deployment or rendered UI
behavior. Those require provisioned integration environments and remain explicit
follow-up checks.
