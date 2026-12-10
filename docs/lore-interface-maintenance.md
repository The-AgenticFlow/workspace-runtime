# Lore interface maintenance

Owner: OpenFlows maintainers (Lore/runtime). Reviewed 2026-12-10.

These are maintainer notes, excluded from packaged/installed runtime instructions.
The installed [docs workflow](../roles/lore/skills/lore-documentation/references/docs-workflow.md)
and [artifact procedure](../roles/lore/skills/lore-documentation/references/artifacts.md)
contain operational rules without requiring upstream source browsing.

## Sources and update triggers

Checked against OpenFlows commit `90e601f53e24678a681c5994aa14dba1117c1ae2`,
harness crate 1.2.1:

- [CLI](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/main.rs): docs status and docs submit --report.
- [Docs harness operations](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/openflows-harness/src/store/docs.rs): Lore role check, clean pushed branch, default base and submission report.
- [Docs lifecycle](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/docs_lifecycle/mod.rs): phases, revision/epoch/cycle, pause, exact-head review and rework.
- [Docs path rules](https://github.com/The-AgenticFlow/openflows/blob/90e601f53e24678a681c5994aa14dba1117c1ae2/crates/config/src/docs_lifecycle/paths.rs): expected branch/cycle and accepted prose/text/image paths, with protected inputs excluded.

Revalidate when mounted programs, docs policy/paths, controller publication,
credential delivery, release automation, artifact tooling or consumer formats
change. Check the actual deployed help and owner workflow rather than inferring
compatibility or authority from the runtime asset version alone.

## Boundaries to preserve

The docs record is separate from an implementation ticket's terminal lifecycle.
Only Lore submits an unpaused drafting candidate; operator decisions own approval,
and controller/Vessel own publication and confirmed merge. Rework preserves the
current branch/PR; a reopened terminal cycle has its actual new branch assignment.

Submission requires a clean committed checkout on the expected pushed branch, a
nonempty allowed docs diff and report. Submitted file lists are advisory; the
controller re-derives paths from GitHub. App/configuration, agent instructions,
dot-directories, legal/build inputs and arbitrary binary office/PDF files are not
eligible merely because they are placed under docs/. Artifact generation can be
separate assigned work with an authorized output destination.

An entry task does not grant release/tag/publication authority or override a user's
changelog exclusion. Generated-release ownership must be respected. Actual source
revision, merge, release and deployment evidence remain distinct facts.

Local authoring/rendering and installed-skill exercises do not establish live docs
gate delivery, operator approval, remote publication or every artifact engine.
Keep run-specific fixtures, reports and generated outputs outside this repository
and runtime assets; summarize relevant verification and gaps with the review.
