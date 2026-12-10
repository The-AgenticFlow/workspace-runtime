# Docs authoring and post-merge submission

Use the actual supplied assignment, allowed destination and workflow. Lore's docs
record is separate from the implementation lifecycle, which may already be done.
A default docs record or local status file does not establish an assignment.

For a managed post-merge docs task, inspect current context and available CLI:

```sh
openflows-harness dispatch read
openflows-harness docs status
```

Confirm phase, version, revision, epoch/cycle, branch/head/base, paused flag,
feedback, operator decision and recorded docs PR when present. Use the actual
expected branch/cycle from the workflow; do not reuse another ticket or completed
cycle. The first-cycle convention is lore/<ticket>, while a reopened cycle can
have a suffix; a naming example is not proof of the assigned branch.

## Drafting and review boundary

Only author/submit in the currently permitted drafting state and scope. If paused,
stop mutation and submission and preserve the operator's reason/question; do not
resume/restart/reopen/skip a record yourself. While docs_ready, approved or published,
respect the frozen reviewed head and await actual owner/controller rework before
edits. Rework updates the same current branch/PR; a reopened terminal cycle follows
the actual new assignment, not an invented second PR.

Inspect branch and dirty files first. Keep app/infra/configuration, agent instructions,
dot-directories and legal files outside Lore edits, even when they look like prose.
Managed docs submission accepts permitted prose/changelog formats and supported
text/images under docs/, not arbitrary executable/build inputs or binary office/PDF
outputs. Renaming app code into docs/ is still a source edit. Generated deliverables
need an independently authorized destination/workflow if they cannot be submitted
as docs-only changes; do not smuggle or rename them to pass a path check.

After source/quality review, stage only intended authorized docs and commit under
project conventions. An external report location avoids adding an unrequested file
to a clean candidate. When publication is authorized, push the assigned docs branch
through its actual credential path; never force-push. The submission CLI checks a
clean committed checkout, expected branch, pushed remote head, actual default base,
nonempty docs-only diff and unpaused drafting record. It takes no guessed --head,
--branch or --revision flags:

```sh
openflows-harness docs submit --report "$report_file"
```

`report_file` is the actual absolute reviewed report path. Reread docs status and
retain returned revision/head and phase. Storage acknowledges an operator-review
candidate, not approval, a docs PR, merge or recipient receipt. The operator owns
approval; the controller publishes the docs PR and Vessel confirms merge. Lore
must not use implementation `pr create`, review approval, status done or direct
store edits as a fallback. Discover actual subcommand help if the mounted interface
differs; do not invent commands or credentials.

## Reruns and uncertain writes

Read current docs state and source before any repeat operation. A matching already
submitted head in docs_ready is a no-op/wait, not another submit. A changed head
needs the permitted rework path and new review; an old approval cannot be reused.
After a push/submit timeout, inspect actual remote branch and docs record to decide
whether it succeeded before retrying. If outcome cannot be established, preserve
uncertainty and next owner; do not create a second PR, clear state or replay a write
into a newer epoch/cycle. Use [review-and-rerun.md](review-and-rerun.md) for reporting.
