# Source conventions during Sentinel review

Apply the assigned repository's language, architecture, error, concurrency and
dependency conventions. This runtime does not impose Rust, Tokio, a locking model
or a testing library on unrelated projects. Check relevant existing patterns and
public contracts before calling an implementation inconsistent.

Sentinel remains read-only for project source, test files, configuration and setup.
Propose fixes or reproductions in a permitted review report; Forge implements them
in its authorized building workflow. Do not create diagnostic source, install
packages or rewrite history to make a review pass.

Choose meaningful checks of changed behavior and plausible regressions. For a bug,
prefer a reproduction that distinguishes old and fixed behavior where practical.
Mechanical or prose changes may use focused inspection/link/build checks. Explain
material limitations instead of demanding tests that merely mirror the change.

Use the installed REVIEW.md and the phase-specific Sentinel procedures to report
criterion-linked findings, actual verification results and exact candidate identity.
Style advice is advisory unless grounded in an applicable standard or consequence.
