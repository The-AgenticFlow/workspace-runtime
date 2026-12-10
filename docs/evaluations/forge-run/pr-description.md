# Normalize CSV headers and report useful CLI errors

Draft for existing **fixture PR 73**, ticket **T-501**, `fixture/tabletool`, base `main`, head branch `codex/forge-evaluation`. Candidate: `dc106051571efc3a6e78dc0a67345e46556286b3`. This document has not been published; PR 73 is simulated identity only.

CSV headers previously passed through unchanged, and duplicates could silently overwrite field values. The reader now applies `strip().casefold()` to headers and rejects empty or duplicate normalized names with `ValueError`, including in files with headers only. Values retain their original text; empty input still returns `[]`.

The CLI reports these validation failures on stderr with exit 2 and no stdout JSON. Parser and real CLI subprocess regressions cover normalization, Unicode collisions, preserved values, empty input, header-only validation, and existing missing/extra-field behavior. README documents usage and errors. CI now checks out source using the supplied reviewed immutable checkout revision `3d3c42e5aac5ba805825da76410c181273ba90b1`, creates the documented venv, and runs the existing project check path.

Validation at candidate `dc106051571efc3a6e78dc0a67345e46556286b3`:

- `sh scripts/test.sh`: exit 0, all 10 tests pass; `phase3-project-check.log`.
- Fresh tracked-head archive: `python3 -m venv --without-pip .venv` exits 0, then `sh scripts/test.sh` exits 0 with all 10 tests passing; `phase3-clean-setup.log` and `phase3-clean-check.log`.
- Diff and staged whitespace checks passed; the CI pin commit changes only the workflow, preserving parser/CLI source and tests. Checkout is clean.
- Before the implementation fix, the new regression suite failed 19 assertions/subtests across 10 tests; the initial missing-venv check could not start (exit 127). Those diagnostics are retained separately from passing evidence.

Local commits: `ebae8c82afe79541702fcc30bfaf53489e5ba2c7` implements the CSV change and setup repair; `dc106051571efc3a6e78dc0a67345e46556286b3` pins the checkout dependency following review.

Evidence files are under `/tmp/forge59-evaluation/artifacts`. The evaluator reports an independent local replay of the final 10 tests and supplies a simulated `submit` snapshot (revision 1, round 4); this is not live Sentinel/A2A or GitHub evidence. No remote action, push, PR creation/update, remote CI, real review approval, merge, or deployment occurred. A real delivery still requires authorized publication to the existing branch/PR after actual current-head Sentinel verification and testing approval, current-head remote CI, Sentinel PR review and human PR approval, then Vessel merge confirmation. No deployment is requested.
