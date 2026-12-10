---
name: forge-ci-fix
description: Diagnose a Forge CI-rework directive on its existing PR branch, repair code or setup, and repeat exact-head verification and review.
---

# CI rework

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
