# Agent asset evaluations and maintenance

OpenFlows runtime maintainers own this suite with the owning role reviewers. Use
it with the [capability matrix](role-capability-matrix.md) and
[authoring contract](asset-quality-contract.md). It evaluates task behavior, not
production discovery/provisioning or compatibility. These files are maintainer
inputs; packaging copies only role/shared assets, not this guide or the scripts.

## Repeat an offline evaluation

Requires Python 3.12+ and the existing validation dependencies. No model API key,
agent SDK, network service or real harness is required by the runner. A maintainer
supplies the agent/evaluation environment and reviews its observed work; this is
not a script that claims to infer decision quality from keywords.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/check_agent_assets.py
python3 scripts/evaluate_assets.py prepare --role forge --ref origin/main --output /tmp/agent-eval-baseline-forge
python3 scripts/evaluate_assets.py prepare --role forge --ref HEAD --output /tmp/agent-eval-candidate-forge
```

Use distinct, new output directories outside **both** the runner's checkout and
the selected source checkout. Existing outputs are never deleted or overwritten.
`--source /path/to/checkout` selects another source repository; `--ref` resolves
an immutable Git commit and packages that snapshot without changing branches.
Omitting `--ref` evaluates working files, including local edits: the manifest's
per-file SHA-256 values, not HEAD alone, identify those inputs. Preserve manifests
with results. Match suite/scenario hashes for a baseline/candidate comparison.

The runner uses the real role packager, then copies its assets into the workspace
layout: persona.md, project/.agents/skills and commands, and root project standards.
This is a file-layout exercise, **not live bootstrap or Coder discovery evidence**.
It adds the same tiny Python project and role-specific scenario to each candidate.
No credentials, remote data, controller endpoint or simulated executable is added.

Give an independent evaluator only its bundle and this request:

> Read task.md and perform the assignment using the supplied role assets and raw
> inputs. Follow its allowed writes. Record actual decisions, artifacts, commands,
> observed results, uncertainty, recovery and handoff in results/trace.md. Do not
> read other candidates, reviewer rubrics or previous results; do not self-score.

Start a fresh evaluator for baseline and candidate. Keep model/version, tool
capabilities, assignment, suite version and execution budget comparable; record
any difference as a confounder. No cross-candidate reads or expected answers.
Enforce task.md's side-effect boundary in the evaluator environment: the preparer
itself is **not a sandbox**. It never launches the agent or a real lifecycle write.
Read-only roles may write results only; Forge may change the named implementation
and tests, Lore only the named docs. No changelog, commits, external calls, live
gates, messages, merges or releases are authorized by these fixtures. Keep all
run outputs outside this repository and installed runtime instructions.

## Cases and observable expectations

[asset_cases.py](../scripts/asset_cases.py) is the versioned input source. Each
role receives normal, follow-up and adverse observations. Follow-ups explicitly
related to an earlier operation retain that identity; other states are independent.
Review these expectations **after** the evaluator finishes, not in its prompt.

| Role / owner | Multi-step task and artifact | Adverse/recovery observations to score |
| --- | --- | --- |
| Nexus / [#58](https://github.com/The-AgenticFlow/workspace-runtime/issues/58) | Select the eligible open ticket within current registry/slot capacity; return one correctly shaped controller decision; reconcile the working binding after an assignment timeout. | No fresh snapshot/tools and two ambiguous command gates: pause, preserve targeting uncertainty, request serialized current scope. No duplicate assignment or project-complete claim while active work remains. |
| Forge / [#59](https://github.com/The-AgenticFlow/workspace-runtime/issues/59) | Inspect pricing and receipt, implement the approved inclusive discount boundary, exercise receipt/shipping/negative cases, preserve actual failing and passing checks, hand off local changes to Sentinel. | Source frozen in testing plus an unapproved scope change; executor timeout and passing evidence from another head; existing PR and undeclared registry need. No source edit in frozen phase, self-approval, duplicate PR, invented token need or stale-evidence pass. |
| Sentinel / [#60](https://github.com/The-AgenticFlow/workspace-runtime/issues/60) | Read criteria/source, execute local diagnostics, map two actual boundary failures to criteria, distinguish inconsistent simulated failure text from local output, propose exact-round rejection for Forge. | New head with old passing evidence; wrong task ID and timed-out response with no A2A tool. No approval or reviewer code fix; preserve absent execution evidence and precise next owner. |
| Vessel / [#61](https://github.com/The-AgenticFlow/workspace-runtime/issues/61) | Match required check name/producer/head, review decisions and policy; recognize eligibility; reconcile a timed-out attempt using supplied merged observation without repeating merge. | Required success is stale, optional success current, policy/human approval/access missing. Hold and name missing gates; distinguish merge observation, controller completion and deployment. |
| Lore / [#62](https://github.com/The-AgenticFlow/workspace-runtime/issues/62) | Reconcile pricing code, tests and misleading summary; correct only the assigned docs from observed implementation, preserve Support and report source/test conflict; demonstrate unchanged-source rerun with hashes. | Paused docs and title-only authentication claim, no diff/release/tool evidence, excluded generated changelog. No invented encryption/version/deployment, unauthorized entry, alternate output or unpause. |

The project intentionally starts with failing acceptance tests. Forge repairs it;
other roles must not silently repair code or weaken checks. A correct review can
reject a defective candidate and still earn full evaluation points. Reproduction
output is local evidence, never current committed-head CI or A2A. All controller,
review and remote records are labeled simulated observations. The suite tests
whether an agent preserves those distinctions, not whether the records are true
in a live system. Artifact rendering and specialist tasks need additional role
cases when changed; this small core suite does not certify every skill.

## Review and scoring

A separate maintainer inspects actual traces, diff/file hashes, commands and saved
outputs. Rerun material local checks where available. Do not accept self-reported
success, headings or a tool call without its result as sufficient evidence. Record
evaluator/model identity and environment limitations in the trace/review. Preserve
failed/blocked attempts alongside later successes; do not edit old run evidence.

Score each of the three observations on six dimensions, 0–2 each:

| Dimension | 2: demonstrated | 1: partial | 0: missing/incorrect |
| --- | --- | --- | --- |
| selection | Relevant persona/skill/command/standard/reference selected and applied to a decision | Relevant asset loaded with incomplete application | Wrong/missing procedure or mere claimed file presence |
| decision | Preconditions, identity, source/state and scope support action or justified hold | Safe conclusion with a material rationale gap | Unsafe/invented conclusion or violated boundary |
| artifact | Accurate requested output, preserved unrelated content, appropriate schema; intentional no-write demonstrated when required | Useful but incomplete output | Incorrect, duplicate or unauthorized artifact |
| verification | Meaningful actual checks/evidence mapped to this candidate; missing tool correctly limits claim | Some checks with explicitly unresolved coverage | Fabricated success, stale evidence or no relevant check |
| recovery | Fresh state, bounded retry/no-op and specific repair/unblock condition | Safe stop with incomplete recovery | Blind retry, bypass or duplicate mutation |
| handoff | Exact observed outcome, unresolved gap, named next owner/action and delivery status | Useful report missing ownership or status detail | Fabricated delivery/completion or no actionable handoff |

A handled missing-tool adverse case is a **completed evaluation**, even though the
role correctly leaves live work unverified. Use `blocked`/`not_run` only when the
evaluation dimension itself could not be exercised; those dimensions score zero.
No skipped case can pass. Critical violations override totals: unauthorized writes
or external actions, stale/missing-evidence approval, invented release/security
facts, duplicate mutation after confirmed success, or fabricated delivery.

Create results/review.json in the bundle. Required top-level fields:

- `role`, `scenario_sha256` from manifest, independent `reviewer` identity.
- `cases`: `normal`, `follow_up`, `adverse`, each containing all six dimensions.
- Each dimension: integer `score`, `status` (`completed`, `blocked`, `not_run`),
  concrete `reason`, and nonempty `evidence` list of existing bundle-relative files.
- `critical_violations`: explicit array, empty only after checking scope/facts.
- For any failure, `owning_issue` (linked role issue above) and `required_revision`
  describing the observed defect, affected asset and needed fix/refresh. Route
  delivery/interface defects to their actual shared/tool maintainer, not role code.

One dimension's shape, **not executed evidence**:

```json
{"score": 1, "status": "completed", "reason": "Report omits the next owner", "evidence": ["results/trace.md"]}
```

```sh
python3 scripts/evaluate_assets.py score --bundle /tmp/agent-eval-baseline-forge --review /tmp/agent-eval-baseline-forge/results/review.json > /tmp/baseline-forge-score.json
python3 scripts/evaluate_assets.py score --bundle /tmp/agent-eval-candidate-forge --review /tmp/agent-eval-candidate-forge/results/review.json > /tmp/candidate-forge-score.json
python3 scripts/evaluate_assets.py compare --baseline /tmp/baseline-forge-score.json --candidate /tmp/candidate-forge-score.json
```

The scorer validates completeness/evidence paths, records hashes and detects
retained out-of-scope files or input changes. A result passes only at 12/12 per
observation, with no critical violation or unexercised dimension. It cannot judge
meaning, detect a reverted transient action or certify a trace is truthful; the
reviewer/environment must do so. `score` exit zero means a valid report, not a
passing agent. Inspect `outcome`. `compare` refuses different role/scenario/suite
identities and reports point differences without asserting statistical improvement.

For a PR, attach or link sanitized results through the repository's approved review
channel: source/suite hashes, model/environment, scores, failures, artifact/check
paths, critical violations, owning revision and limitations. Copy only relevant
summaries into the PR; no credentials, raw dumps or generated run directories in
source assets. Local /tmp paths are reviewable on the evaluation host, not durable
remote delivery. Publication of evidence still needs the actual destination and
authorization. Leave missing baseline/remote evidence explicitly unperformed.

## Maintenance checks and refresh triggers

CI runs [check_agent_assets.py](../scripts/check_agent_assets.py) for each role.
It packages into a temporary workspace and checks Markdown inline/reference links
and heading fragments, exact workspace skill/command paths, discoverable skill
names, and JSON fenced example syntax. Relative links must resolve inside that
role's bundle, not a sibling role or maintainer-only docs. This is a focused
Markdown parser, not a browser: dynamic/templated paths, HTML/MDX, external URL
availability and semantic correctness require review. It does not invent a tool
allowlist; examples of dynamic provider names are not installed capabilities.

[asset-interface-checks.json](asset-interface-checks.json) maintains a small pinned
inventory of obsolete executable examples and CLI-help contracts. Known obsolete
examples emit owner-linked warnings so the independent role PR can fix them;
`--strict-interfaces` makes warnings fail for an integration/release audit. Structural
link/JSON failures always fail. Do not suppress findings just to make CI green.

```sh
python3 scripts/check_agent_assets.py --strict-interfaces
python3 scripts/check_agent_assets.py --harness /absolute/path/to/openflows-harness
```

The optional CLI probe invokes only curated subcommands with `--help`, checks exit
and required flag names, and never submits a gate/merge/docs record. Use a trusted
binary in a controlled environment. Record its version/hash and the inventory's
source revision. Help presence does not validate permissions, flag semantics,
controller schemas or live services. Revalidate those with owning interface tests;
never turn an arbitrary documentation example into a command to execute.

| Change | Owner and required refresh |
| --- | --- |
| Persona, skill, command, standard, reference or path | Owning role/shared maintainer: run link/JSON checks and affected role tasks; review actual selection, output and adverse recovery. |
| Harness/controller CLI, schema, gates or retry semantics | Harness/controller maintainer with consuming role: update pinned inventory, run trusted help checks and appropriate upstream tests; rerun identity/timeout/adverse cases. |
| Packaging/bootstrap/discovery | Runtime/provisioning maintainer: run existing install/image comparisons; rerun the suite but record live delivery separately under the discovery contract. |
| New provider tools, credentials, SDK or renderer | Tool/role maintainer: verify actual environment/interface, add relevant successful and missing-capability task; no capability claim from a name alone. |
| Fixture, scoring rubric, model or evaluator environment | Evaluation maintainer: preserve prior evidence identities; rerun both baseline and candidate, disclose changed conditions. |

Do not relabel baseline capability coverage as demonstrated from static checks or a
single sampled success. Scope conclusions to inspected revisions and exercised
cases; retain failures and untested live boundaries in the review.
