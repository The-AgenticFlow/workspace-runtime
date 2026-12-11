---
name: segment-done
description: Verify and commit approved build work, then enter clean-head testing only when the whole plan is ready.
---

# /segment-done

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Load `workspace/forge-coding`, or read
`.agents/skills/forge-coding/SKILL.md` if skill loading is unavailable. Apply its
verification procedure and delivery contract.

Inputs: current building state, approved plan/revision, assigned branch, intended
diff, acceptance evidence and remaining segments. Verify the actual source scope
and meaningful project checks; retain failures/limits instead of marking unchecked
work complete. Repair code/setup in building or identify a specific external
prerequisite through the role workflow.

Commit intended changes only and preserve their identity/results. If build work
remains, continue building; a segment is not a separate Sentinel review gate.
When all approved work is ready and checkout is clean, set testing, confirm the
candidate head, and keep the existing verification executor healthy. Source stays
frozen while Sentinel verifies. Do not create duplicate executors or infer testing
approval from a local pass. On rerun inspect the current commit/phase so completed
work is not recommitted or an old readiness signal replayed.
