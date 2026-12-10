---
name: update-changelog
description: Reconcile one authorized change entry against verified source, existing history and the project's release ownership without duplicate entries or release side effects.
---

# /update-changelog

Load `workspace/lore-changelog` and `workspace/lore-documentation`, or read
`.agents/skills/lore-changelog/SKILL.md` and
`.agents/skills/lore-documentation/SKILL.md`. Apply the linked changelog,
source-reconciliation and review/rerun procedures before a write.

Inputs: explicit task scope, actual merged/source PR and revision, user impact,
release/version/date evidence, actual changelog or generated-release policy,
existing entries, allowed destination and applicable docs state. Confirm active
user/repository exclusions; the existence of this command does not override them.

Read the real diff/implementation and reconcile summaries with behavior. Determine
whether the actual release owner allows a manual entry or requires a separate input.
Find an existing entry for the same source/meaning before adding one. Follow the
project's categories and section order, updating only the intended entry. Keep a
merged but unreleased feature in its actual unreleased context; do not invent a
version/date, tag or publication. Missing essential impact/source stays unresolved.

Output one accurate entry/update or an explicit no-op/proposal, with source identity,
location, duplicate check, actual review results and remaining owner/action. Inspect
the intended diff and commit only when authorized and nonempty. Use managed docs
submission only where the assignment supplies that workflow. On retry inspect
existing content and state before repeating any write, push or submission.
