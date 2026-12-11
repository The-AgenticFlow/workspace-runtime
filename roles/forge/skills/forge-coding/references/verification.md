# Meaningful checks and debugging

Owner: OpenFlows maintainers (Forge/runtime). Callers: coding, segment-done, CI
rework and specialist workflows. Interface and exact-head boundaries:
[delivery-contract.md](delivery-contract.md). Reviewed 2026-12-10; refresh on project
setup/check, executor, result schema or toolchain changes.

## Select evidence for the change

Map each acceptance criterion and likely regression to a real check. Start with
the relevant existing test or minimal reproduction; add a focused assertion for
changed behavior and the important invalid/boundary path. Exercise integration
seams where local mocks would hide the defect. Do not demand a test per changed
file/function, mirror implementation text, or treat a successful smoke command as
evidence of the requested outcome. Use inspection/link/build checks for prose or
mechanical edits when those actually establish correctness.

Read project scripts, dependency files and CI jobs to determine command, working
directory, environment and setup. Preserve those assumptions; a guessed package
script or global tool version is not reproducible verification. Run focused checks
during building, then the relevant required suite/lint/build before testing. Broaden
only when new changes, failures or uncovered risks justify it.

## Diagnose what actually happened

| Observation | Next step and success boundary |
| --- | --- |
| Assertion mismatch | Reproduce at the same source head, inspect data/call path and expected behavior, isolate the cause, fix and rerun the reproduction plus affected regressions. |
| Missing executable/import/local environment | Establish declared project setup and repair in building. A command that could not start is not a completed failing test suite. |
| Incorrect argv or working directory | Correct invocation against the actual script/interface before classifying a tool/policy failure. Retain the original diagnostic. |
| Executor/transport unavailable | Check current executor/process/log and available relay access; avoid duplicate services. Local tests remain local; no invented A2A result or approval. |
| Timeout/no exit result | Inspect process and saved logs before retrying, so builds are not duplicated. Preserve incomplete outcome until exit/status is known. |
| Credential/service unavailable or policy denial | Name the specific external operation/input and owner; stop unchanged retries and do not bypass policy. |
| Intermittent failure | Retain failing and passing attempts with relevant environment/seed. Investigate determinism; a later pass alone does not establish the underlying cause was fixed. |

Use a hypothesis supported by the reproduction, change one relevant cause, then
compare before/after behavior. Avoid broad catches, skipped assertions or weakening
tests to turn errors green. Record findings that remain unresolved.

## Setup must reach the executor

Use the project's documented setup or executable test wrapper. A one-off export in
Forge's command shell does not update a separate executor login shell. Keep
activation reproducible through the supported profile/project script. Checkout-local
dependencies must be installed in the temporary verification checkout; a virtual
environment or node_modules present only in the original directory is insufficient.

Example: `scripts/test.sh` calls `.venv/bin/python`, but a fresh checkout lacks it.
During building run the declared venv/setup command and reproduce the actual
workflow in a clean temporary checkout. If CI omits that setup, repair the CI/setup
path within approved scope. Do not call the missing interpreter a passing test or
block externally when it is an ordinary local repair.

Example: a CSV normalization regression should prove preserved values, normalized
header names, duplicate/empty-name handling and CLI error behavior. A test importing
the parser or asserting a report heading does not prove these outcomes.

## Result record and exact target

```text
Criterion / reproduction / intended check:
Source head and relevant environment/setup:
Exact argv or project script / working directory:
Observed exit, output/log location, timeout/transport state:
Fix and relevant before/after result:
Independent verification still required / next owner:
```

Retain the actual program exit code. In Bash pipelines use `set -o pipefail`, or
capture the test exit immediately before printing logs; the exit of `tail` is not
the test result. Preserve logs without credentials or raw environment dumps.

Sentinel chooses/runs independent checks through the existing A2A workflow. For
CLI examples, `verify request --expect-exit 0 -- python3 -m unittest discover -s tests`
is appropriate only if that is the project's actual check. Tokens after `--` are
literal program arguments, not shell operators/expansions; do not quote the whole
command as a single executable or assume pipelines execute there. A changed head
invalidates old candidate evidence even when the command is the same.
