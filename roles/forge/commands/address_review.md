---
name: address_review
description: Address a VESSEL-dispatched review directive (conflicts / changes_requested / comments) and re-arm the PR for review
---

## Lifecycle and failure recovery

Before classifying failures or changing phase, read and apply
`.agents/skills/shared-harness-protocol/references/lifecycle.md`. Repairable code,
test or project setup failures stay in `building`, or return Forge there through
the permitted rework transition. Reserve `blocked` for an external prerequisite
Forge cannot resolve; preserve the evidence, owner and answerable question.

# /address_review Command

Load `workspace/forge-coding` with `read_skill` before acting, or read
`.agents/skills/forge-coding/SKILL.md` if the tool is unavailable. Apply that
skill while following this command.

VESSEL dispatches `/address_review` into your **existing chat session** when your PR
is in a GitHub-native review state that blocks merging: **conflicts**, **changes
requested**, or **unaddressed review comments**. Address the feedback through building, testing and approval before updating
the existing PR.

## When to Use

Received from VESSEL (as a chat message) when the PR is not merge-ready because:

- `state: conflicts` — the PR has merge conflicts with the base branch
- `state: changes_requested` — a reviewer (e.g. SENTINEL) requested changes on GitHub
- `state: comments` — inline review comments are present

## Directive Format

VESSEL sends a structured directive that may look like:

```
/address_review
state: changes_requested
pr: 42
reason: <latest review body>
comments:
- src/api.rs:78  missing pagination
Conflicts: <files...>   (when state: conflicts)

Then re-run: openflows-harness status set testing
```

## Steps

1. **Read current harness status and the directive.** Confirm the assigned PR,
   branch and head. Enter permitted `building` rework before any source edits.
   Note the `state`, the inline `comments` (`path:line` +
   message), and any conflicted files.

2. **Resolve conflicts** (when `state: conflicts`)
   - Fetch the latest base branch: `git fetch origin <default>` and merge it in.
   - Resolve every conflict marker (`<<<<<<<`, `=======`, `>>>>>>>`) — integrate
     both sides; do **not** just pick one.
   - Stage and commit the resolutions.

3. **Address each inline comment / review point**
   - Open each `path:line` and apply the requested change.
   - Fix **all** comments, not just the first one — the reviewer will re-check.
   - For `changes_requested`, address the review body's guidance directly.

4. **Verify** your work compiles and, where applicable, local checks pass.

5. **Commit and enter testing.** Commit intended changes, confirm a clean
   checkout, and run `openflows-harness status set testing`. Keep source frozen
   while Sentinel independently verifies the new head.

6. **Update the existing PR after approval.** Reread current state; only renewed
   testing approval entering `submit` permits pushing the existing branch.
   Never force-push or bypass branch protection.

## Rules

- Stay in the **same chat session** — do not start a new workspace or session.
- Never force-push or bypass branch protection.
- Do not change the PR title or description unless asked.
- A changed head needs renewed testing approval before the existing-PR push.
  Current-head remote CI and PR approvals remain required after publication.

## Blocked If

- An essential external requirement/access/decision is unavailable: report the
  evidence, owner and exact question. Repairable conflicts, code and setup remain
  in permitted building rework; difficulty reproducing a failure alone is not an
  external blocker.
