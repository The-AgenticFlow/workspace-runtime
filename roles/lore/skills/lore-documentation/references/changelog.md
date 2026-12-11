# One accurate entry, owned by the actual release process

Read [source-reconciliation.md](source-reconciliation.md). Confirm the requested
write scope, verified change/source, actual user impact, project format/destination,
release automation and existing history. Active user/repository instructions that
exclude changelog writes take precedence. Do not edit another changelog path to
circumvent an exclusion; provide a proposal in an authorized report if useful.

A named command/skill is not standing authority to update every changelog after a
merge or deployment. If the project generates releases/changelogs, use only its
actual assigned input/workflow. Do not hand-edit generated history or configure a
new release mechanism. Missing ownership/instructions need a precise owner question.

## Reconcile before writing

Find the existing entry by actual PR/source identity and equivalent user-facing
meaning, not only an exact sentence match. Read the target Unreleased/version
section and prior release entries. On rerun, update/reuse an existing entry or
return a no-op; do not add the same feature under several categories or append
another copy with different wording. Preserve unrelated entries and formatting.

Write concise user impact backed by the actual diff/code. Use existing categories
where the project has them; do not impose a new Keep a Changelog layout on a file
with another convention. Include an issue/PR link only from actual supplied identity.
A merged but unreleased change remains unreleased unless real release evidence
and scope permit more. Do not invent a version/date, rename Unreleased, create a
tag or publish a release merely to complete an entry task.

Example: the verified change adds an opt-in JSON Lines export flag while CSV stays
the default. An appropriate entry describes that option; it does not announce a
new default, encryption, a version number or deployment without source evidence.
If the same source already has that entry, a repeat request needs no new line or
commit. If older wording inaccurately claims a default change, correct that one
entry within scope rather than keeping both contradictory versions.

Missing-impact example: only the title "refactor export" is available. Request the
merged diff/source and whether behavior changed. Do not infer a new feature or
security fix from the title. An internal-only change may need no user-facing entry
under the actual release policy; explain the no-op rather than inventing impact.

Check the final intended diff, source mapping, duplicate count, category/section
and links. Report the actual entry/location or no-op, evidence and remaining owner.
Commit only a nonempty authorized change; use the managed docs submission workflow
only when assigned. Entry creation, commit, submission, release and publication are
separate outcomes.
