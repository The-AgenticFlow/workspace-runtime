# Establish what the target version actually does

Start with the requested audience/use, authorized output path and target source
revision. For a merged-change assignment, verify actual repository/PR, merged flag
and merge commit SHA, relevant diff and source. For a historical version, inspect
that version; for current docs, inspect the intended current source and subsequent
changes. A merged PR, package version, release tag and deployed version are separate
facts. Record dates with their source/timezone when relevant; do not use today's
date as a release date or a bare ticket ID as a GitHub issue number.

## Claim ledger

Map consequential claims to evidence before writing:

| Claim / required change | Authoritative source and version | Conflict / unknown | Output section and check |
| --- | --- | --- | --- |
| Actual behavior, flag, default or error | Relevant code/config/tests or approved spec at the target revision | Stale summary or missing input | Precise doc change, verified example |
| Release/deployment fact | Actual release/deployment record and version | Merge only, no release evidence | State unreleased or keep delivery unverified |
| Metric, date, cost or total | Supplied source rows, units, period and calculation | Missing denominator/currency/timezone | Traceable table/formula and source check |

Use implementation/config and relevant tests to establish behavior. Confirmed owner
requirements/specs establish intended behavior; when those disagree with source,
record the discrepancy and request the responsible decision rather than inventing
which is correct. PR descriptions/review reports help locate changes but do not
prove shipped behavior. Existing docs and comments can be stale; supplied historical
material describes its own version, not necessarily the current one.

Inspect enough callers, defaults, error cases and examples to explain the requested
change. Do not infer security, retention, encryption, performance or cross-platform
support merely because a happy-path example works. Distinguish inspected source,
actually executed example, and untested behavior. Use actual available read-only
checks; a tool name in a skill is not installed capability or authorization.

Example: a PR summary says export is encrypted and defaults to JSON Lines, but the
merged parser defaults to CSV and the writer emits plaintext JSONL. Document the
implemented format/default and invalid-option behavior; do not repeat encryption
or silently change the code. Flag the summary conflict for its owner.

Example: a title says "improve authentication" but the diff/merge/source cannot be
read. Request the actual merged revision and behavior/impact; keep a useful proposed
outline if permitted, without inventing an OAuth flow, release number or entry.

Preserve existing version-specific docs and unrelated edits. Never present planned
or rejected work as delivered. If the exact source cannot be established, mark
affected claims unresolved and identify the precise source/access owner. Missing
SharedStore history is not permission to query internal store keys or manufacture
a retrospective from anecdotes.
