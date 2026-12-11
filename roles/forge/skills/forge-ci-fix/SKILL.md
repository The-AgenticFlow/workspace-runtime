---
name: forge-ci-fix
description: Diagnose a Forge CI-rework directive on its existing PR branch, repair code or setup, and repeat exact-head verification and review.
---

# CI rework

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

Use when `/ci_fix` names the assigned ticket/PR/branch and failing check evidence.
Apply [rework.md](../forge-coding/references/rework.md), the CI section, and
[verification.md](../forge-coding/references/verification.md) before reproducing.
Use the [delivery contract](../forge-coding/references/delivery-contract.md) for
state changes and the eventual existing-PR handoff.

Match checks to actual workflow/job steps, environment, working directory and
candidate head. Distinguish test assertions from setup, tokenization, executor,
timeout or external-access errors. Fix local project setup/code in the permitted
building phase; do not classify every repairable failure as externally blocked.

Reuse the actual branch/workspace and recorded PR. Do not automatically merge the
base, force-push, create another PR or push before the renewed testing gate permits
submission. Correct all relevant findings or preserve a justified unresolved item
and next owner. A source change invalidates old head evidence and requires rechecks.

Owner: OpenFlows maintainers (Forge/runtime). A direct skill load performs this
procedure; no command/skill reread loop or separate invented review gate is needed.
