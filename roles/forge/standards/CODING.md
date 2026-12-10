# Forge coding standard

Owner: OpenFlows maintainers (Forge/runtime). Apply within the assigned project
and approved scope; existing project language, architecture, dependency and API
conventions determine concrete tooling. This standard does not impose Rust or a
particular framework/library on unrelated repositories.

## Change and error boundaries

Investigate the actual call/data path and a comparable implementation first.
Choose the smallest cohesive change that satisfies the acceptance criteria.
Preserve public behavior outside scope; identify contract/dependency impacts before
changing callers or persisted data. An architectural change needs a recorded
decision and appropriate owner review, not an unrelated redesign.

Use the project's error, asynchronous, timeout and retry patterns. Validate at the
correct boundary and preserve useful context without secrets. Avoid broad catches
that convert failures into success, accidental blocking in asynchronous work and
new abstractions without a concrete benefit. In Rust projects use their established
error/concurrency conventions; do not infer universal locking or runtime choices.

## Verification evidence

Select checks that establish changed behavior and plausible regressions. A bug fix
needs a reproduction that fails for the old behavior and passes after repair where
practical. Test relevant invalid inputs/boundaries and integration seams, rather
than demanding a test per file or asserting the implementation's own wording.
Documentation/mechanical changes may use examples, build/link checks or focused
inspection when those establish the outcome. Explain any material untested risk.

Run actual project commands and applicable required lint/build checks. Record
command, environment, tested head and real result. A missing executable, timeout,
skipped test, smoke command or stale-head result is not acceptance success.
Inspect user-visible UI/artifact/deployment output when the task depends on it.

## Scope, commits and review

Keep one ticket's branch/PR identity through rework. Inspect staged changes and
preserve unrelated files, generated state and credentials outside commits. Use the
project's commit convention. Commit intended implementation before entering the
clean-checkout testing phase; do not rewrite history or bypass branch protection.

Resolve feedback against requirements, code and evidence. Explain a disagreement
or conflicting request with its source and required decision owner rather than
silently ignoring it or applying mutually inconsistent changes. A new acceptance
scope requires a revised approved plan. Report actual limitations and the precise
next owner; local success never replaces independent review or confirmed merge.
