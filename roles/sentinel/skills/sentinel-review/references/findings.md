# Criterion mapping and actionable findings

Write a permitted review artifact, normally an absolute review.md, *-eval.md or
final-review.md path supplied by the workflow. This report format supports the
reviewer and Forge; it is not a new harness JSON schema or local status signal.

```markdown
# Review
Target: ticket / phase / revision / round / candidate head / recorded PR
Inputs: dispatch criteria, stored plan, source/diff identity, current state observed
Verdict: approve | reject | no submission (target changed or outcome unknown)

| Criterion | Code / plan section | Check / A2A task and tested head | Observed result | Assessment |
| --- | --- | --- | --- | --- |
| Actual requirement | Verified location | Actual argv/task or inspection | Exit/output, not a promise | satisfied / failed / unverified / not applicable with reason |

## Required findings
- path/to/file.py:27 — [required; correctness] Trigger and consequence, violated
  criterion, observed evidence. Fix: specific behavior/evidence needed. Owner: Forge.

## Advisory findings
- Optional improvement with its basis and consequence; does not change the verdict.

## Verification and delivery
Commands/tasks: exact argv, expected/actual exit, timeout, head, relevant output
Unresolved checks, prior findings and flaky/failed attempts: evidence and why pending
Lifecycle submission: command outcome / confirmed decision / unknown
Remote review delivery: confirmed | pending | not attempted; actual evidence
Next owner/action and any external prerequisite/question
```

Approve when all applicable required criteria have sufficient exact-target evidence
and no required defect remains. A failed required criterion or unverified necessary
check prevents approval. Missing evidence is a finding about verification; do not
invent a source defect or line to explain it. If state changed, supersede the report
and review the new target instead of submitting a stale verdict as current.

Distinguish three outcomes: correct a malformed reviewer request before deciding;
stop a stale report or uncertain submission and reconcile identity/outcome; reject
a confirmed current target when required behavior or necessary evidence remains
failed or unverified. A missing-evidence reject describes that gap, not an invented
code defect. Enough current-target evidence to substantiate one required defect
can justify rejection without pretending the rest of the review is complete;
approval requires the complete applicable acceptance/evidence assessment.

Severity follows actual impact and requirement: security/data loss, wrong accepted
behavior and reliability defects are required fixes when evidenced. Minor wording,
style or speculative refactors remain advisory unless an applicable contract makes
them necessary. More advisory items do not mechanically turn into a rejection.
Do not waive a required fix by relabeling it "major, next segment".

Anchor code findings to current source/diff lines. For plan deficiencies use the
plan section and criterion; for setup/transport use the command/task and diagnostic.
Keep feedback concise, actionable and scoped. A proposed fix is not a code edit
or authorization to change requirements. Preserve unknowns and all earlier results
instead of presenting only the final passing attempt.

Example required verification finding: `A2A task V12; criterion CLI errors` —
command could not import the declared dependency, exit 1 before assertions.
Fix: Forge repairs the declared setup in building and repeats the project test;
no claim that CLI behavior failed or passed is justified by this invocation.

Example advisory item: a descriptive helper could be renamed for readability,
but behavior, relevant project standards and acceptance are established. Approve
with that suggestion rather than inventing a coverage or style gate.
