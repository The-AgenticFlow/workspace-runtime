---
name: document-pr
description: Update authorized documentation for a verified merged/source PR revision, check technical claims, and hand off the exact docs candidate without duplicate work.
---

# /document-pr

Load `workspace/lore-documentation` and `workspace/shared-harness-protocol`, or
read `.agents/skills/lore-documentation/SKILL.md` and
`.agents/skills/shared-harness-protocol/SKILL.md`. Apply the linked source,
docs-workflow and review/rerun procedures before edits or submission.

Inputs: actual repository/PR and merge/source SHA, relevant diff/source/tests,
audience, target doc/version, allowed paths, existing docs and any docs record,
review feedback or prior output. A PR title alone does not establish merge,
behavior, release or deployment. Missing essential source needs a precise request.

Inspect and map changed behavior to the relevant existing sections and examples.
Edit only authorized docs at their actual destination, preserving unrelated work
and version-specific material. Check claims, commands/links and applicable output
quality; retain unresolved questions. Do not alter app/infra/agent configuration,
publish, generate unrelated artifacts or append a changelog unless assigned.

Output the source-linked update and report: exact source/docs head, changed paths,
checks and observed results, remaining gaps, review/delivery state and next owner.
Commit only intended reviewed changes when authorized; managed docs submission
uses the selected workflow, not an implementation PR command. Reruns reread source,
state and existing content, update/reuse the prior work and avoid duplicate edits,
commits, docs submissions or claimed delivery.
