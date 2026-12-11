---
name: lore-changelog
description: Draft or update one authorized user-facing change entry from verified source and release policy, preserving existing entries and avoiding duplicates on rerun.
---

# Traceable change entries

Apply [changelog.md](../lore-documentation/references/changelog.md) before editing,
and [source-reconciliation.md](../lore-documentation/references/source-reconciliation.md)
for claims, version/date conflicts or missing context. The active task and project
release owner determine whether a write is allowed; this skill is not a standing
instruction to edit CHANGELOG.md after every merge/deployment.

Use the project's actual format, file and release process. Reconcile an existing
entry by source identity and meaning before adding another. Do not create a release
version/date, rename Unreleased, tag, publish or overwrite generated history merely
to complete an entry task. Verify impact against source, not a review filename.

Use the common [review/rerun procedure](../lore-documentation/references/review-and-rerun.md)
and managed docs workflow where applicable. An excluded or generated destination
requires an authorized proposal/handoff, not a write to a different changelog path.
