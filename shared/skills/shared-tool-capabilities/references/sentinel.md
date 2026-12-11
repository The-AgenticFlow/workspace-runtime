# Sentinel tool boundary

These are common Sentinel operations and baseline image observations, not a complete
inventory or allowlist. Discover current exposed tools and project configuration;
additional suitable tools may be used within the role's permissions and workflow.

## Operations and permissions

Use the mounted harness for status/dispatch/plan reads and exact revision/round
decisions. Check `command -v openflows-harness` and the actual subcommand help;
never construct worker identity or credentials to make a failed diagnostic pass.

Example plan verdict syntax, only after performing the role's plan review:

```sh
openflows-harness gate decide --phase plan_ready --revision "$revision" --round "$round" --verdict reject --report "$report_file"
```

Variables are the actual reviewed target and absolute report path. A plan-rejection
write/read was verified in an isolated Sentinel runtime image; it is not a live
review or proof of GitHub inline-comment access. A denied/stale target requires
fresh review of the affected artifact, not replacing its identity with newer values.

Independent implementation checks use the role's A2A path, for example
`openflows-harness verify request --expect-exit 0 -- python3 -m unittest` only if
that is the target project's actual check. Pass separate argv tokens after `--`.
The current fixture verifies neither A2A routing nor the live Forge executor.
If a request cannot execute, preserve that missing evidence and return actionable
setup/executor diagnostics through the review workflow; do not substitute a local
smoke command for acceptance evidence.

GitHub review/comments need the actual exposed integration or controller review
delivery path. A persona permission label does not configure GitHub MCP. If inline
delivery is missing, preserve precise file/line findings and report the unavailable
operation; do not claim the comments were posted. Do not grant an approval just
because transport is missing.

Browser checks require verified browser/tool installation in the consuming test
environment. Missing Playwright/browser support is an explicit verification gap;
use available inspection to preserve findings, not to fabricate UI test success.
