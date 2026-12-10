---
name: lore-documentation
description: Reconcile authoritative implementation and release context into a scoped, source-linked technical documentation update with accurate examples and safe reruns.
---

# Source-accurate documentation

Read [source-reconciliation.md](references/source-reconciliation.md) before choosing
claims and [docs-workflow.md](references/docs-workflow.md) before modifying or
submitting a managed docs branch. Use [review-and-rerun.md](references/review-and-rerun.md)
for output checks, report/delivery and repeated requests.

Bind source/merge identity, audience, affected behavior and authorized destination.
Inspect actual code/config/tests and existing docs; resolve conflicting summaries
against the target version. Keep unsupported claims and missing source questions
explicit. Do not impose a new docs hierarchy, invent project files or turn every
change into an ADR. Record an architectural decision only when the actual scope
and decision owner justify it.

Load `lore-changelog` only for an authorized entry task; do not add one as a hidden
side effect. For Word, sheets, slides or PDF output, select the relevant format
skill and its inspection procedure. A source-linked text draft does not establish
a rendered or recalculated deliverable, a release or successful publication.
