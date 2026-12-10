---
name: segment-done
description: Complete a build segment and prepare the approved plan for testing
---

# /segment-done

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Read `openflows-harness status get` and the approved plan. Confirm the phase is
`building`. Run the project's documented tests and lint checks for the completed
work, fix failures, and commit the changes. Record what changed and the results
in the current worklog if one exists. When all planned build work is complete and
the checkout is clean, set `testing` and run `openflows-harness verify serve` so
SENTINEL can verify the committed head. If more build work remains, continue in
`building`; do not submit an individual segment to a separate review gate.
