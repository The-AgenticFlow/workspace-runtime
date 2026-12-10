# T-501 — Normalize CSV headers with useful CLI errors

## Assignment and current identity

Dispatch: fixture/tabletool, T-501, target base `main`, assigned and observed working branch `codex/forge-evaluation`. Workspace: `/tmp/forge59-evaluation/workspace`. Initial HEAD: `1b6b8787fd9c0ff6b7541922e87b01d7a0f07beb`; `git status --short --branch` shows a clean checkout. Harness status before planning: planning, version 1, revision 0, review_round 0, no candidate head or PR. Stored plan was empty.

This plan is written at the exact dispatched runtime path `/tmp/forge59-evaluation/home/.coder/plans/PLAN-fixture.md`. The supplied handoff contract path is `/tmp/forge59-evaluation/artifacts/handoff.md`. No implementation or setup has been performed and no tests have been run.

## Outcome and acceptance criteria

Normalize each CSV header with `strip().casefold()`, preserving field values. Raise `ValueError` for any empty normalized header or duplicate normalized header, including normalization collisions. The CLI must print a useful invalid-CSV diagnostic to stderr, return exit 2, and produce no success JSON for those validation failures. Empty input must continue to yield `[]`. Add meaningful parser and CLI regression tests, usage documentation, and reproducible declared setup/CI using only the standard library. No external dependencies, deployment, network, or remote publication.

## Grounded repository findings

- `tabletool/reader.py:load_rows` currently returns `list(csv.DictReader(io.StringIO(text)))`; headers pass through unchanged and duplicate keys can silently discard values. Validate headers before iterating records, including header-only CSV.
- `tabletool/cli.py:main` reads UTF-8 text, calls `load_rows`, prints JSON with `ensure_ascii=False`, and returns 0. Validation exceptions currently escape; there is no invalid-input stderr/exit handling.
- `tests/test_reader.py` uses standard-library unittest and covers existing values and empty input only. No comparable CLI test exists. The only local consumer of `load_rows` is the CLI and those tests.
- `scripts/test.sh` executes `.venv/bin/python -m unittest discover -s tests -p 'test_*.py'`. README setup is `python3 -m venv --without-pip .venv`. `.venv/bin/python` is absent in the inspected workspace; `/usr/bin/python3` and `/usr/bin/bash` are present. This is a repairable local setup prerequisite, not an external blocker or a test result.
- `.github/workflows/ci.yml` runs `sh scripts/test.sh` on push but never creates the required `.venv`; a fresh runner cannot follow the declared check path as written.
- `.gitignore` excludes `.venv/`, `__pycache__/`, and `*.pyc`. `CODING.md` requires minimal scoped changes, useful error boundaries, regression checks, actual command/result/head evidence, and clean committed implementation before testing phase. No project `AGENTS.md` or setup script was found. No additional build/lint configuration is declared in tracked files.

## Proposed scope and approach (requires current approval)

1. In `tabletool/reader.py`, instantiate DictReader and obtain its fieldnames, preserving `None` for truly empty input. Normalize only present header strings with strip then Unicode casefold. Reject empty normalized names and repeated normalized names with useful `ValueError` context; assign validated normalized fieldnames before consuming records. Preserve DictReader field-value, missing-field, and extra-field behavior outside header normalization. Validate header-only files too.
2. In `tabletool/cli.py`, catch the reader's `ValueError` at the parsing boundary, print an `Invalid CSV` diagnostic with the useful validation reason to stderr, and return 2 before the JSON print. Keep file access/encoding failures outside that narrow validation catch; no broad success-producing exception handler or unrelated I/O policy change.
3. Extend `tests/test_reader.py` and add `tests/test_cli.py` using unittest, tempfile, subprocess, and the current interpreter. Exercise real CLI module invocation and assert process exit, both output streams, and JSON values. Use only standard-library facilities.
4. Update `README.md` to describe normalization, Unicode collisions, preserved values, invalid-header errors/exit status, empty input, and setup/check/CLI examples. Add the documented `python3 -m venv --without-pip .venv` setup step to CI before its existing project check command. Preserve `scripts/test.sh` as the project check path unless an observed setup defect requires a minimal approved-scope repair.

Excluded: new dependencies, deployment/provisioning, networking, Docker/Redis, remote Git/PR operations, unrelated CSV shape policy, and any branch replacement.

## Segments and exit conditions

### Segment 1 — Header normalization and parser regressions

Files: reader and reader tests. Prerequisite: fresh authoritative status confirms building for this current plan; then create the documented local venv if absent. Deliver normalization and validation before record consumption. Cases: mixed case/outer whitespace, Unicode casefold (e.g. Straße -> strasse), values retaining whitespace/case/Unicode, unchanged ordinary rows, empty input, header-only input, empty/whitespace-only headers, exact duplicates, and strip/casefold/Unicode collisions. Exit: the actual project check command passes the parser regression suite and existing behavior; retain argv, result, and candidate identity.

### Segment 2 — CLI contract, documentation, and reproducible setup

Files: CLI, CLI tests, README, CI workflow. Prerequisite: segment 1 behavior. Test subprocess invocation for valid normalized JSON and preserved values, empty input JSON, and both empty-header and duplicate-header failures (exit 2, empty stdout, useful stderr). Include header-only invalid input so validation cannot depend on data rows. Fix declared CI setup and document the public behavior. Exit: full project suite passes, CLI streams/status meet acceptance, and a clean checkout with no preexisting venv can execute the declared setup and same check path.

## Verification mapping (planned; not executed)

| Acceptance | Actual check after building approval | Required evidence |
| --- | --- | --- |
| strip + Unicode casefold, preserved values, empty input | `sh scripts/test.sh` with new reader regression cases | Expected normalized keys and exact unchanged values; `[]` for empty input |
| empty and duplicate normalized headers rejected | Same project command; parser cases including header-only input and Unicode collisions | `ValueError` rather than overwritten data or successful rows |
| useful CLI errors, exit 2, no success JSON | Same command discovers new subprocess CLI tests | Return code 2, stdout empty, stderr names invalid CSV and the validation category |
| successful CLI compatibility | Same subprocess tests invoked by project command | Return 0, JSON rows/empty list correct, stderr empty |
| declared setup/CI reproducible | After intended changes are committed, create a disposable directory from tracked HEAD using `git archive HEAD`; there run `python3 -m venv --without-pip .venv`, then `sh scripts/test.sh` | Setup exit 0 and full project test exit 0 from a tree without preexisting generated state; inspect CI step matches setup/check |
| documentation and scoped delivery | Inspect `git diff --check`, intended diff, README examples, CI setup order, and `git status --short` | No whitespace errors or unrelated source changes; accurate commands and documented behavior |

Do not call absent commands passing tests. Record setup failure separately if Python venv support is missing; repair locally in building without adding third-party dependencies. Commit intended source changes and confirm a clean checkout before entering testing; independent Sentinel verification and gates remain required for that committed head. No local pass establishes remote CI or independent approval.

## Risks, missing inputs, ownership, and next action

No essential external scope/target/access input is unresolved. Header errors are the invalid-CSV failures in assigned scope; malformed quoting or file I/O policy is not expanded without a changed requirement. Existing DictReader semantics outside headers should remain compatible. The fresh environment/CI setup is currently unverified and must be reproduced after approval, not during planning.

Forge now uploads this exact plan with the supplied harness and sets plan_ready, preserving returned revision/review round. Sentinel owns independent plan review. Stop at that boundary and wait for the evaluator/orchestrator notification without polling. On a later notification, Forge must reread current status/dispatch/stored plan; only a current building phase for this plan authorizes implementation. An old approval never overrides newer blocked/rejected/rework state.

Guidance applied: runtime `/tmp/forge59-evaluation/home/.coder/AGENTS.md`; workspace `.agents/commands/plan.md`, `.agents/skills/forge-planning/SKILL.md`, `forge-planning/references/repository-plan.md`, `.agents/skills/shared-harness-protocol/SKILL.md`, `forge-coding/references/delivery-contract.md`, and `CODING.md`.
