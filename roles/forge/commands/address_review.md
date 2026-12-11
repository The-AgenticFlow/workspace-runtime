---
name: address_review
description: Reconcile assigned PR feedback or conflicts on the existing branch and repeat the permitted exact-head review flow.
---

# /address_review

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Load `workspace/forge-coding`, or read
`.agents/skills/forge-coding/SKILL.md` if skill loading is unavailable. Apply its
rework procedure and delivery contract before edits or pushes.

Inputs: current ticket/PR/branch/head, review body and inline findings, conflicts,
approved plan and current harness status. Confirm the directive belongs to this
assignment; source lines/head may have changed since the message.

Reconcile every actionable finding with requirement and evidence. Enter permitted
building rework before touching frozen source. Resolve real conflicts deliberately;
do not unconditionally merge a default branch. Contradictory feedback or changed
scope needs the named owner/plan decision, not arbitrary acceptance.

Output a finding-to-fix/evidence map, verified committed head and remaining gaps.
Repeat testing and independent approval before existing-PR submission. Reuse the
same workspace, branch and PR; do not force-push, create another PR or claim posted
review replies if no delivery occurred. On retry reread current state and prior
fixes to avoid duplicating work. Return exact unresolved input/access and owner.
