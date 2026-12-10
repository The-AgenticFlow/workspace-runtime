# Asset authoring contract

This contract implements the authoring baseline in
[#57](https://github.com/The-AgenticFlow/workspace-runtime/issues/57). Use it with
the [capability matrix](role-capability-matrix.md) when creating **or revising** a
role/shared skill, command, standard or supporting reference. It is maintainer
guidance; it is not packaged into role images and does not change lifecycle,
permissions, or provisioning. Existing assets are assessed gaps, not retroactively
certified by this document.

## Required content

Keep the entry point short enough to select and follow. Put detailed examples,
schemas and specialist procedures in focused references, then link and require
them at the step that needs them. A section may be shared by link; it must remain
available to the consuming role. An inapplicable field needs a reason, not filler.

| Field | Reviewer must be able to establish |
| --- | --- |
| Trigger and boundary | A concrete user/task/state condition selects the asset. State when another skill/owner is appropriate; a filename or broad capability claim is insufficient. |
| Inputs and preconditions | Required source/assignment, current revision/round/head where relevant, workspace/branch, authorization and missing-input behavior. Distinguish observations from assumptions. |
| Workflow and decisions | Ordered executable steps; explicit if/then rules for ambiguous or adverse cases; permitted side effects and acknowledgement. Reference the verified shared lifecycle instead of inventing transitions. |
| Tools and permissions | Required operations, consuming environment, setup/authentication boundary, available-interface diagnostic and permitted scope. Name a CLI/MCP tool as available only with evidence from that environment. No credentials in assets or traces. |
| Output and handoff | Artifact schema or minimal template, intended location/destination, identity/version fields, next action and named owner. Distinguish a draft, attempted write and confirmed delivery. |
| Verification | Observable acceptance checks tied to the actual task/version, expected result, inspected artifact and evidence location. A file existing, a successful smoke command, or a readable skill is insufficient task evidence. |
| Recovery and rerun | Failure classification, bounded retry condition, state reread, duplicate prevention and precise escalation. Do not repeat policy/configuration denials or claim a failed command ran successfully. |
| Examples | At least one realistic successful multi-step case and one adverse case showing inputs, decisions, output, checks and recovery/owner. Label illustrative fixtures separately from executed evidence. |
| References and maintenance | Point-of-use loading instructions, relative link/runtime location, source and applicable version, responsible owner, last verified evidence and update triggers. Unverified external claims remain explicitly unverified. |

## Apply the contract by asset type

- **Skill:** the front-matter description must express its trigger. Keep `name`
  equal to the skill directory and preserve the metadata constraints enforced by
  [validate.py](../scripts/validate.py). Include selection boundaries and link to
  the common workflow instead of copying a conflicting lifecycle.
- **Command:** specify exact inputs, current-state checks, permitted action,
  acknowledgement, output, rerun semantics and failure behavior. Keep existing
  `name`/`description` front matter compatible with
  [command_skills.py](../scripts/command_skills.py). Generated wrappers do not
  replace the underlying procedure.
- **Standard:** define a testable rule, scope, reason, evidence, and handling of
  justified exceptions. Avoid language/framework defaults applied to unrelated
  projects or blanket tests that do not establish the requested behavior.
- **Reference:** supply the detailed schema, example, checklist or runbook needed
  by a specific workflow step. Identify its calling assets and owner; a reference
  with no caller does not resolve a capability gap.

## Reference linking and invocation

For role-specific supporting material, prefer a skill-local path such as
`roles/<role>/skills/<skill-name>/references/<topic>.md`. The current packager
copies skill directories recursively, yielding
`.agents/skills/<skill-name>/references/<topic>.md` after workspace installation.
Keep details within that owning skill unless multiple roles truly need them.
Material under `docs/` is maintainer documentation and is not automatically
available inside an installed role workspace. New shared delivery layouts need
separate discovery/provisioning review under #30.

At the consuming step:

1. Name the condition and the exact reference section to read **before** acting.
2. Resolve relative references from the containing skill file. If a consumer
   requires an absolute path, resolve against the supplied workspace directory;
   do not assume the artifact storage directory is a discovery root.
3. Apply the reference's decisions/checklist to the task and record the resulting
   artifact or decision. Reading the file is not completion.
4. Load linked skills through the available skill mechanism, or read their
   documented workspace files directly when that mechanism is unavailable.
   Track already-read documents and avoid command/skill/reference recursion.
5. A missing reference means the step is unverified. Record the exact path and
   required action; route delivery defects to #30 and content defects to the
   owning role/shared issue. Do not silently replace it with a guessed procedure.

Every version-sensitive reference must state: the upstream source/repository,
exact release/commit or documentation version, affected operations, tested
environment, verification date/evidence and owner. Recheck it when the upstream
interface, role image, template, permissions or workflow changes. A documentation
link alone is not evidence that a tool exists or that an example works.

The maintainers of the owning role/shared asset are responsible for its sources
and refresh. A PR must name a responsible maintainer/team through repository
review ownership; an agent persona alone is not a maintenance owner.

## Worked example: diagnose a Forge executor setup failure

This is an **illustrative content design**, not a shipped new skill, an executed
agent evaluation or new harness syntax. It addresses F2/F3 and S2 gaps, with
implementation assigned to #59/#60 and tool verification to #64. Assume the
project documents `python3 -m unittest discover -s tests`, requires PyYAML and
already supplies an approved plan and current candidate head. The example does
not authorize implementation outside the actual workflow's permitted phase.

Proposed caller: extend the existing `forge-coding` skill's setup-repair step
with an instruction of this form:

> When verification could not start because the executor lacks a project
> dependency, read `references/executor-setup.md`, section "Classify and repair",
> before changing setup. Apply its diagnostic and rerun checklist, then record
> the candidate head, command, result and next reviewer in the repair report.

Proposed reference location:
`roles/forge/skills/forge-coding/references/executor-setup.md`, installed at
`.agents/skills/forge-coding/references/executor-setup.md`. This file does not yet
exist; the example demonstrates the caller/reference contract for the owning PR.

The reference's source block would identify the exact target project's dependency
file/commit, the mounted harness release, the runtime image digest, verification
environment/date and evidence location. Until those are known, its interface
claims must be labeled unverified. Do not fill those fields with invented versions.

### Classify and repair (proposed reference procedure)

1. Read current assignment/state and the returned executor diagnostic. Verify
   branch and candidate identity before any repair. Retain argv, exit status,
   output and timeout/transport classification without secrets.
2. If the command started but failed importing a dependency declared by the
   project, classify it as repairable setup. It is not a passing test run. If the
   request never reached an executor, classify missing execution evidence and
   investigate transport/executor availability before diagnosing project code.
3. During the permitted implementation/rework phase, install declared
   dependencies using the project's documented setup. Make activation reproducible
   for the executor's login shell or project script and temporary checkout.
   A one-off shell export is not proof of executor setup.
4. Rerun the same meaningful project check through the verification path required
   by the current workflow. Sentinel owns independent verification and verdict;
   Forge's local success is preparation, not a substitute for that verdict.
5. If unavailable credentials or an external service prevent setup, stop unchanged
   retries and send Nexus the exact missing prerequisite and an answerable unblock
   question. A policy denial is never bypassed by another tool or worker.

### Normal case and adverse case

| Case | Inputs and decision | Output and verification | Recovery / handoff |
| --- | --- | --- | --- |
| Declared dependency absent | Executor reports `ModuleNotFoundError: yaml`; dependency file at the candidate head declares PyYAML. Diagnose setup, not a test assertion failure. | Forge repairs project setup in the permitted phase and records the exact setup/check commands. Sentinel reruns the documented test command through A2A and checks head, exit status and criterion results. | Report successful execution only if the returned result actually establishes it; hand current evidence to Sentinel for review. No verdict is inferred from this example. |
| Private dependency cannot be fetched | Setup fails with an authentication error and the required credential is unavailable. Diagnose an external prerequisite; do not repeatedly reinstall or invent credentials. | Sanitized failed operation, affected dependency, available evidence and unresolved verification status. No test success or delivered handoff is claimed without acknowledgement. | Nexus/operator receives: "Who can provide scoped read access to the project's private dependency registry?" Resume only after access is supplied, then reread state and rerun setup/checks. |

Minimal repair report (illustrative fields; use actual observed values):

```text
Task / assignment:
Source revision / review round / candidate head:
Observed failure: command, exit/transport/timeout, sanitized evidence location
Classification: project code | local setup | external prerequisite | policy denial
Repair attempted and resulting changes:
Verification: exact command, executor/head, observed result, criterion coverage
Remaining gap and duplicate/retry check:
Next action / owner / handoff acknowledgement:
```

On rerun, first inspect the current setup and prior repair report. Do not reinstall
unchanged dependencies in a loop, duplicate a PR, or reuse evidence after the head
changes. This example is complete only when the owning implementation adds the
caller/reference, validates its paths and runs the success/adverse cases with
reviewable evidence. #57 supplies the design and makes no such execution claim.

## Review and evidence checklist

For each capability change, record the matrix task/gap IDs and owning issue, the
assets changed or created, and evidence for every applicable contract field.
Reviewers should be able to follow the caller through its reference to an output
and acceptance check without supplying missing decisions themselves.

- Validate metadata, command references and package/install paths using existing
  repository checks. Check both source and intended installed reference paths.
- Exercise examples against the stated interfaces where available. Record exact
  commands, version/head, sanitized results and deviations; mark unexecuted cases.
- Evaluate selection, decisions, artifact accuracy, verification, recovery and
  handoff, including at least one adverse case. Static validation does not replace
  consuming-agent task evidence; [#65](https://github.com/The-AgenticFlow/workspace-runtime/issues/65)
  owns the repeatable evaluation framework and maintenance automation.
- Update the matrix coverage only to the level supported by evidence. A new file,
  valid link, installed package, or successful discovery does not resolve the gap.
- Route lifecycle contradictions to [#17](https://github.com/The-AgenticFlow/workspace-runtime/issues/17)
  and provisioning/discovery defects to [#30](https://github.com/The-AgenticFlow/workspace-runtime/issues/30).
  State unresolved dependencies rather than claim a repaired end-to-end workflow.

No runtime/template migration or compatibility manifest change follows from this
maintainer documentation alone. Future asset PRs must assess their own impact.
