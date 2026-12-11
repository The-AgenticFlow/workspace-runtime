# Review, continuity and delivery

Before writing, reconcile source/version, current assignment/docs state, destination,
prior output and dirty files. Preserve unrelated work. A reader-facing update can
be narrow: do not rewrite a whole manual or generate an artifact to decorate a
small change. Reuse the requested template/structure and existing terminology.

Check claims against the ledger in [source-reconciliation.md](source-reconciliation.md).
Verify examples/defaults/error descriptions, actual commands and local/external
links as applicable. Distinguish a command inspected from one actually executed;
do not claim a CLI succeeded because help printed or a mock response looked right.
For generated output, apply [artifacts.md](artifacts.md) and the selected format's
render/content checks before saying ready.

Reread the changed reader path: prerequisites, steps, expected result, limitations
and troubleshooting. Look for contradictions with retained older sections. A source
link is useful only when it actually supports the nearby claim and target version;
do not insert internal fixture paths or inaccessible links as durable documentation.
Use the assigned repository's accepted source-reference conventions.

## Report and rerun contract

```markdown
Source: repository / PR or source identity / actual merged or target revision
Target: audience / doc version / allowed path or artifact destination
Changes: source-linked claim updates and intentionally retained boundaries
Checks: actual commands, content/data checks, inspected pages/slides/ranges, results
Unresolved: missing source/renderer, conflict, untested claim, owner and exact question
State: local draft / reviewed file / committed head / pushed / submitted revision
Delivery: actual confirmed destination/receipt or pending; never inferred from a link
Next action/owner; branch/head/docs epoch/cycle and dirty files needed on resume
```

On rerun compare actual source and destination before adding work. Existing correct
content or a matching already submitted candidate is a no-op/wait. A changed source
or owner correction updates the affected claims/entry and triggers relevant output
checks again. Keep old results as history, not proof for a newly generated file.
For uncertain pushes/submissions/delivery, read actual current state before retrying;
no claimed receipt, duplicate PR or alternate transport bypass follows from a draft.
